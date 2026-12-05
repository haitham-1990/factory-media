import React from 'react';
import {AbsoluteFill,Composition,Sequence,Audio,staticFile,useCurrentFrame,registerRoot,interpolate} from 'remotion';
import {catalog} from './catalog';
import {Scene,Transition,Paper,Type,DataGraphic,MapGraphic,camera,C,Shot} from './components';
const common={camera:'push-soft',type:'rise-soft',transition:'wipe-right',texture:'paper-ivory',credit:'ناسا / أرشيف أبولو ٨'};
const project:Shot[]=[
 {...common,scene:'archive-collage',asset:'earthrise.jpg',secondary:'crew.jpg',title:'ذهبوا إلى القمر…',subtitle:'فعادوا بصورة غيّرت نظرتنا للأرض.',frames:150},
 {...common,scene:'document-highlight',asset:'crew.jpg',title:'ثلاثة رواد',subtitle:'بورمان، لوفيل، أندرس.',camera:'pan-left',type:'highlight-gold',transition:'paper-left',frames:135},
 {...common,scene:'timeline-vertical',asset:'van.jpg',title:'٢١ ديسمبر ١٩٦٨',subtitle:'انطلاق أبولو ٨.',labels:['٢١ ديسمبر','٢٤ ديسمبر','٢٧ ديسمبر'],type:'underline-sweep',transition:'shutter-horizontal',frames:135},
 {...common,scene:'science-orbit',texture:'grid-coordinate',title:'حول القمر',subtitle:'أول رحلة بشرية تدخل مدار القمر.',type:'reveal-right',credit:'رسم توضيحي / ناسا للحقائق',transition:'iris-open',frames:150},
 {...common,scene:'archive-hero',asset:'earthrise.jpg',title:'شروق الأرض',subtitle:'٢٤ ديسمبر ١٩٦٨ • وليام أندرس',type:'rise-deep',camera:'pull-soft',transition:'flash-dark',frames:165},
 {...common,scene:'editorial-payoff',asset:'earthrise.jpg',texture:'light-cool',title:'كوكبنا…',subtitle:'صورة واحدة. منظور مختلف.',type:'rise-soft',transition:'fade-soft',frames:120}
];
const duration=project.reduce((a,s)=>a+s.frames,0);
function CurrentShot({shot}:{shot:Shot}){const f=useCurrentFrame();return <><Scene shot={shot} f={f}/><Transition id={shot.transition} f={f} d={18}/></>}
function Documentary(){let offset=0;return <AbsoluteFill>{project.map((shot,i)=>{const start=offset;offset+=shot.frames;return <Sequence key={i} from={start} durationInFrames={shot.frames}><CurrentShot shot={shot}/><Audio src={staticFile('sfx/'+(i===0?'impact-04':'whoosh-03')+'.wav')} volume={.2}/></Sequence>})}<Audio src={staticFile('sfx/ambient-02.wav')} loop volume={.12}/></AbsoluteFill>;}
const demoShot=(id:string,i:number):Shot=>({...common,scene:id,title:'عنوان المشهد',subtitle:'نموذج تصميم • بيانات تجريبية',asset:'earthrise.jpg',secondary:'crew.jpg',credit:'تجربة بصرية / صورة ناسا',texture:i<12?'paper-ivory':'grid-dots',frames:90});
function Gallery(){return <AbsoluteFill style={{background:'#0A1419',display:'grid',gridTemplateColumns:'repeat(5, 1fr)',gridTemplateRows:'repeat(5, 1fr)',gap:6,padding:10}}>{catalog.scenes.map((s,i)=><div key={s.id} style={{position:'relative',overflow:'hidden',background:'#14252B'}}><div style={{width:1080,height:1920,transform:'scale(.19)',transformOrigin:'top left',position:'absolute'}}><Scene shot={demoShot(s.id,i)} f={65}/></div><div style={{position:'absolute',left:0,right:0,bottom:0,background:'#0B1419E8',color:'white',fontSize:14,fontFamily:'sans-serif',padding:5}}>{s.id}</div></div>)}</AbsoluteFill>}
type Cat=keyof typeof catalog;
const testFamilies:Cat[]=['transitions','cameras','typography','dataPresets','maps','textures'];
const tests=testFamilies.flatMap(k=>catalog[k].map(p=>({category:k,id:p.id})));
function PresetTest(){const f=useCurrentFrame(),i=Math.min(tests.length-1,Math.floor(f/36)),t=f%36;const test=tests[i],frame=t*2;
 return <AbsoluteFill style={{background:C.ink,color:C.white,fontFamily:'Noto Sans Arabic, sans-serif',overflow:'hidden'}}>
 <Paper id={test.category==='textures'?test.id:'grid-dots'} f={frame}/>
 <div style={{position:'absolute',top:90,left:80,right:80,fontSize:48,fontWeight:700}}>{test.category} / {test.id}</div>
 <div style={{position:'absolute',top:450,left:90,right:90,height:950,display:'flex',alignItems:'center',justifyContent:'center'}}>
 {test.category==='transitions'&&<div style={{position:'relative',width:'100%',height:850,background:C.gold,overflow:'hidden'}}><div style={{fontSize:130,color:C.ink,textAlign:'center',paddingTop:270}}>A</div><Transition id={test.id} f={t} d={34}/></div>}
 {test.category==='cameras'&&<div style={{width:700,height:750,overflow:'hidden',background:C.gold}}><div style={{width:'100%',height:'100%',transform:camera(test.id,t,36),background:'repeating-linear-gradient(45deg,#E8BA54 0px,#E8BA54 60px,#14252B 60px,#14252B 120px)'}}/></div>}
 {test.category==='typography'&&<Type id={test.id} text="المعرفة تصنع الفرق" f={frame} color={C.white} fs={110}/>}
 {test.category==='dataPresets'&&<div style={{width:'100%'}}><DataGraphic id={test.id} f={frame} values={[62,45,81,32]} labels={['أ','ب','ج','د']}/></div>}
 {test.category==='maps'&&<div style={{width:'100%'}}><MapGraphic id={test.id} f={frame}/></div>}
 </div><div style={{position:'absolute',bottom:160,left:80,right:80,fontSize:42,textAlign:'center'}}>اختبار مكوّن • بيانات توضيحية</div>
 </AbsoluteFill>;}
function Root(){return <><Composition id="Documentary" component={Documentary} durationInFrames={duration} fps={30} width={1080} height={1920}/><Composition id="Gallery" component={Gallery} durationInFrames={1} fps={30} width={1080} height={1920}/><Composition id="PresetTest" component={PresetTest} durationInFrames={tests.length*36} fps={30} width={1080} height={1920}/></>}
registerRoot(Root);
