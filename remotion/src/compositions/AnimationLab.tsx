import React from "react";
import {AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig} from "remotion";
import {clips} from "../motion";
import type {MotionName, PartName} from "../motion";

const sequence: MotionName[] = ["idle","walk","run","talk","gesture","point","laugh","surprised","react","turn","look","fall","recover"];
const Part: React.FC<{name:string; x:number;y:number;w:number;h:number;rotation:number;color:string}> = ({name,x,y,w,h,rotation,color}) => <div style={{position:"absolute",left:x,top:y,width:w,height:h,background:color,borderRadius:18,transform:`translate(-50%,-50%) rotate(${rotation}deg)`,transformOrigin:"50% 8%",boxShadow:"0 12px 28px #0005"}} data-part={name}/>;
export const AnimationLab: React.FC = () => {
 const frame=useCurrentFrame(); const {fps,durationInFrames}=useVideoConfig();
 const segment=Math.floor(frame/(durationInFrames/sequence.length)); const motion=sequence[Math.min(segment,sequence.length-1)];
 const localFrame=frame-segment*(durationInFrames/sequence.length); const pose=clips[motion](localFrame,{fps,durationInFrames:Math.ceil(durationInFrames/sequence.length)});
 const cx=960+pose.parts.root.x; const cy=535+pose.parts.root.y;
 const angle=(part:PartName)=>pose.parts[part].rotation;
 const statusY=interpolate(frame,[0,durationInFrames],[0,1]);
 return <AbsoluteFill style={{background:"linear-gradient(145deg,#111827,#26364b 58%,#101827)",fontFamily:"Arial,sans-serif",color:"#f8fafc",overflow:"hidden"}}>
  <div style={{position:"absolute",inset:0,backgroundImage:"linear-gradient(#ffffff0a 1px,transparent 1px),linear-gradient(90deg,#ffffff0a 1px,transparent 1px)",backgroundSize:"64px 64px"}}/>
  <div style={{position:"absolute",top:62,left:80,fontSize:24,letterSpacing:5,color:"#93c5fd"}}>SERIES PIPELINE / REMOTION LAB</div>
  <div style={{position:"absolute",top:112,left:80,fontSize:52,fontWeight:800}}>MOTION LIBRARY TEST</div>
  <div style={{position:"absolute",top:190,left:82,fontSize:22,color:"#cbd5e1"}}>Technical rig preview — final character artwork not connected yet</div>
  <div style={{position:"absolute",left:cx,top:cy,width:250,height:360,transform:`translate(-50%,-50%) rotate(${pose.parts.root.rotation}deg)`}}>
   <Part name="torso" x={125} y={180} w={126} h={190} rotation={angle("torso")} color="#0f766e"/>
   <Part name="head" x={125} y={57+pose.parts.head.y} w={112} h={112} rotation={angle("head")} color="#f1c6a8"/>
   <Part name="leftArm" x={48} y={175} w={38} h={145} rotation={angle("leftArm")} color="#f59e0b"/>
   <Part name="rightArm" x={202} y={175} w={38} h={145} rotation={angle("rightArm")} color="#f59e0b"/>
   <Part name="leftLeg" x={91} y={300} w={44} h={145} rotation={angle("leftLeg")} color="#64748b"/>
   <Part name="rightLeg" x={158} y={300} w={44} h={145} rotation={angle("rightLeg")} color="#64748b"/>
   <div style={{position:"absolute",left:125,top:55,width:112,height:112,transform:"translate(-50%,-50%)",display:"flex",alignItems:"center",justifyContent:"center",gap:20,color:"#172033",fontSize:26}}>● ●</div>
   <div style={{position:"absolute",left:125,top:93,width:24,height:Math.max(3,pose.face.mouth*18),borderRadius:"50%",background:"#7f1d1d",transform:"translateX(-50%)"}}/>
  </div>
  <div style={{position:"absolute",right:90,top:330,width:420,padding:32,border:"1px solid #64748b",borderRadius:22,background:"#0b1220cc"}}>
   <div style={{fontSize:17,color:"#93c5fd",letterSpacing:3}}>ACTIVE CLIP</div><div style={{fontSize:44,fontWeight:800,marginTop:12}}>{motion.toUpperCase()}</div>
   <div style={{marginTop:22,fontSize:18,color:"#cbd5e1"}}>Clip {segment+1} / {sequence.length}</div>
   <div style={{height:7,background:"#334155",borderRadius:9,marginTop:12,overflow:"hidden"}}><div style={{height:"100%",width:`${statusY*100}%`,background:"#38bdf8"}}/></div>
   <div style={{marginTop:24,fontSize:16,lineHeight:1.7,color:"#94a3b8"}}>13 reusable motion states · frame-driven · 24 fps · deterministic preview</div>
  </div>
  <div style={{position:"absolute",bottom:58,left:80,fontSize:18,color:"#94a3b8"}}>This is a technical motion test, not approved character artwork.</div>
 </AbsoluteFill>;
};
