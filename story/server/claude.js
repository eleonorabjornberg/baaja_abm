const Anthropic = require('@anthropic-ai/sdk');

// The investigator's answers are short (at most 110 words) and grounded in the JSON evidence it is
// given, so low effort is enough; thinking stays on (it cannot be turned off on this model).
const model = 'claude-opus-5-5';
let client;

function unavailable(message, status=502) {
  throw Object.assign(new Error(message),{status});
}

async function askClaude(instruction,context,comparisons=[]) {
  // Reads ANTHROPIC_API_KEY from the environment. The SDK retries once on 429/5xx itself.
  client ??= new Anthropic({timeout:25000,maxRetries:1});
  const properties = {text:{type:'string'}};
  if (comparisons.length) properties.comparison = {type:'string',enum:comparisons};
  let response;
  try {
    response = await client.beta.messages.create({
      model,
      max_tokens:4000,
      // If Claude declines on policy grounds, the API re-runs the request on a fallback model.
      betas:['server-side-fallback-2026-07-01'],
      fallbacks:'default',
      output_config:{effort:'low',format:{type:'json_schema',
        schema:{type:'object',properties,required:Object.keys(properties),additionalProperties:false}}},
      system:instruction,
      messages:[{role:'user',content:JSON.stringify(context)}]
    });
  } catch (error) {
    if (error instanceof Anthropic.RateLimitError || error instanceof Anthropic.OverloadedError ||
        error instanceof Anthropic.ServiceUnavailableError) {
      unavailable('Claude is busy right now. Try again in a minute.',503);
    }
    if (error instanceof Anthropic.APIConnectionTimeoutError) {
      unavailable('Claude took too long to answer. Try again.',504);
    }
    if (error instanceof Anthropic.AuthenticationError || error instanceof Anthropic.PermissionDeniedError) {
      console.error('BAAJA investigator: Claude API key rejected', {status:error.status});
      unavailable('The investigator is unavailable.',503);
    }
    console.error('BAAJA investigator: Claude API error', {status:error.status,type:error.constructor?.name});
    unavailable('Claude did not return an answer. Try again later.');
  }
  if (response.stop_reason === 'refusal') unavailable('Claude declined to answer this one. Try another question.');
  const text = response.stop_reason === 'end_turn' ? response.content.find(block=>block.type==='text')?.text : undefined;
  try {
    return JSON.parse(text);
  } catch {
    unavailable('The model returned an unreadable answer.');
  }
}

module.exports = {askClaude};
