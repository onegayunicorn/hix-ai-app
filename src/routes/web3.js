const r = require('express').Router(); const tx = () => '0x'+'a'.repeat(64);
r.post('/connect', (req,res)=>res.json({address:'0x'+'0'.repeat(39)+'1'}));
r.get('/balance', (req,res)=>res.json({matic:'1.234'}));
r.post('/mint', (req,res)=>res.json({tx:tx(), tokenId:Date.now()}));
r.post('/transfer', (req,res)=>res.json({tx:tx()}));
r.get('/proposals', (req,res)=>res.json([]));
r.post('/propose', (req,res)=>res.json({tx:tx(), proposalId:Date.now()}));
r.post('/vote', (req,res)=>res.json({tx:tx()}));
module.exports = r;
