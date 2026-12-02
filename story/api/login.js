const stories = new Set(['pjm', 'permit', 'court', 'grid', 'certainty', 'control', 'supply']);

module.exports = async function handler(req, res) {
  res.setHeader('Cache-Control', 'no-store');
  const base = process.env.BAAJA_SUPABASE_URL;
  const key = process.env.BAAJA_SUPABASE_KEY;
  const site = process.env.BAAJA_SITE_URL;
  const { email, story } = req.body ?? {};
  if (req.method !== 'POST') return res.status(405).json({error:'Use POST.'});
  if (!base || !key || !site) return res.status(503).json({error:'Sign-in is unavailable.'});
  if (req.headers.origin !== site || typeof email !== 'string' || email.length > 254 || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
    return res.status(400).json({error:'Enter a valid email address from the Baaja story.'});
  }
  const redirect = site + '/play?story=' + (stories.has(story) ? story : 'pjm');
  try {
    const url = new URL('/auth/v1/otp', base);
    url.searchParams.set('redirect_to', redirect);
    const response = await fetch(url, {method:'POST', headers:{apikey:key,'Content-Type':'application/json'},
      body:JSON.stringify({email,create_user:true}), signal:AbortSignal.timeout(12000),redirect:'error'});
    if (response.status===429) return res.status(429).json({error:'The sign-in email limit has been reached. Try again later.'});
    if (!response.ok) return res.status(502).json({error:'The sign-in link could not be sent.'});
    return res.status(200).json({sent:true});
  } catch {
    return res.status(502).json({error:'The sign-in service is unavailable.'});
  }
};
