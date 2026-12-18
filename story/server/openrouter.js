const { createPrivateKey, sign } = require('node:crypto');
const { askClaude } = require('./claude.js');

const audience = 'baaja-investigator-openrouter.v1\n';
const relayUrl = 'https://ie-nyc-data-lab.vercel.app/api/baaja-openrouter';
let relayKey;

function hostedModelAvailable() {
  return Boolean(process.env.ANTHROPIC_API_KEY?.trim() || process.env.OPENROUTER_API_KEY?.trim() ||
    process.env.BAAJA_OPENROUTER_RELAY_KEY?.trim());
}

function unavailable(message, status=502) {
  throw Object.assign(new Error(message),{status});
}

async function askHostedModel(instruction,context,comparisons=[]) {
  // Claude when ANTHROPIC_API_KEY is set; otherwise the earlier OpenRouter routes.
  const directKey = process.env.OPENROUTER_API_KEY?.trim();
  const result = process.env.ANTHROPIC_API_KEY?.trim()
    ? await askClaude(instruction,context,comparisons)
    : directKey
      ? await askDirectly(directKey,instruction,context,comparisons)
      : await askThroughRelay(instruction,context,comparisons);
  if (typeof result.text !== 'string' || !result.text.trim() || result.text.length > 1800) {
    unavailable('The model returned an unreadable answer.');
  }
  return result;
}

async function askThroughRelay(instruction,context,comparisons) {
  const encodedKey = process.env.BAAJA_OPENROUTER_RELAY_KEY?.trim();
  if (!encodedKey) unavailable('OpenRouter is unavailable.',503);
  relayKey ??= createPrivateKey({key:Buffer.from(encodedKey,'base64url'),format:'der',type:'pkcs8'});
  const payload = Buffer.from(JSON.stringify({issued:Date.now(),instruction,context,comparisons})).toString('base64url');
  const signature = sign(null,Buffer.from(audience + payload),relayKey).toString('base64url');
  const response = await fetch(relayUrl,{
    method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({payload,signature}),
    signal:AbortSignal.timeout(27000),redirect:'error'
  });
  if (response.status === 503) unavailable('OpenRouter is temporarily unavailable. Try again later.',503);
  if (!response.ok) unavailable('OpenRouter did not return an answer. Try again later.');
  return response.json();
}

async function askDirectly(key,instruction,context,comparisons) {
  const properties = {text:{type:'string'}};
  if (comparisons.length) properties.comparison = {type:'string',enum:comparisons};
  const response = await fetch('https://openrouter.ai/api/v1/chat/completions',{
    method:'POST',headers:{Authorization:'Bearer ' + key,'Content-Type':'application/json'},
    signal:AbortSignal.timeout(23000),redirect:'error',
    body:JSON.stringify({model:'openrouter/free',max_tokens:850,provider:{require_parameters:true,data_collection:'deny'},
      messages:[{role:'system',content:instruction},{role:'user',content:JSON.stringify(context)}],
      response_format:{type:'json_schema',json_schema:{name:'baaja_investigator',strict:true,
        schema:{type:'object',properties,required:Object.keys(properties),additionalProperties:false}}}})
  });
  if (!response.ok) unavailable('The free model route did not return an answer. Try again later.');
  const {choices} = await response.json();
  return JSON.parse(choices[0].message.content);
}

module.exports = {hostedModelAvailable,askHostedModel};
