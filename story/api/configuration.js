module.exports = (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  return res.status(200).json({
    enabled: Boolean(process.env.BAAJA_SUPABASE_URL && process.env.BAAJA_SUPABASE_KEY && process.env.BAAJA_SITE_URL && process.env.BAAJA_SIGNING_SECRET),
    hostedModel: Boolean(process.env.OPENROUTER_API_KEY)
  });
};
