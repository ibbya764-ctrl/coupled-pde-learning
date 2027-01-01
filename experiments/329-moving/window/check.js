// node window/check.js check.json : the browser version against the Python one
const fs=require('fs'),S=JSON.parse(fs.readFileSync(__dirname+'/state.json')),C=JSON.parse(fs.readFileSync(process.argv[2]));eval(fs.readFileSync(__dirname+'/engine.js','utf8')+`
const far=(a,b)=>Math.max(...a.map((x,i)=>Math.abs(x-b[i])));console.log('move',far(Array.from(move(C.v[0].flat(),[.3,-.4,.5,.2])),C.move.flat()));
const a=new Sheet(S,true),b=new Sheet(S,false),t0=Date.now();const ea=C.v.map((v,t)=>a.live(v.flat(),C.at[t],C.z[t].flat(),false)),tt=(Date.now()-t0)/45,eb=C.v.map((v,t)=>b.live(v.flat(),C.at[t],C.z[t].flat(),false));
console.log('lived: error',far(ea,C.err),'picture',far(Array.from(a.m),C.m.flat()),'no past: error',far(eb,C.quick),'ms a moment',tt);console.log('true',C.c,'read',a.reading(),b.reading());
let p=pattern(),s=0;for(let i=0;i<200;i++){p=pattern();s+=p.reduce((x,y)=>x+y*y,0)/512}console.log('pattern variance',s/200)`);
