const r = require('express').Router();
r.post('/intent', (req,res)=>res.json({client_secret:'pi_xxx', amount:req.body.amount||1000}));
r.post('/confirm', (req,res)=>res.json({status:'succeeded'}));
r.post('/webhook', (req,res)=>res.json({received:true}));
r.get('/history', (req,res)=>res.json([]));
r.post('/refund', (req,res)=>res.json({refunded:true}));
module.exports = r;
