#!/usr/bin/env python3
"""Package a production manifest as a Google Colab notebook that ends in a finished MP4.

  python build_colab.py productions/<id>.manifest.json [--out dist] [--full-encoder]

Runs the pack's own packager (direct.py package --target google-colab), then makes two
project-specific changes to the bundle it wrote:
  1. adds a notebook cell that runs finish.py in Colab (ffmpeg cut, voice, captions, 1080x1920),
     so the outputs zip already holds the final video;
  2. on the draft tier (the free T4), swaps the 26.3 GB bf16 LTX text encoder for the 15.4 GB
     int8 file from the same Lightricks repo. Free Colab has about 12.7 GB of system RAM, so the
     bf16 file is unlikely to load. This swap is UNTESTED; --full-encoder keeps the pack default.
Prints the model files each tier downloads, with sizes, before anything is downloaded.
"""
import argparse, base64, io, json, os, subprocess, sys, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
SKILLS = os.path.join(HERE, "..", ".claude", "skills")
BIG, SMALL = "gemma4-12b-with-proj-ltx-2.5-bf16.safetensors", "gemma4-12b-with-proj-ltx-2.5-comfy-int8-convrot.safetensors"

CELL = '''#@title 9b. Assemble the final vertical MP4 (ffmpeg: cut, voice, captions, 1080x1920)
if MODE == "package":
    import base64, io, zipfile, subprocess
    zipfile.ZipFile(io.BytesIO(base64.b64decode("%s"))).extractall(f"{ROOT}/{BUNDLE}/finish")
    r = subprocess.run(["python", f"{ROOT}/{BUNDLE}/finish/finish.py", f"{ROOT}/{BUNDLE}/manifest.json", f"{ROOT}/{BUNDLE}/outputs"], capture_output=True, text=True)
    print(r.stdout or r.stderr[-2000:])
else:
    print("orchestrate mode: the director assembles the film")
'''

RESUME = '''#@title 8b. Keep renders on Google Drive so a new session resumes instead of starting over
_local, _drive = f"{ROOT}/{BUNDLE}/outputs", f"/content/drive/MyDrive/{BUNDLE}-outputs"
if OUTPUT == "drive" and os.path.isdir("/content/drive/MyDrive") and not os.path.exists(_local):
    os.makedirs(_drive, exist_ok=True); os.symlink(_drive, _local)
    print("renders are kept in Drive:", _drive, "- finished jobs found there are skipped")
else:
    print("renders stay on this runtime (no Drive, or outputs already exist here)")
'''


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("manifest"); p.add_argument("--out", default=os.path.join(HERE, "dist")); p.add_argument("--full-encoder", action="store_true")
    a = p.parse_args()
    m = json.load(open(a.manifest)); name = f"{m['id']}-google-colab"; b = os.path.join(a.out, name)
    r = subprocess.run([sys.executable, os.path.join(SKILLS, "video-director", "scripts", "direct.py"), "package", "--target", "google-colab",
                        a.manifest, "--out", a.out, "--no-zip"], capture_output=True, text=True)
    if r.returncode: print(r.stdout, r.stderr); return r.returncode

    jobs = json.load(open(os.path.join(b, "jobs.json"))); models = json.load(open(os.path.join(b, "models.json")))
    ref = json.load(open(os.path.join(SKILLS, "google-colab-runner", "references", "models.json")))["files"]
    if not a.full_encoder and "draft" in jobs["tiers"] and BIG in jobs["tiers"]["draft"]["models"]:
        for j in jobs["tiers"]["draft"]["jobs"]:
            f = os.path.join(b, j["workflow"]); t = open(f).read()
            if BIG in t: open(f, "w").write(t.replace(BIG, SMALL))
        jobs["tiers"]["draft"]["models"] = sorted(SMALL if x == BIG else x for x in jobs["tiers"]["draft"]["models"])
        jobs["tiers"]["draft"]["notes"].append("draft tier uses the int8 LTX text encoder (project change, untested) to fit free-Colab RAM")
        models["files"][SMALL] = ref[SMALL]
        json.dump(jobs, open(os.path.join(b, "jobs.json"), "w"), indent=1); json.dump(models, open(os.path.join(b, "models.json"), "w"), indent=1)

    def pack(files):
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
            for arc, src in files: z.write(src, arc)
        return base64.b64encode(buf.getvalue()).decode()

    payload = [(os.path.relpath(os.path.join(root, f), b), os.path.join(root, f)) for root, _, fs in os.walk(b) for f in fs
               if not f.endswith(".ipynb") and not os.path.relpath(root, b).startswith("assets")]
    fin = [("finish.py", os.path.join(HERE, "finish.py")), ("assemble.py", os.path.join(SKILLS, "film-assembly", "scripts", "assemble.py")),
           ("make_srt.py", os.path.join(SKILLS, "subtitles-captions", "scripts", "make_srt.py"))]
    nbp = os.path.join(b, f"{m['id']}.ipynb"); nb = json.load(open(nbp))
    for c in nb["cells"]:
        src = "".join(c["source"])
        if src.startswith("#@title 2."):  # re-embed the bundle so the notebook carries the edited jobs and workflows
            head, rest = src.split('PAYLOAD = "', 1)
            c["source"] = (head + 'PAYLOAD = "' + pack(payload) + '"' + rest.split('"', 1)[1]).splitlines(True)
    at = next(i for i, c in enumerate(nb["cells"]) if "".join(c["source"]).startswith("#@title 10."))
    nb["cells"].insert(at, {"cell_type": "code", "metadata": {"cellView": "form"}, "execution_count": None, "outputs": [],
                            "source": (CELL % pack(fin)).splitlines(True)})
    at = next(i for i, c in enumerate(nb["cells"]) if "".join(c["source"]).startswith("#@title 9."))
    nb["cells"].insert(at, {"cell_type": "code", "metadata": {"cellView": "form"}, "execution_count": None, "outputs": [], "source": RESUME.splitlines(True)})
    for i, c in enumerate(nb["cells"]): c["id"] = f"gcr-{i:02d}"
    json.dump(nb, open(nbp, "w"), indent=1)

    print(f"notebook: {os.path.relpath(nbp)}")
    for t, pl in jobs["tiers"].items():
        files = pl["models"]; gb = sum((models["files"].get(f, {}).get("bytes") or 0) for f in files) / 1e9
        print(f"\n{t} tier ({pl['min_vram_gb']} GB VRAM, {len(pl['jobs'])} jobs): {gb:.1f} GB of model downloads")
        for f in files:
            e = models["files"].get(f, {})
            print(f"  {(e.get('bytes') or 0) / 1e9:5.1f} GB  {f}{'  [gated: accept the licence on Hugging Face]' if e.get('gated') else ''}")
        for n in pl["notes"]: print("  note:", n)
    print("\nNot in these totals: the Chatterbox voice weights, which its node pack downloads on first use (a few GB).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
