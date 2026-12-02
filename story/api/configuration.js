const { browserIdentity } = require('../server/guest-rate.js');

module.exports = (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  const { BAAJA_SUPABASE_URL, BAAJA_SITE_URL, BAAJA_SIGNING_SECRET, BAAJA_QUOTA_SIGNING_KEY, OPENROUTER_API_KEY } = process.env;
  const enabled = Boolean(BAAJA_SUPABASE_URL && BAAJA_SITE_URL && BAAJA_SIGNING_SECRET && BAAJA_QUOTA_SIGNING_KEY);
  if (enabled && req.method === 'POST' && req.headers.origin === BAAJA_SITE_URL) {
    browserIdentity(req,res,BAAJA_SIGNING_SECRET);
  }
  return res.status(200).json({enabled,hostedModel:Boolean(OPENROUTER_API_KEY?.trim())});
};
