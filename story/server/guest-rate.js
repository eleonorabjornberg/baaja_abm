const { createHmac, createPrivateKey, randomUUID, sign, timingSafeEqual } = require('node:crypto');
const { isIP } = require('node:net');

const cookie = '__Host-baaja-browser';
const uuid = /^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/;
let privateKey;

function digest(secret, purpose, value) {
  return createHmac('sha256',secret).update('baaja:' + purpose + ':' + value).digest('hex');
}

function browserIdentity(req,res,secret,required = false) {
  const entry = String(req.headers.cookie || '').split(';').map(item=>item.trim()).find(item=>item.startsWith(cookie + '='));
  const parts = entry?.slice(cookie.length + 1).split('.') ?? [];
  const [id, tag] = parts;
  if (parts.length === 2 && uuid.test(id) && /^[0-9a-f]{64}$/.test(tag) &&
      timingSafeEqual(Buffer.from(tag,'hex'),Buffer.from(digest(secret,'browser',id),'hex'))) return id;

  const browser = randomUUID();
  const value = browser + '.' + digest(secret,'browser',browser);
  res.setHeader('Set-Cookie',cookie + '=' + value + '; Max-Age=2592000; Path=/; HttpOnly; Secure; SameSite=Strict');
  if (required) throw Object.assign(new Error('Enable this site’s cookie to use the investigator.'),{status:428});
  return browser;
}

function networkAddress(req,secret) {
  const ip = String(req.headers['x-vercel-forwarded-for'] || '').split(',')[0].trim().toLowerCase();
  if (isIP(ip) === 4) return digest(secret,'network',ip);
  if (isIP(ip) !== 6) throw Object.assign(new Error('Request limits are temporarily unavailable.'),{status:503});
  // Canonicalize compressed IPv6 and group the rotating suffix under one /64.
  const normalized = new URL('http://[' + ip + ']').hostname.slice(1,-1);
  const [head,tail] = normalized.split('::');
  const leading = head ? head.split(':') : [];
  const trailing = tail ? tail.split(':') : [];
  const groups = tail === undefined ? leading : [...leading,...Array(8-leading.length-trailing.length).fill('0'),...trailing];
  const range = groups.slice(0,4).join(':');
  const mappedV4 = groups.slice(0,6).join(':') === '0:0:0:0:0:ffff';
  const address = mappedV4
    ? groups.slice(6).flatMap(part=>{const number=parseInt(part,16);return [number >> 8,number & 255];}).join('.')
    : range + '::/64';
  return digest(secret,'network',address);
}

async function guestRate(action) {
  const base = process.env.BAAJA_SUPABASE_URL;
  const encodedKey = process.env.BAAJA_QUOTA_SIGNING_KEY;
  if (!base || !encodedKey) throw Object.assign(new Error('The investigator is unavailable.'),{status:503});
  privateKey ??= createPrivateKey({key:Buffer.from(encodedKey,'base64url'),format:'der',type:'pkcs8'});
  const body = JSON.stringify({...action,issued:Date.now()});
  const signature = sign(null,Buffer.from(body),privateKey).toString('base64url');
  const r = await fetch(new URL('/functions/v1/baaja-guest-rate',base),{
    method:'POST',headers:{'Content-Type':'application/json','x-baaja-signature':signature},
    body,signal:AbortSignal.timeout(11000),redirect:'error'
  });
  if (!r.ok) throw Object.assign(new Error('The request counter is temporarily unavailable.'),{status:502});
  return r.json();
}

module.exports = { browserIdentity, networkAddress, guestRate };
