import React from 'react';
import {AbsoluteFill, Composition, Img, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig, registerRoot} from 'remotion';
const font='Noto Sans Arabic, Arial, sans-serif';
const color={paper:'#F5F0E5',ink:'#13252E',gold:'#F1C353'};
const clamp={extrapolateLeft:'clamp' as const,extrapolateRight:'clamp' as const};
function Film(){
 const f=useCurrentFrame(),{fps}=useVideoConfig();
 const shot=Math.min(2,Math.floor(f/90)), t=f-shot*90;
 const enter=spring({frame:t,fps,config:{damping:20,stiffness:95}});
 const zoom=interpolate(f,[0,270],[1.06,1.25],clamp);
 const imageOpacity=interpolate(t,[0,9],[0,1],clamp);
 return <AbsoluteFill style={{backgroundColor:color.ink,color:color.paper,fontFamily:font,direction:'rtl',overflow:'hidden'}}>
  <AbsoluteFill style={{opacity:shot===1?.24:1}}>
   <Img src={staticFile('earthrise.jpg')} style={{width:'100%',height:'100%',objectFit:'cover',transform:'scale('+zoom+')'}}/>
  </AbsoluteFill>
  <AbsoluteFill style={{background:'linear-gradient(180deg,rgba(7,16,24,.75) 0%,transparent 37%,rgba(7,16,24,.15) 55%,rgba(7,16,24,.98) 100%)'}}/>
  <div style={{position:'absolute',right:72,top:80,fontSize:30,fontWeight:700,background:color.gold,color:color.ink,padding:'8px 22px'}}>من الأرشيف • ١٩٦٨</div>
  {shot===1 && <svg width="1080" height="1920" viewBox="0 0 1080 1920" style={{position:'absolute',inset:0,opacity:imageOpacity}}>
    <circle cx="540" cy="720" r="310" fill="none" stroke="#F5F0E5" strokeDasharray="12 15" strokeWidth="3"/>
    <circle cx="540" cy="720" r="200" fill="#9A9D9A" stroke="#F5F0E5" strokeWidth="2"/>
    {[[-65,-40,41],[52,65,66],[65,-90,32],[-92,90,22]].map(([x,y,r],i)=><circle key={i} cx={540+x} cy={720+y} r={r} fill="#707C7D" opacity=".7"/>)}
    <circle cx={540+310*Math.cos(t/90*Math.PI*1.5-1.5)} cy={720+310*Math.sin(t/90*Math.PI*1.5-1.5)} r="13" fill={color.gold}/>
    <text x="540" y="1160" textAnchor="middle" fill={color.paper} fontSize="36" fontFamily={font}>رسم توضيحي للمدار</text>
  </svg>}
  <div style={{position:'absolute',right:72,left:72,bottom:205,transform:'translateY('+((1-enter)*70)+'px)',opacity:enter}}>
    <div style={{width:110,height:10,background:color.gold,marginBottom:26}}/>
    <div style={{fontSize:88,fontWeight:800,lineHeight:1.3}}>{['ذهبوا إلى القمر…','أبولو ٨','شروق الأرض'][shot]}</div>
    <div style={{fontSize:47,lineHeight:1.65,marginTop:20}}>{['فعادوا بصورة للأرض.','أول رحلة بشرية تدور حول القمر.','٢٤ ديسمبر ١٩٦٨'][shot]}</div>
  </div>
  <div style={{position:'absolute',left:72,right:72,bottom:100,display:'flex',justifyContent:'space-between',fontSize:25,color:'#D9D8D3'}}>
   <span>الصورة: ناسا / وليام أندرس</span><span>اختبار إخراج</span>
  </div>
  <div style={{position:'absolute',bottom:0,right:0,height:12,background:color.gold,width:(f/269*100)+'%'}}/>
 </AbsoluteFill>;
}
function Root(){return <Composition id="ArchiveSmoke" component={Film} durationInFrames={270} fps={30} width={1080} height={1920}/>;}
registerRoot(Root);
