export type PartName = "root" | "torso" | "head" | "leftArm" | "rightArm" | "leftLeg" | "rightLeg";
export type Transform = {x: number; y: number; rotation: number; scaleX: number; scaleY: number};
export type FaceState = {blink: number; mouth: number; brow: number; gazeX: number; gazeY: number};
export type MotionPose = {parts: Record<PartName, Transform>; face: FaceState; label: string};
export type MotionName = "idle" | "walk" | "run" | "talk" | "gesture" | "point" | "laugh" | "surprised" | "react" | "turn" | "look" | "fall" | "recover";
export type MotionContext = {fps: number; durationInFrames: number; seed?: number};
export type MotionClip = (frame: number, context: MotionContext) => MotionPose;
