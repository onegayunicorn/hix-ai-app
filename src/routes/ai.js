const r = require('express').Router();
['generate','generate-from-asset','analyze','translate','enhance','similar','tags'].forEach(ep => r.post('/'+ep, (req,res)=>res.json({ok:true, endpoint:ep})));
module.exports = r;
