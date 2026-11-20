import React from "react";
import { Composition } from "remotion";
import { FPS, H, W, timeline } from "./common";
import { VIDEOS } from "./script";
import { Samleband } from "./Samleband";

// Én <Composition> per video. Lengden følger talen (timeline regner den ut fra durations.json).
export const Root: React.FC = () => (
  <>
    <Composition id="Samleband" component={Samleband} durationInFrames={timeline(VIDEOS.samleband).total} fps={FPS} width={W} height={H} />
  </>
);
