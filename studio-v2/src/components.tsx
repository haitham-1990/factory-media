import React from 'react';
import {AbsoluteFill, Img, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {catalog,lookup} from './catalog';
export const C={ink:'#14252B',paper:'#F2EADB',gold:'#E8BA54',teal:'#75BDB5',white:'#FFFAED',dark:'#0B1419'};
const font='Noto Sans Arabic, DejaVu Sans, sans-serif';
const clamp={extrapolateLeft:'clamp' as const,extrapolateRight:'clamp' as const};
const unit=(x:number)=>Math.max(0,Math.min(1,x));
const ease=(x:number)=>{x=unit(x);return x*x*(3-2*x)};
const dir=(i:number)=>[[1,0],[-1,0],[0,1],[0,-1]][i%4];
const rand=(n:number)=>{const x=Math.sin(n*12.9898+78.233)*43758.5453;return x-Math.floor(x)};
export const Paper=({id='paper-ivory',f=0}:{id?:string,f?:number})=>{
 const {family,variant:v}=lookup(catalog.textures,id);
 const paper=['#F2EADB','#E8D6B5','#D6D5CE','#19292E','#DCD2BE'];
 const isGrid=family==='grid';
 const base=family==='paper'?paper[v]:C.ink;
 const light=['#F4C661','#8FD6DE','#FFFFFF','#D9B46A','#F4C661'][v];
 return <AbsoluteFill style={{backgroundColor:base,overflow:'hidden'}}>
 {family==='light'&&<AbsoluteFill style={{background:'radial-gradient(ellipse at '+(v===4?20+60*ease(f/90):[20,78,50,95,20][v])+'% '+[20,28,50,65,38][v]+'%, '+light+'88, transparent 65%)'}}/>}
 {family==='shade'&&<AbsoluteFill style={{background:v<2?'radial-gradient(ellipse, transparent 30%, #000'+(v===0?'66':'CC')+' 100%)':'linear-gradient('+[0,0,90,180,0][v]+'deg,#000A,transparent 65%)'}}/>}
 {isGrid&&<svg width="100%" height="100%" style={{position:'absolute',inset:0,opacity:.18}} viewBox="0 0 1080 1920">
 {Array.from({length:14},(_,i)=><g key={i}>{v!==0&&<path d={'M'+i*84+' 0 V1920 M0 '+i*148+' H1080'} stroke={C.teal} strokeWidth={v===4?3:1}/>}
 {Array.from({length:13},(_,j)=><g key={j}>{v===0?<circle cx={i*84} cy={j*148} r="3" fill={C.teal}/>:v===2?<path d={'M'+(i*84-5)+' '+j*148+'h10 m-5 -5v10'} stroke={C.teal}/>:v===3?<text x={i*84} y={j*148} fontSize="14" fill={C.teal}>{i},{j}</text>:null}</g>)}</g>)}</svg>}
 <svg width="100%" height="100%" style={{position:'absolute',inset:0,opacity:family==='grain'?.13+v*.035:.10}} viewBox="0 0 1080 1920">
 {Array.from({length:family==='grain'?220:110},(_,i)=><circle key={i} cx={rand(i+v*51)*1080} cy={rand(i+512)*1920} r={family==='grain'?1+v*.65+rand(i+12)*2:1.2} fill={i%2?'#FFFFFF':'#000000'}/>)}
 </svg>
 </AbsoluteFill>;
};
export function camera(id:string,f:number,d:number){const {family,variant:v}=lookup(catalog.cameras,id);const p=ease(f/Math.max(1,d-1));let x=0,y=0,s=1.10,r=0;
 if(family==='push')s=1.02+p*[.07,.14,.25][v];
 if(family==='pull')s=1.06+(1-p)*[.08,.16,.25][v];
 if(family==='pan'){const q=dir(v);x=q[0]*(p-.5)*125;y=q[1]*(p-.5)*125;s=1.19;}
 if(family==='tilt'){r=(v?1:-1)*(p-.5)*5;s=1.16;}
 if(family==='orbit'){x=Math.sin(p*Math.PI/2)*(v===1?-90:90);y=v===2?-85*p:35*Math.sin(p*Math.PI);s=1.17;}
 return 'translate('+x+'px,'+y+'px) scale('+s+') rotate('+r+'deg)';
}
export const Type=({id='rise-soft',text,f,fs=78,color=C.ink}:{id?:string,text:string,f:number,fs?:number,color?:string})=>{
 const {family,variant:v}=lookup(catalog.typography,id);
 const p=ease(f/(family==='rise'?[18,10,24][v]:18)); let style:any={fontFamily:font,fontSize:fs,fontWeight:800,lineHeight:1.28,color,direction:'rtl',textAlign:'right',overflow:'hidden',opacity:p};
 let words=text;
 if(family==='rise')style.transform='translateY('+((1-p)*[40,25,90][v])+'px)';
 if(family==='reveal')style.clipPath=['inset(0 0 0 '+(100-100*p)+'%)','inset(0 '+(100-100*p)+'% 0 0)','inset('+(100-100*p)+'% 0 0 0)','inset(0 0 '+(100-100*p)+'% 0)'][v];
 if(family==='scale')style.transform='scale('+(.7+p*.3)+')';
 if(family==='highlight'){style.background=[C.gold,C.teal,C.white][v];style.color=C.ink;style.padding='5px 20px';style.clipPath='inset(0 0 0 '+(100-100*p)+'%)';}
 if(family==='type'){const w=text.split(' ');words=w.slice(0,Math.min(w.length,1+Math.floor(f/(v===0?9:5)))).join(' ');style.opacity=1;}
 if(family==='fade'){style.opacity=ease(f/[24,15,7][v]);if(v===1)style.letterSpacing=(1-p)*2;}
 return <div style={style}>{words}{family==='underline'&&<div style={{width:(p*100)+'%',height:v===0?9:5,background:C.gold,marginTop:10,marginRight:0}}/>}</div>;
};
export const Transition=({id,f,d=22}:{id:string,f:number,d?:number})=>{
 const {family,variant:v}=lookup(catalog.transitions,id);const p=unit(f/d),a=1-ease(p);const [x,y]=dir(v);
 if(p>=1)return null;
 const base:any={position:'absolute',inset:0,pointerEvents:'none',background:C.dark};
 if(family==='wipe')base.clipPath=['inset(0 '+(100*p)+'% 0 0)','inset(0 0 0 '+(100*p)+'%)','inset(0 0 '+(100*p)+'% 0)','inset('+(100*p)+'% 0 0 0)'][v];
 if(family==='iris'){base.background='transparent';base.maskImage='radial-gradient(circle at '+(v===2?'35% 35%':'50% 50%')+', transparent '+(p*(v===1?150:125))+'%, black '+(p*(v===1?150:125)+1)+'%)';base.backgroundColor=C.dark;}
 if(family==='slide'||family==='paper'){base.transform='translate('+100*p*x+'%,'+100*p*y+'%) rotate('+(family==='paper'?(v%2?1:-1)*p*8:0)+'deg)';base.background=family==='paper'?C.paper:C.dark;base.boxShadow='0 0 50px #0006';}
 if(family==='flash'){base.background=[C.white,C.gold,C.dark][v];base.opacity=Math.pow(a,3);}
 if(family==='zoom'){base.opacity=a;base.transform='scale('+(1+p*[.7,-.4,1.2][v])+')';base.background='radial-gradient(ellipse,#F2EADB22,#0B1419)';}
 if(family==='fade')base.opacity=Math.pow(a,[1,3,.5][v]);
 if(family==='split'||family==='shutter')return <AbsoluteFill style={{pointerEvents:'none',overflow:'hidden'}}>{Array.from({length:family==='split'?2:8},(_,i)=><div key={i} style={{position:'absolute',background:C.dark,top:v===0?i*(family==='split'?50:12.5)+'%':0,left:v!==0?i*(family==='split'?50:12.5)+'%':0,width:v===0?'100%':(family==='split'?50:12.5)+'%',height:v===0?(family==='split'?50:12.5)+'%':'100%',transform:'translate('+(v===0?(i%2?1:-1)*p*110:0)+'%,'+(v!==0?(i%2?1:-1)*p*110:0)+'%) rotate('+(v===2?p*10:0)+'deg)'}}/>)}</AbsoluteFill>;
 return <div style={base}/>;
};
export const DataGraphic=({id='bar-basic',f,values=[28,51,76],labels=['أ','ب','ج'],unitLabel='',secondaryValues}:{id?:string,f:number,values?:number[],labels?:string[],unitLabel?:string,secondaryValues?:number[]})=>{
 const {family,variant:v}=lookup(catalog.dataPresets,id);const p=ease(f/55),mx=Math.max(1,...values,...(secondaryValues||[]),...(v===4&&secondaryValues?values.map((a,i)=>a+(secondaryValues[i]||0)):[])),colors=[C.gold,C.teal,'#97A6A6','#D28C68'];
 const rows=values.map((a,i)=>({a,l:labels[i]||String(i+1)}));if(family==='bar'&&v===1)rows.sort((a,b)=>b.a-a.a);
 if(family==='number')return <div style={{fontFamily:font,fontSize:220,fontWeight:800,color:C.gold,textAlign:'center'}}>{v===2?Math.round(values[0]-12+12*p):Math.round(values[0]*p)}{v===1?'%':v===3?' Δ':unitLabel}</div>;
 if(family==='grid'){const n=[10,20,50,100][v],cols=n===10?5:10;return <div style={{display:'grid',gridTemplateColumns:'repeat('+cols+',1fr)',gap:12,padding:22}}>{Array.from({length:n},(_,i)=><div key={i} style={{aspectRatio:'1',borderRadius:5,background:i<n*unit(values[0]/100)*p?C.gold:'#56676A'}}/>)}</div>;}
 if(family==='donut'){const r=[170,150,185][v],stroke=[25,85,48][v];return <svg viewBox="0 0 800 520" width="100%"><circle cx="400" cy="245" r={r} fill="none" stroke="#495B5D" strokeWidth={stroke}/><circle cx="400" cy="245" r={r} fill="none" stroke={v===2?C.teal:C.gold} strokeWidth={stroke} strokeDasharray={(2*Math.PI*r*unit(values[0]/100)*p)+' '+2*Math.PI*r} transform="rotate(-90 400 245)"/><text x="400" y="270" fill={C.white} fontSize="75" textAnchor="middle">{Math.round(values[0]*p)}%</text></svg>}
 if(family==='line'){const coords=values.map((a,i)=>[85+i*630/Math.max(1,values.length-1),420-a/mx*310]);const path=coords.map((xy,i)=>(i?'L':'M')+xy.join(' ')).join(' ');return <svg viewBox="0 0 800 520" width="100%"><path d="M85 60V420H735" fill="none" stroke="#60777B" strokeWidth="2"/>{v===2&&<path d={path+' L715 420 H85Z'} fill={C.teal} opacity=".22"/>}<path d={path} stroke={C.gold} strokeWidth="9" strokeLinecap="round" strokeLinejoin="round" fill="none" pathLength="1" strokeDasharray={p+' 1'}/>{v!==0&&coords.map((xy,i)=><circle key={i} cx={xy[0]} cy={xy[1]} r={v===1?12:7} fill={C.teal} opacity={p}/>)}{v===3&&secondaryValues&&<path d={secondaryValues.map((a,i)=>(i?'L':'M')+(85+i*630/Math.max(1,secondaryValues.length-1))+' '+(420-a/mx*310)).join(' ')} stroke={C.teal} strokeWidth="5" fill="none" strokeDasharray="9 8"/>}</svg>;}
 return <div style={{display:'flex',flexDirection:'column',gap:30,padding:25,fontFamily:font,direction:'rtl'}}>{rows.map(({a,l},i)=><div key={i}><div style={{display:'flex',justifyContent:'space-between',fontSize:35,color:C.white}}><span>{l}</span><b>{Math.round(a*p)} {unitLabel}</b></div><div style={{height:36,background:'#415456',marginTop:8,display:'flex',direction:'rtl'}}>{v===4&&secondaryValues?<><div style={{width:a/mx*p*100+'%',background:C.gold}}/><div style={{width:(secondaryValues[i]||0)/mx*p*100+'%',background:C.teal}}/></>:<div style={{width:a/mx*p*100+'%',background:v===2?(i===0?C.gold:'#768A8B'):v===3?colors[i%4]:C.gold}}/>}</div></div>)}</div>;
};
type Pt={x:number,y:number,label:string};
export const MapGraphic=({id='route-direct',f,points=[{x:120,y:280,label:'أ'},{x:390,y:110,label:'ب'},{x:680,y:325,label:'ج'}],outline}:{id?:string,f:number,points?:Pt[],outline?:string})=>{
 const {family,variant:v}=lookup(catalog.maps,id),p=ease(f/60);
 const a=points[0],b=points[points.length-1],path=v===0?'M'+a.x+' '+a.y+' Q400 0 '+b.x+' '+b.y:points.map((pt,i)=>(i?'L':'M')+pt.x+' '+pt.y).join(' ');
 return <svg viewBox="0 0 800 520" width="100%" style={{fontFamily:font}}>
 <rect x="2" y="2" width="796" height="516" rx="18" fill="#203C44" stroke="#607B7C"/>
 {Array.from({length:9},(_,i)=><path key={i} d={'M'+i*100+' 0V520 M0 '+i*65+'H800'} stroke="#FFFFFF" opacity=".08"/>)}
 {outline?<path d={outline} fill="#6B8D83" stroke="#B9CEC0" strokeWidth="2"/>:<text x="400" y="460" fill="#B9CEC0" fontSize="22" textAnchor="middle">مخطط توضيحي غير جغرافي</text>}
 {family==='route'&&<path d={path} pathLength="1" stroke={C.gold} strokeWidth={v===4?12:6} fill="none" strokeDasharray={p+' 1'} strokeLinecap="round" opacity={v===4?.75:1}/>}
 {family==='route'&&v===2&&<path d={path} stroke="#203C44" strokeWidth="3" strokeDasharray="10 12" fill="none" opacity={p}/>}
 {points.slice(0,family==='focus'&&v!==3?1:family==='compare'&&v===0?2:points.length).map((pt,i)=><g key={i} opacity={ease(p*2-i*.2)}>{family==='focus'&&<circle cx={pt.x} cy={pt.y} r={(30+v*12)*p} fill="#E8BA5433" stroke={C.gold} strokeWidth="3"/>}<circle cx={pt.x} cy={pt.y} r={10+i*2} fill={i===0?C.gold:C.teal}/><text x={pt.x} y={pt.y-24} fontSize="26" fill={C.white} textAnchor="middle">{pt.label}</text></g>)}
 {family==='compare'&&<path d={'M'+a.x+' '+a.y+' L'+b.x+' '+b.y} stroke={C.teal} strokeDasharray="8 8" strokeWidth={2+v}/>}
 </svg>;
};
export const Archive=({file,style={}}:{file:string,style?:any})=><Img src={staticFile(file)} style={{width:'100%',height:'100%',objectFit:'cover',...style}}/>;
export type Shot={scene:string,camera:string,type:string,transition:string,texture:string,title:string,subtitle:string,asset?:string,secondary?:string,credit?:string,values?:number[],secondaryValues?:number[],labels?:string[],graphic?:string,archiveLabel?:string,points?:Pt[],outline?:string,frames:number};
export const Scene=({shot,f}:{shot:Shot,f:number})=>{
 const {family,variant:v}=lookup(catalog.scenes,shot.scene),p=ease(f/24),paper=['archive','document','timeline'].includes(family),ink=paper?C.ink:C.white;
 const photo=shot.asset||'earthrise.jpg';
 return <AbsoluteFill style={{overflow:'hidden',fontFamily:font,direction:'rtl',color:ink}}>
 <Paper id={shot.texture} f={f}/>
 {family==='archive'&&<>
 <div style={{position:'absolute',left:v===2?130:55,right:v===2?130:55,top:v===0?230:285,height:v===0?970:760,transform:'rotate('+(v===4?-3:v===1?2:0)+'deg) translateY('+((1-p)*60)+'px)',background:C.dark,padding:13,boxShadow:'0 20px 55px #0006',overflow:'hidden'}}>
 <div style={{width:'100%',height:'100%',overflow:'hidden',transform:camera(shot.camera,f,shot.frames)}}><Archive file={photo} style={{objectFit:v===0?'contain':'cover'}}/></div></div>
 {v===3&&shot.secondary&&<div style={{position:'absolute',left:85,top:850,width:440,height:390,border:'9px solid #F2EADB',transform:'rotate(-8deg)',boxShadow:'0 15px 40px #0007'}}><Archive file={shot.secondary}/></div>}
 {v===4&&<div style={{position:'absolute',left:40,top:910,width:410,height:290,border:'8px solid #F2EADB',transform:'rotate(-8deg) translateX('+((1-p)*-100)+'px)',boxShadow:'0 15px 40px #0007'}}><Archive file={shot.secondary||photo}/></div>}
 <div style={{position:'absolute',top:120,left:75,right:75,fontSize:32,fontWeight:700,color:ink,letterSpacing:1}}>{shot.archiveLabel||'من الأرشيف'} <span style={{color:'#9F7423'}}>●</span></div></>}
 {family==='document'&&<div style={{position:'absolute',top:230,left:80,right:80,height:875,transform:'rotate('+(v===2?-4:2)+'deg) translateY('+((1-p)*65)+'px)',background:'#FCF6E9',boxShadow:'0 14px 42px #0004',padding:34}}>
 <div style={{borderBottom:'2px solid #B8AE9C',paddingBottom:20,fontSize:28,color:'#766750'}}>بطاقة أرشيفية / تصميم توضيحي</div>
 <div style={{height:550,marginTop:28,overflow:'hidden'}}><Archive file={photo} style={{objectFit:'contain',background:'#17252A',transform:camera(shot.camera,f,shot.frames)}}/></div>
 <div style={{marginTop:25,fontSize:38,fontWeight:700,background:v===1?'linear-gradient(transparent 30%,#E8BA5488 30%,#E8BA5488 85%,transparent 85%)':'none'}}>{shot.credit||'صورة من الأرشيف'}</div></div>}
 {family==='timeline'&&<div style={{position:'absolute',top:210,left:76,right:76,height:950}}>
 <div style={{position:'absolute',right:v===1?0:72,top:v===1?450:65,width:v===1?'100%':7,height:v===1?7:720,background:'#B5A78F'}}/>
 {(shot.labels||[]).map((l,i)=><div key={i} style={{position:'absolute',right:v===1?i*31+'%':45,top:v===1?350:90+i*260,opacity:ease((f-i*12)/20),fontSize:37,fontWeight:700,display:'flex',alignItems:'center',gap:18}}><span style={{display:'inline-block',width:27,height:27,borderRadius:99,background:i===1?C.gold:C.ink}}/>{l}</div>)}
 {v!==1&&<div style={{position:'absolute',left:15,top:220,width:470,height:480,border:'9px solid #F9F1E2',boxShadow:'0 15px 40px #0005',transform:'rotate(-5deg)'}}><Archive file={photo}/></div>}</div>}
 {family==='data'&&<div style={{position:'absolute',top:340,left:65,right:65,height:800,display:'flex',alignItems:'center'}}><div style={{width:'100%'}}><DataGraphic id={shot.graphic||['number-count','bar-basic','line-trend','donut-thin'][v]} f={f} values={shot.values||[0]} labels={shot.labels} secondaryValues={shot.secondaryValues}/></div></div>}
 {family==='map'&&<div style={{position:'absolute',left:65,right:65,top:345}}><MapGraphic id={shot.graphic||['route-direct','focus-city','compare-two'][v]} f={f} points={shot.points} outline={shot.outline}/></div>}
 {family==='science'&&<div style={{position:'absolute',left:0,right:0,top:230,height:900}}><svg width="100%" height="100%" viewBox="0 0 1080 900"><defs><radialGradient id="moon"><stop stopColor="#DDDDC9"/><stop offset="1" stopColor="#596264"/></radialGradient><radialGradient id="earth"><stop stopColor="#8EC7D3"/><stop offset="1" stopColor="#285368"/></radialGradient></defs>
 {v===0?<><circle cx="540" cy="430" r="315" fill="none" stroke="#D7D4C9" strokeDasharray="11 13" strokeWidth="3"/><circle cx="540" cy="430" r="213" fill="url(#moon)"/>{Array.from({length:12},(_,i)=><circle key={i} cx={540+(rand(i)-.5)*260} cy={430+(rand(i+43)-.5)*260} r={15+rand(i+3)*35} fill="#566366" opacity=".22"/>)}<circle cx={540+315*Math.cos(-1.5+f/shot.frames*Math.PI*1.8)} cy={430+315*Math.sin(-1.5+f/shot.frames*Math.PI*1.8)} r="15" fill={C.gold}/></>:v===1?<><circle cx="270" cy="450" r="185" fill="url(#earth)"/><circle cx="760" cy="450" r="92" fill="url(#moon)"/><path d="M270 690H760" stroke={C.gold} strokeWidth="4" strokeDasharray="10 12"/></>:<><circle cx="270" cy="320" r="100" fill="url(#earth)"/><circle cx="770" cy="580" r="170" fill="url(#moon)"/><path d="M340 380 Q600 350 700 480" fill="none" stroke={C.gold} strokeWidth="8" pathLength="1" strokeDasharray={ease(f/70)+' 1'}/></>}
 <text x="540" y="860" fill="#D8D7CE" fontSize="28" textAnchor="middle">رسم توضيحي • غير مقياسي</text></svg></div>}
 {family==='editorial'&&<><div style={{position:'absolute',inset:0,opacity:v===2?.48:.24,transform:camera(shot.camera,f,shot.frames)}}><Archive file={photo}/></div><AbsoluteFill style={{background:'linear-gradient(180deg,#0B1419AA,transparent 25%,#0B1419DD 77%)'}}/><div style={{position:'absolute',top:290,left:90,right:90,fontSize:v===1?200:300,color:C.gold,opacity:.65,textAlign:'center',fontWeight:800}}>{v===0?'؟':v===1?'«':'●'}</div></>}
 <div style={{position:'absolute',left:76,right:76,bottom:205,display:'flex',flexDirection:'column',gap:18}}>
 <div style={{width:105,height:8,background:C.gold,marginBottom:7}}/><Type id={shot.type} text={shot.title} f={f} fs={family==='editorial'?102:78} color={ink}/>
 <div style={{fontSize:43,lineHeight:1.5,fontWeight:500,color:ink,opacity:ease((f-12)/24)}}>{shot.subtitle}</div>
 </div>
 <div style={{position:'absolute',bottom:85,left:75,right:75,borderTop:'1px solid '+(paper?'#9D9380':'#7C8B8B'),paddingTop:18,display:'flex',justifyContent:'space-between',gap:10,fontSize:25,opacity:.85}}><span>{shot.credit||'رسم توضيحي'}</span><span>وثائقي / مسودة</span></div>
 </AbsoluteFill>;
};
