// Lager lydklipp for hver linje i src/script.ts og skriver varigheter til src/durations.json.
// Bruker ElevenLabs hvis ELEVENLABS_API_KEY er satt i .env i dette prosjektet, ellers macOS-stemmen (SAY_VOICE, standard Nora = norsk).
// Nøkkelen skal ligge i DETTE prosjektets .env. Hent den aldri fra andre prosjekter.
// Kjør: npx tsx scripts/voice.mts
import "dotenv/config";
import { execFileSync } from "node:child_process";
import { mkdirSync, writeFileSync, existsSync, readFileSync } from "node:fs";
import { join } from "node:path";
import { VIDEOS } from "../src/script";

const KEY = process.env.ELEVENLABS_API_KEY;
const VOICE = process.env.ELEVENLABS_VOICE_ID ?? "";
const OUT = join(process.cwd(), "public", "audio");
mkdirSync(OUT, { recursive: true });

const durFile = join(process.cwd(), "src", "durations.json");
const durations: Record<string, number> = existsSync(durFile) ? JSON.parse(readFileSync(durFile, "utf8")) : {};
const engine = KEY && VOICE ? "elevenlabs" : "say";
console.log("Stemme:", engine);

for (const lines of Object.values(VIDEOS)) {
  for (const line of lines) {
    const mp3 = join(OUT, `${line.id}.mp3`);
    if (!process.env.FORCE && existsSync(mp3) && durations[line.id]) continue; // hopp over ferdige klipp
    if (engine === "elevenlabs") {
      const res = await fetch(`https://api.elevenlabs.io/v1/text-to-speech/${VOICE}?output_format=mp3_44100_128`, {
        method: "POST",
        headers: { "xi-api-key": KEY!, "Content-Type": "application/json" },
        body: JSON.stringify({ text: line.text, model_id: "eleven_multilingual_v2" }),
      });
      if (!res.ok) throw new Error(`${line.id}: HTTP ${res.status} ${await res.text()}`);
      writeFileSync(mp3, Buffer.from(await res.arrayBuffer()));
    } else {
      const aiff = join(OUT, `${line.id}.aiff`);
      execFileSync("say", ["-v", process.env.SAY_VOICE ?? "Nora", "-r", "170", "-o", aiff, line.text]); // SAY_VOICE=Samantha for engelsk
      execFileSync("ffmpeg", ["-y", "-loglevel", "error", "-i", aiff, "-ar", "44100", "-b:a", "128k", mp3]);
    }
    const d = parseFloat(
      execFileSync("ffprobe", ["-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp3]).toString(),
    );
    durations[line.id] = Math.round(d * 100) / 100;
    console.log(line.id.padEnd(4), durations[line.id].toFixed(2), "s");
  }
}
writeFileSync(durFile, JSON.stringify(durations, null, 2));
