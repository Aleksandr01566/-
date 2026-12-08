import type {MotionPose, PartName, Transform} from "./types";
const neutral: Transform = {x:0,y:0,rotation:0,scaleX:1,scaleY:1};
export const makePose = (label: string): MotionPose => ({parts:{root:{...neutral},torso:{...neutral},head:{...neutral},leftArm:{...neutral},rightArm:{...neutral},leftLeg:{...neutral},rightLeg:{...neutral}},face:{blink:0,mouth:0,brow:0,gazeX:0,gazeY:0},label});
export const setPart = (pose: MotionPose, part: PartName, patch: Partial<Transform>): MotionPose => ({...pose,parts:{...pose.parts,[part]:{...pose.parts[part],...patch}}});
