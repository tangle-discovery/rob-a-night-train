// Runs the game without a browser: stub the page, evaluate its script, export the game object.
// Pass another page with PAGE=second-version.html.
const fs=require('fs');
const html=fs.readFileSync(__dirname+'/'+(process.env.PAGE||'index.html'),'utf8');
const js=html.split('<script>')[1].split('</script>')[0];
const noop=()=>{};
const ctxStub=new Proxy({},{get:(t,k)=>{ if(k==='createLinearGradient'||k==='createRadialGradient')return()=>({addColorStop:noop}); return noop;},set:()=>true});
const element=()=>({getContext:()=>ctxStub,addEventListener:noop,setAttribute:noop,appendChild:noop,focus:noop,style:{},innerHTML:'',getBoundingClientRect:()=>({left:0,top:0}),width:0,height:0});
global.document={getElementById:element,createElement:element,querySelector:element,head:element(),body:element(),addEventListener:noop};
global.matchMedia=()=>({matches:false,addEventListener:noop});
global.addEventListener=noop;global.innerWidth=1280;global.innerHeight=800;
global.window={innerWidth:1280,innerHeight:800,devicePixelRatio:1,addEventListener:noop,AudioContext:undefined};global.parent=global.window;
global.requestAnimationFrame=noop;
eval(js);

module.exports={HEIST:window.HEIST,STEPS:window.HEIST.STEPS};
