#!/usr/bin/env python3
"""Turn a Colab bundle's raw outputs into the final vertical MP4 (stdlib + ffmpeg only).

  python finish.py <manifest.json> <outputs dir with state.json> [--out final.mp4] [--lut file.cube]

Reads the per-shot clips, voice lines and music that runner.py recorded in state.json,
cuts them together with the pack's film-assembly script (1080x1920 for 9:16), burns
captions timed from the manifest narration, then measures the result with ffprobe.
Exit codes: 0 ok, 2 missing renders, 3 the final file fails a check.
"""
import argparse, json, os, subprocess, sys, textwrap

HERE = os.path.dirname(os.path.abspath(__file__))
SKILLS = os.path.join(HERE, "..", ".claude", "skills")


def tool(name, skill):
    """A pack script: next to this file (inside a Colab bundle) or in the installed skills."""
    for p in (os.path.join(HERE, name), os.path.join(SKILLS, skill, "scripts", name)):
        if os.path.isfile(p): return p
    sys.exit(f"cannot find {name}")


def probe(path, entries, stream=None):
    cmd = ["ffprobe", "-v", "error"] + (["-select_streams", stream] if stream else []) + ["-show_entries", entries, "-of", "json", path]
    return json.loads(subprocess.run(cmd, capture_output=True, text=True).stdout or "{}")


def seconds(path):
    try: return float(probe(path, "format=duration")["format"]["duration"])
    except Exception: return None


def stamp(t):
    cs = int(round(t * 100)); h, cs = divmod(cs, 360000); m, cs = divmod(cs, 6000); s, cs = divmod(cs, 100)
    return f"{h}:{m:02}:{s:02}.{cs:02}"


def write_ass(m, path, w, h):
    """Captions sized for a phone screen: short lines, bold, outlined, above the platform UI at the bottom."""
    xf = float(m["assembly"].get("xfade") or 0); t = 0.0; ev = []
    for sh in m["shots"]:
        d = float(sh["duration_s"]); text = " ".join((sh.get("narration") or "").split())
        if text:
            lines = textwrap.wrap(text, 24); blocks = [lines[i:i + 2] for i in range(0, len(lines), 2)]
            total = sum(len(" ".join(b)) for b in blocks); a = t + 0.1
            for b in blocks:
                e = a + (d - 0.2) * len(" ".join(b)) / total
                ev.append(f"Dialogue: 0,{stamp(a)},{stamp(e)},Cap,,0,0,0,," + "\\N".join(b)); a = e
        t += d - xf
    head = (f"[Script Info]\nScriptType: v4.00+\nPlayResX: {w}\nPlayResY: {h}\nWrapStyle: 2\n\n[V4+ Styles]\n"
            "Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV\n"
            f"Style: Cap,DejaVu Sans,{round(h * 0.034)},&H00FFFFFF,&H00000000,&H80000000,-1,1,{round(h * 0.003)},1,2,60,60,{round(h * 0.2)}\n\n"
            "[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n")
    open(path, "w").write(head + "\n".join(ev) + "\n")
    return len(ev)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("manifest"); p.add_argument("outputs"); p.add_argument("--out"); p.add_argument("--lut")
    a = p.parse_args()
    m = json.load(open(a.manifest)); jobs = json.load(open(os.path.join(a.outputs, "state.json")))["jobs"]

    def done(jid):
        j = jobs.get(jid) or {}
        return os.path.join(a.outputs, j["files"][0]) if j.get("status") == "done" and j.get("files") else None

    shots = m["shots"]; clips = [done(f"{s['id']}_video") for s in shots]
    missing = [s["id"] for s, c in zip(shots, clips) if not c]
    if missing:
        print(json.dumps({"ok": False, "missing_video_for": missing, "hint": "re-run the render cell; finished jobs are skipped"})); return 2
    out = a.out or os.path.join(a.outputs, "final", f"{m['id']}_9x16.mp4")
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    fps = m["brief"].get("fps", 24); xf = float(m["assembly"].get("xfade") or 0)
    raw = out.replace(".mp4", "_nocaptions.mp4")
    cmd = [sys.executable, tool("assemble.py", "film-assembly"), "--clips", *clips, "--aspect", m["brief"]["aspect"], "--fps", str(fps),
           "--xfade", str(xf), "--durations", *[f"{s['duration_s']:.3f}" for s in shots], "--out", raw, "--run"]
    if a.lut: cmd += ["--lut", a.lut]
    notes = []; t = 0.0
    for s in shots:  # each line sits at the start of its shot; up to 15% faster if it runs long (same rule as direct.py)
        v = done(f"vo_{s['id']}")
        if s.get("narration") and not v: notes.append(f"no voice line for {s['id']}")
        if v:
            n = seconds(v); room = s["duration_s"] - 0.2; tempo = 1.0
            if n and n > room:
                tempo = min(1.15, n / room)
                if n / tempo > room + 0.3: notes.append(f"narration overrun on {s['id']}: {n:.1f}s in a {s['duration_s']}s shot; shorten the line")
            cmd += ["--voice", f"{t + 0.1:.3f}@{tempo:.3f}:{v}"]
        t += s["duration_s"] - xf
    if done("music"): cmd += ["--music", done("music")]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode or not os.path.isfile(raw):
        print(r.stderr[-1500:]); return 3
    st = probe(raw, "stream=width,height", "v:0")["streams"][0]; w, h = st["width"], st["height"]
    final = raw
    if m["assembly"].get("captions", m["brief"].get("captions")) in ("burned", "both"):
        ass = out.replace(".mp4", ".ass"); cues = write_ass(m, ass, w, h)
        subprocess.run([sys.executable, tool("make_srt.py", "subtitles-captions"), "--manifest", a.manifest, "--out", out.replace(".mp4", ".srt")], capture_output=True)
        if cues:
            esc = ass.replace("\\", "/").replace(":", r"\:").replace("'", r"\'")
            r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-vf", f"ass='{esc}'", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p",
                                "-profile:v", "high", "-movflags", "+faststart", "-c:a", "copy", out], capture_output=True, text=True)
            if r.returncode: print(r.stderr[-1500:]); return 3
            final = out
    if final == raw: os.replace(raw, out); final = out
    v = probe(final, "stream=width,height,r_frame_rate,codec_name,pix_fmt", "v:0")["streams"][0]
    au = probe(final, "stream=codec_name", "a:0").get("streams") or []
    n = seconds(final); want = t + xf  # film length: shot durations minus the crossfades
    num, den = v["r_frame_rate"].split("/")
    checks = {"1080x1920": (v["width"], v["height"]) == (1080, 1920), "fps": abs(float(num) / float(den) - fps) < 0.01,
              "duration": n is not None and abs(n - want) < 0.5, "audio": bool(au) or not any(s.get("narration") for s in shots),
              "h264_yuv420p": v["codec_name"] == "h264" and v["pix_fmt"] == "yuv420p"}
    print(json.dumps({"ok": all(checks.values()), "file": final, "width": v["width"], "height": v["height"], "fps": float(num) / float(den),
                      "seconds": n, "planned_seconds": round(want, 2), "audio": au[0]["codec_name"] if au else None, "checks": checks, "notes": notes}, indent=1))
    return 0 if all(checks.values()) else 3


if __name__ == "__main__":
    sys.exit(main())
