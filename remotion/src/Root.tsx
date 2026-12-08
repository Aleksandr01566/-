import React from "react";
import {Composition} from "remotion";
import {AnimationLab} from "./compositions/AnimationLab";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="AnimationLab" component={AnimationLab} durationInFrames={240} fps={24} width={1920} height={1080} />
  </>
);
