# video-studio

Faceless vertical shorts (Reels, TikTok, Shorts) made with the `open-higgsfield-skills` pack in
`.claude/skills/`. Free tools only: open-weights models, rendered on a Google Colab GPU, cut with ffmpeg.

## Make a video

In a Claude Code session in this repo:

    /video-director a 45-second facts short about <topic>

The director writes `productions/<id>.manifest.json` (script, shot list, prompts, narration), shows you
the plan, then builds a Colab notebook. You run the notebook; it renders and assembles the MP4.

## Project defaults (the director reads these)

| setting | value |
|---|---|
| format | vertical 9:16, final file 1080x1920, H.264, 24 fps |
| length | 30 to 60 s, in shots of about 5 s (one narration line of at most 12 words per shot) |
| look | cinematic, no on-camera people or faces, one style string and one location descriptor reused in every prompt |
| stills / video | `still.klein` (FLUX 3 Klein) then `video.i2v` (LTX-2.5 image-to-video) |
| voice | `audio.voice` (Chatterbox Multilingual), English. It has no Tagalog voice, so Taglish lines are read with English pronunciation |
| captions | burned in, from the narration text, timed per shot |
| music | `audio.music_ace15` (ACE-Step 1.5, Apache-2.0) |
| brief | `commercial_use: true`, `territory: "PH"` |
| where it renders | Google Colab, package mode, free tier only: `target.budget.max_credits: 0`. Never a paid API or bought credits |
| manifest tier | `standard`, so the bundle carries both draft (T4) and standard (L4) graphs |

## Commands

    # check a plan without rendering
    python3 ../.claude/skills/video-director/scripts/direct.py validate productions/<id>.manifest.json
    python3 ../.claude/skills/video-director/scripts/direct.py run productions/<id>.manifest.json --dry-run
    python3 ../.claude/skills/video-director/scripts/direct.py licenses productions/<id>.manifest.json

    # build the Colab notebook; prints every model file and its size first
    python3 build_colab.py productions/<id>.manifest.json

    # only if you cut the film outside Colab: outputs zip unpacked into a folder
    python3 finish.py productions/<id>.manifest.json <outputs folder>

## Run it in Colab

1. On Hugging Face (free account): accept the licences for `black-forest-labs/flux-3-image-klein-comfy`
   and `Lightricks/LTX-2.5`, and create a read token.
2. Open `dist/<id>-google-colab/<id>.ipynb` in Colab. Runtime > Change runtime type > T4 GPU.
3. Add the token as the Colab secret `HF_TOKEN` (key icon, allow notebook access).
4. Run all cells. Cell 9 renders, cell 9b cuts the film, cell 10 saves
   `<id>-google-colab-outputs.zip` to Drive. The video is `final/<id>_9x16.mp4` inside it.
5. If the session drops, run all cells again. The models download again (free sessions keep no
   disk), but finished stills, clips and voice lines are kept in Drive under
   `<id>-google-colab-outputs/` and are skipped, so the render carries on where it stopped.

## What is ours and what is the pack's

- `.claude/skills/*`: the pack, unchanged apart from one pointer to this file in `video-director/SKILL.md`.
- `build_colab.py`: wraps the pack's packager. Adds the final-assembly cell, and on the draft tier
  swaps the 26.3 GB LTX text encoder for the 15.4 GB int8 one (untested; `--full-encoder` turns it off).
- `finish.py`: clips + voice + music to one captioned 1080x1920 MP4, then checks it with ffprobe.
- `productions/`: one editable manifest per video. Edit it and rebuild the notebook; a new Colab
  session renders the whole manifest again, because free sessions keep nothing between runs.
- `dist/`: generated notebooks. Safe to delete; rebuild with `build_colab.py`.

## Known limits

- Nothing here has rendered on a GPU yet. The pack's own authors have not run the December 2026
  graphs on one either.
- Draft tier renders 576x1024 and the cut scales it to 1080x1920. Standard tier renders 704x1280.
- No still-qa or continuity judging in package mode: that needs a vision model server. You are the judge.
