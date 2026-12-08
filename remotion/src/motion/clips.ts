import {clamp, pulse, wave} from "./math";
import {makePose} from "./pose";
import type {MotionClip, MotionName} from "./types";

export const clips: Record<MotionName, MotionClip> = {
 idle:(f,c)=>{const p=makePose("idle"); const b=wave(f,c.fps,.22); p.parts.root.y=b*3; p.parts.torso.rotation=b*.7; p.parts.head.rotation=wave(f,c.fps,.17,1)*1.2; p.face.blink=pulse(f,c.fps,1.65,.13); return p;},
 walk:(f,c)=>{const p=makePose("walk"); const a=wave(f,c.fps,1.6); p.parts.root.y=Math.abs(a)*-9; p.parts.leftLeg.rotation=a*25; p.parts.rightLeg.rotation=-a*25; p.parts.leftArm.rotation=-a*20; p.parts.rightArm.rotation=a*20; p.parts.torso.rotation=a*2; return p;},
 run:(f,c)=>{const p=makePose("run"); const a=wave(f,c.fps,2.7); p.parts.root.y=Math.abs(a)*-17; p.parts.root.x=(f/c.fps)*110; p.parts.leftLeg.rotation=a*42; p.parts.rightLeg.rotation=-a*42; p.parts.leftArm.rotation=-a*38; p.parts.rightArm.rotation=a*38; p.parts.torso.rotation=-8; return p;},
 talk:(f,c)=>{const p=clips.idle(f,c); p.label="talk"; p.face.mouth=(Math.sin(f*.72)+1)*.5; p.face.brow=wave(f,c.fps,.8)*2; return p;},
 gesture:(f,c)=>{const p=clips.idle(f,c); p.label="gesture"; p.parts.rightArm.rotation=-55*pulse(f,c.fps,.35,.9); return p;},
 point:(f,c)=>{const p=clips.gesture(f,c); p.label="point"; p.parts.rightArm.rotation=-82; return p;},
 laugh:(f,c)=>{const p=clips.idle(f,c); p.label="laugh"; p.parts.torso.rotation=wave(f,c.fps,3)*5; p.face.mouth=.9; p.face.blink=pulse(f,c.fps,.5,.16); return p;},
 surprised:(f)=>{const p=makePose("surprised"); p.parts.head.y=-8; p.parts.leftArm.rotation=35; p.parts.rightArm.rotation=-35; p.face.mouth=1; p.face.brow=12; return p;},
 react:(f,c)=>{const p=makePose("react"); const k=pulse(f,c.fps,.15,.55); p.parts.root.x=-18*k; p.parts.head.rotation=18*k; p.face.brow=8*k; return p;},
 turn:(f,c)=>{const p=makePose("turn"); const t=clamp(f/c.durationInFrames); p.parts.head.rotation=-35+70*t; p.parts.torso.rotation=-12+24*t; return p;},
 look:(f,c)=>{const p=clips.idle(f,c); p.label="look"; p.face.gazeX=wave(f,c.fps,.35)*.8; p.face.gazeY=-.25; return p;},
 fall:(f,c)=>{const p=makePose("fall"); const t=clamp(f/c.durationInFrames); p.parts.root.y=t*260; p.parts.root.rotation=t*82; p.parts.leftArm.rotation=-95*t; p.parts.rightArm.rotation=105*t; return p;},
 recover:(f,c)=>{const p=makePose("recover"); const t=clamp(f/c.durationInFrames); const settle=1-Math.pow(1-t,3); p.parts.root.y=80*(1-settle); p.parts.root.rotation=25*(1-settle); return p;}
};
