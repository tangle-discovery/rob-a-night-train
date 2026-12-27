const {HEIST}=require('./eng.js');
let plan=JSON.parse(require('fs').readFileSync(process.argv[2],'utf8'));
if(typeof plan==='string')plan=JSON.parse(plan);
const recs=[];for(let i=0;i<8;i++)recs.push(null);
for(let i=0;i<plan.length;i++)recs[i]={px:new Int16Array(2400),lv:new Uint8Array(2400),tx:new Int16Array(2400),caught:false};
const E=new HEIST.Engine(recs,0);
const all=E.recs.slice();
for(let li=0;li<plan.length;li++){
  for(let k=0;k<8;k++)E.recs[k]=(k<=li)?all[k]:null;
  E.liveIdx=li;E.liveRec=all[li];E.reset();
  let wi=0; const wp=plan[li];
  for(let st=0;st<2400;st++){
    const t=st/60;
    while(wi<wp.length-1&&wp[wi+1][0]<=t)wi++;
    E.stepFwd({tx:wp[wi][1],lv:wp[wi][2]||0});
    for(const v of E.events) if(v.kind!=='sorry') console.log('L'+(li+1),'t'+t.toFixed(2),v.kind+'@'+Math.round(v.x||0),(v.who!==undefined?('who'+v.who+' '+(v.why||'')+' sp'+(v.sp||'')):''));
    E.events.length=0;
    if(E.win){console.log('WIN t'+t.toFixed(1),'life'+(li+1));break;}
  }
  if(E.win)break;
}
