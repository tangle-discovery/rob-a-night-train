const {HEIST}=require('./eng.js');
let plan=JSON.parse(require('fs').readFileSync(process.argv[2],'utf8'));
if(typeof plan==='string')plan=JSON.parse(plan);
console.log(JSON.stringify(HEIST.verify(plan)));
