const express = require('express'); const cors = require('cors'); const app = express();
app.use(cors()); app.use(express.json({limit:'2mb'}));
app.use('/api/hix/assets', require('./routes/assets'));
app.use('/api/hix/ai', require('./routes/ai'));
app.use('/api/hix/web3', require('./routes/web3'));
app.use('/api/hix/payments', require('./routes/payments'));
app.get('/health', (req,res) => res.json({ok:true, coherence:0.87, assets:78, routes:28}));
app.listen(process.env.PORT || 3000, () => console.log('HIX AI up'));
