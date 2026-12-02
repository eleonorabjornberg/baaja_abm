// The matching private key is stored only in the BAAJA Vercel project.
const verifier = 'EvTkD-2E0sgPaF1TwChqaw8rpkKeHs-xkG8B5-4jEOs';
const decode = (value: string) => Uint8Array.from(atob(value.replace(/-/g, '+').replace(/_/g, '/')), char => char.charCodeAt(0));
const key = crypto.subtle.importKey('raw', decode(verifier), 'Ed25519', false, ['verify']);
const uuid = /^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/;
const hex = /^[0-9a-f]{64}$/;
const caseName = /^[a-z0-9:-]{1,35}$/;
const stories = new Set(['pjm','permit','court','grid','certainty','control','supply']);

async function signedBody(request: Request) {
  const signature = request.headers.get('x-baaja-signature') ?? '';
  if (!/^[A-Za-z0-9_-]{86}$/.test(signature) || !request.body) return null;
  const reader = request.body.getReader();
  const body = new Uint8Array(2048);
  let size = 0;
  try {
    for (;;) {
      const {done,value} = await reader.read();
      if (done) break;
      if (size + value.length > body.length) {
        await reader.cancel();
        return null;
      }
      body.set(value,size);
      size += value.length;
    }
    const payload = body.subarray(0,size);
    if (!await crypto.subtle.verify('Ed25519', await key, decode(signature), payload)) return null;
    const record = JSON.parse(new TextDecoder().decode(payload));
    if (!Number.isSafeInteger(record.issued) || Math.abs(Date.now() - record.issued) > 60000 ||
        typeof record.browser !== 'string' || !uuid.test(record.browser)) return null;
    return record;
  } catch {
    return null;
  }
}

Deno.serve(async (request) => {
  if (request.method !== 'POST') return new Response(null,{status:405});
  const input = await signedBody(request);
  if (!input) return new Response(null,{status:401});

  let procedure: string;
  let args: Record<string,string>;
  if (input.action === 'consume' && typeof input.network === 'string' && hex.test(input.network)) {
    procedure = 'baaja_guest_consume';
    args = {p_browser:input.browser,p_network:input.network};
  } else if (input.action === 'approve' &&
      typeof input.proposal === 'string' && uuid.test(input.proposal) && stories.has(input.story) &&
      typeof input.reference === 'string' && caseName.test(input.reference) &&
      typeof input.comparison === 'string' && caseName.test(input.comparison)) {
    procedure = 'baaja_guest_approve';
    args = {p_browser:input.browser,proposal:input.proposal,story_id:input.story,from_case:input.reference,to_case:input.comparison};
  } else return new Response(null,{status:400});

  const serverKey = Deno.env.get('SUPABASE_SERVICE_ROLE_KEY');
  const base = Deno.env.get('SUPABASE_URL');
  if (!serverKey || !base) return new Response(null,{status:503});
  try {
    const response = await fetch(new URL('/rest/v1/rpc/' + procedure,base),{
      method:'POST',headers:{apikey:serverKey,Authorization:'Bearer ' + serverKey,'Content-Type':'application/json'},
      body:JSON.stringify(args),signal:AbortSignal.timeout(8000)
    });
    if (!response.ok) return new Response(null,{status:502});
    return Response.json(await response.json(),{headers:{'Cache-Control':'no-store'}});
  } catch { return new Response(null,{status:502}); }
});
