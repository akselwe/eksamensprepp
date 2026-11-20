import React from "react";
import { interpolate } from "remotion";
import { ArrowDefs, C, DrawPath, Frame, ease, useLine } from "./common";
import { VIDEOS } from "./script";

const lines = VIDEOS.samleband;

type Cell = { r: number; c: number; s: string; stall?: boolean };
const cells: Cell[] = [
  { r: 0, c: 1, s: "IF" }, { r: 0, c: 2, s: "ID" }, { r: 0, c: 3, s: "EX" }, { r: 0, c: 4, s: "MEM" }, { r: 0, c: 5, s: "WB" },
  { r: 1, c: 2, s: "IF" }, { r: 1, c: 3, s: "ID" }, { r: 1, c: 4, s: "ID", stall: true }, { r: 1, c: 5, s: "EX" }, { r: 1, c: 6, s: "MEM" }, { r: 1, c: 7, s: "WB" },
  { r: 2, c: 3, s: "IF" }, { r: 2, c: 4, s: "IF", stall: true }, { r: 2, c: 5, s: "ID" }, { r: 2, c: 6, s: "EX" }, { r: 2, c: 7, s: "MEM" }, { r: 2, c: 8, s: "WB" },
  { r: 3, c: 5, s: "IF" }, { r: 3, c: 6, s: "ID" }, { r: 3, c: 7, s: "EX" }, { r: 3, c: 8, s: "MEM" }, { r: 3, c: 9, s: "WB" },
];
const instr = ["lw  x1, 0(x2)", "add x3, x1, x4", "sub x5, x3, x6", "or  x7, x1, x3"];
const stageColor: Record<string, string> = { IF: "#334155", ID: "#3f3f74", EX: "#1e3a8a", MEM: "#14532d", WB: "#713f12" };

const X = (c: number) => 560 + (c - 1) * 140;
const Y = (r: number) => 290 + r * 120;

const info = [
  "IF → ID → EX → MEM → WB",
  "Uten farer: 5 + (4 − 1) = 8 sykler",
  "Load-use: x1 er klar først etter MEM",
  "Stans: PC og IF/ID holdes, en boble går inn i EX",
  "Forwarding MEM/WB → EX  (x1 til add)",
  "Forwarding EX/MEM → EX  (x3 til sub)",
  "Forwarding MEM/WB → EX  (x3 til or)",
  "5 + 3 + 1 stans = 9 sykler",
];

export const Samleband: React.FC = () => {
  const { idx, local, p } = useLine(lines);
  // syklus-markør per linje
  const ranges: [number, number][] = [[0, 3], [3, 3], [3, 4], [4, 4], [4, 5], [5, 6], [6, 7], [7, 9]];
  const [a, b] = idx >= 0 ? ranges[idx] : [0, 0];
  const cursor = interpolate(p, [0, 0.7], [a, b], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const cur = Math.floor(cursor + 0.001);

  const arrowT = (i: number) => (idx > i ? 1 : idx === i ? ease(local, 20, 25) : 0);

  return (
    <Frame title="Samlebånd og forwarding" subtitle="Load-use, stans og videresending på fire instruksjoner" lines={lines}>
      <svg viewBox="0 0 1920 1080" style={{ position: "absolute", inset: 0 }}>
        <ArrowDefs colors={[C.accent, C.amber]} />
        {/* syklusnumre */}
        {Array.from({ length: 9 }, (_, i) => i + 1).map((c) => (
          <text key={c} x={X(c) + 70} y={250} textAnchor="middle" fontSize={34} fill={c === cur ? C.text : C.muted} fontWeight={c === cur ? 700 : 400}>
            {c}
          </text>
        ))}
        {cur >= 1 && <rect x={X(cur)} y={200} width={140} height={580} rx={14} fill={C.accent} opacity={0.1} />}
        {/* instruksjoner */}
        {instr.map((t, r) => (
          <text key={t} x={110} y={Y(r) + 54} fontSize={38} fontFamily="Menlo, monospace" fill={C.text}>
            {t}
          </text>
        ))}
        {/* celler */}
        {cells.map((d) => {
          const show = d.c <= cur && (!d.stall || idx >= 3);
          if (!show) return null;
          const pulse = idx === 2 && d.r === 0 && d.c === 4;
          return (
            <g key={`${d.r}-${d.c}`}>
              <rect
                x={X(d.c) + 6}
                y={Y(d.r)}
                width={128}
                height={84}
                rx={14}
                fill={d.stall ? "none" : stageColor[d.s]}
                stroke={pulse ? C.amber : d.stall ? C.amber : C.edge}
                strokeWidth={pulse ? 6 : 3}
                strokeDasharray={d.stall ? "12 8" : undefined}
              />
              <text x={X(d.c) + 70} y={Y(d.r) + 55} textAnchor="middle" fontSize={34} fontWeight={600} fill={d.stall ? C.amber : C.text}>
                {d.s}
              </text>
            </g>
          );
        })}
        {idx === 3 && (
          <text x={X(4) + 70} y={Y(1) - 14} textAnchor="middle" fontSize={26} fill={C.amber} opacity={ease(local, 10)}>
            stans
          </text>
        )}
        {/* forwarding-piler */}
        <DrawPath d="M1050 380 L1182 414" t={arrowT(4)} color={C.accent} len={150} />
        <DrawPath d="M1190 500 L1322 534" t={arrowT(5)} color={C.accent} len={150} />
        <DrawPath d="M1330 500 L1400 518 L1400 634 L1460 652" t={arrowT(6)} color={C.accent} len={260} />
        {/* infolinje */}
        {idx >= 0 && (
          <text x={960} y={812} textAnchor="middle" fontSize={46} fontWeight={700} fill={idx === 7 ? C.good : C.text} opacity={ease(local, 4)}>
            {info[idx]}
          </text>
        )}
      </svg>
    </Frame>
  );
};
