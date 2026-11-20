import React from "react";
import { AbsoluteFill, Audio, Sequence, interpolate, staticFile, useCurrentFrame, Easing } from "remotion";
import durations from "./durations.json";
import { Line } from "./script";

export const FPS = 30;
export const W = 1920;
export const H = 1080;
const GAP = 0.45; // sekunder pause mellom linjene
const INTRO = 1.6; // tittelkort
const OUTRO = 1.5;

export const C = {
  bg: "#0f172a",
  panel: "#1e293b",
  edge: "#475569",
  text: "#e2e8f0",
  muted: "#94a3b8",
  accent: "#3b82f6",
  good: "#22c55e",
  bad: "#ef4444",
  amber: "#f59e0b",
  violet: "#a78bfa",
};

const dur = durations as Record<string, number>;

export const timeline = (lines: Line[]) => {
  const starts: number[] = [];
  let t = INTRO;
  for (const l of lines) {
    starts.push(Math.round(t * FPS));
    t += (dur[l.id] ?? 5) + GAP;
  }
  return { starts, total: Math.round((t + OUTRO) * FPS) };
};

// Hvilken linje er vi i, og hvor langt inn (0..1)?
export const useLine = (lines: Line[]) => {
  const frame = useCurrentFrame();
  const { starts } = timeline(lines);
  let idx = -1;
  for (let i = 0; i < starts.length; i++) if (frame >= starts[i]) idx = i;
  const len = idx >= 0 ? Math.round((dur[lines[idx].id] ?? 5) * FPS) : 1;
  const local = idx >= 0 ? frame - starts[idx] : frame;
  const p = Math.min(1, Math.max(0, local / len));
  return { idx, local, p, frame };
};

// Mykt 0→1 fra et bestemt tidspunkt (i frames) etter linjestart
export const ease = (local: number, from = 0, len = 15) =>
  interpolate(local, [from, from + len], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
    easing: Easing.out(Easing.cubic),
  });

export const Narration: React.FC<{ lines: Line[] }> = ({ lines }) => {
  const { starts } = timeline(lines);
  return (
    <>
      {lines.map((l, i) => (
        <Sequence key={l.id} from={starts[i]} durationInFrames={Math.round(((dur[l.id] ?? 5) + 0.2) * FPS)}>
          <Audio src={staticFile(`audio/${l.id}.mp3`)} />
        </Sequence>
      ))}
    </>
  );
};

export const Caption: React.FC<{ lines: Line[] }> = ({ lines }) => {
  const { idx, local } = useLine(lines);
  if (idx < 0) return null;
  const o = ease(local, 0, 8);
  return (
    <div
      style={{
        position: "absolute",
        left: 160,
        right: 160,
        bottom: 48,
        textAlign: "center",
        fontSize: 34,
        lineHeight: 1.35,
        color: C.text,
        opacity: o,
        background: "rgba(15,23,42,0.85)",
        padding: "14px 28px",
        borderRadius: 14,
      }}
    >
      {lines[idx].text}
    </div>
  );
};

export const Frame: React.FC<{ title: string; subtitle: string; lines: Line[]; children: React.ReactNode }> = ({
  title,
  subtitle,
  lines,
  children,
}) => {
  const frame = useCurrentFrame();
  const intro = 1 - interpolate(frame, [INTRO * FPS - 12, INTRO * FPS], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <AbsoluteFill style={{ background: C.bg, fontFamily: "Inter, Helvetica Neue, Arial, sans-serif", color: C.text }}>
      <div style={{ position: "absolute", left: 80, top: 44, fontSize: 30, color: C.muted }}>
        TDT4160 · <span style={{ color: C.text, fontWeight: 600 }}>{title}</span>
      </div>
      {children}
      <Caption lines={lines} />
      <Narration lines={lines} />
      {intro > 0 && (
        <AbsoluteFill style={{ background: C.bg, opacity: intro, justifyContent: "center", alignItems: "center" }}>
          <div style={{ fontSize: 84, fontWeight: 700 }}>{title}</div>
          <div style={{ fontSize: 38, color: C.muted, marginTop: 18 }}>{subtitle}</div>
        </AbsoluteFill>
      )}
    </AbsoluteFill>
  );
};

// Pil som tegnes fram (lengde i px ca.)
export const DrawPath: React.FC<{ d: string; t: number; color: string; width?: number; len?: number; dash?: boolean }> = ({
  d,
  t,
  color,
  width = 6,
  len = 400,
  dash,
}) => (
  <g opacity={t > 0 ? 1 : 0}>
    <path
      d={d}
      fill="none"
      stroke={color}
      strokeWidth={width}
      strokeLinecap="round"
      strokeDasharray={dash ? "14 10" : `${len}`}
      strokeDashoffset={dash ? 0 : len * (1 - t)}
      markerEnd={t > 0.95 ? `url(#arrow-${color.slice(1)})` : undefined}
    />
  </g>
);

export const ArrowDefs: React.FC<{ colors: string[] }> = ({ colors }) => (
  <defs>
    {colors.map((c) => (
      <marker key={c} id={`arrow-${c.slice(1)}`} viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" markerHeight="4" orient="auto">
        <path d="M0 0L10 5L0 10z" fill={c} />
      </marker>
    ))}
  </defs>
);
