---
name: explainer-video
description: >-
  Replicate the visual styles of 100+ iconic YouTube 3D & animation channels including Vox, Kurzgesagt, Fern, 3Blue1Brown, Johnny Harris, LEMMiNO, Branch Education, OverSimplified, TED-Ed, Hoog and MetaBallStudios in pure Three.js and Canvas code at $0 AI generation cost.
  Choose from 133 deterministic templates across 8 categories, including 33 developer 3D launch styles, CLI demos and Shorts.
  Use for youtube-animation, 3d-explainer videos, faceless documentaries, motion graphics, maps, SaaS product launches and open-source project reels.
  Also use for standalone thumbnails or cover images (缩略图、视频封面), editable text, hook variants, and horizontal or vertical cover art.
  Render 1080p MP4 in 16:9 or 9:16 with neural TTS, captions, Foley, -14 LUFS mastering and automated dual-aspect readcheck QA.
---

# Explainer Video Studio (`explainer-video`)

Turn any topic, article, codebase, or voiceover into a broadcast-grade **1080p H.264 MP4 explainer video** drawn 100% in deterministic code (`HTML5 + HiDPI Canvas + SVG + Three.js`) with **$0 image/video generation API cost**.

## Thumbnail requests

For a standalone thumbnail, skip the video workflow. For video plus cover, use the completed cut or confirmed script before packaging. Read [the thumbnail workflow](references/thumbnails.md) for five grounded hooks, three contrasting layouts and editable SVG/JPG exports. Run `$EXPLAINER_ROOT/skills/explainer-video/scripts/thumbnail.mjs`; the example gallery pictures are not in the light download, so use `--topic` with the user's own `--image` or `--video`. For a new topic use `--reference` with the user’s material and fresh copy. Use `--case` only for the demonstration. Use clean artwork only for editable samples. One plate supports headline tests. Never pad a set with captioned demo frames. If imagery is missing, give the user the artwork brief and five headline options. Use the thumbnail script and assets from the same full checkout. Keep the original video, publishing copy and `--poster` output intact.

## 5-Step Custom Production Workflow

### Step 1 · Resolve Engine Root, Pick Style & Aspect Ratio
1. Resolve `$EXPLAINER_ROOT`, the engine folder with `core/runtime/stage.js`, `styles/` and `node_modules/three`. The engine is not in this repository; only this guide is. Download it once per session, outside the repository, at the reviewed commit (about 25 MB instead of the full 400 MB):

```bash
export EXPLAINER_ROOT="$HOME/.cache/doorlessai/explainer-video"
if [ ! -f "$EXPLAINER_ROOT/core/runtime/stage.js" ]; then
  mkdir -p "$HOME/.cache/doorlessai"
  git clone --filter=blob:none --no-checkout https://github.com/doorlessai/explainer-video.git "$EXPLAINER_ROOT"
  git -C "$EXPLAINER_ROOT" sparse-checkout set --no-cone '/*' '!/docs/' '/docs/thumbnails/*' '!/docs/thumbnails/*/'
  git -C "$EXPLAINER_ROOT" checkout 342e7a0d4ec2924d45d6bac742a09133706b5198
fi
npm --prefix "$EXPLAINER_ROOT" ci --ignore-scripts
```

   Do not move to a newer commit without reading what changed. Rendering also needs `ffmpeg`, Python with `numpy`, `scipy`, `Pillow` and `edge-tts`, and Chrome or Chromium (`CHROME_PATH` can point to it). Check for the browser first: without one, no frame can be rendered. Say so and deliver the script, shot plan and scene HTML instead of presenting a video that does not exist.
2. Read [references/style-catalog.md](references/style-catalog.md) or `$EXPLAINER_ROOT/styles/INDEX.md`.
3. Use the requested style or match the topic to one of **133 templates across 8 categories**. Choose from **100+ YouTube 3D & animation styles** and **33 developer launch, CLI and Shorts templates**. Read `$EXPLAINER_ROOT/styles/<style-id>/STYLE.md` and inspect `$EXPLAINER_ROOT/styles/<style-id>/demo/index.html` as your visual quality bar. If a requested style is outside the pure-code catalog (e.g., realistic live-action footage or human presenters), offer the closest free pure-code template.
4. Confirm target aspect ratio:
   - **`16:9`** (`1920×1080`, default for YouTube explainers, product launches, lectures).
   - **`9:16`** (`1080×1920`, for YouTube Shorts, Reels, TikTok).
   - Author every scene using `st.isPortrait` and `st.safe` so both aspects work natively!

### Step 2 · Write Retention-First Narration & Shot Plan
Read [references/retention-hooks.md](references/retention-hooks.md) and [references/director-playbook.md](references/director-playbook.md):
- **0–3.5s Hook**: Start directly on a visual paradox, stark number, or counterintuitive contrast — never a generic "Welcome" slide.
- **Beat Pacing**: Change visual focal state or camera framing every **3.5–5.0 seconds**.
- **Voiceover Timing**:
  - **Free zero-key default**: Run `core/audio/tts_align.py` *first* (`edge-tts` + offline fallback) so exact `duration` and word-aligned `captions` cues drive your scene timestamps (`sceneWindow(t, start, end)`).
  - **Turkish narration**: the presets only cover English, Chinese and Portuguese, and `build-film.mjs` cannot be told another voice, so it would read Turkish with an English voice. For Turkish run `tts_align.py` yourself with `--voice tr-TR-AhmetNeural` or `--voice tr-TR-EmelNeural`, then `mix_master.py --voice out/voice.wav`, then `render-video.mjs --audio`. Check that `captions.json` says `"engine": "edge-tts"`; anything else means a silent or wrong track.
  - `edge-tts` sends the narration text to Microsoft's speech service. Leave client secrets out of the script.

```bash
# Default free neural TTS ($0, zero API key):
python3 "$EXPLAINER_ROOT/core/audio/tts_align.py" \
  --script-file narration.txt \
  --voice tr-TR-AhmetNeural \
  --out-wav out/voice.wav \
  --out-json out/captions.json \
  --out-srt out/captions.srt

```

### Step 3 · Author Deterministic Scene HTML
Create `<project>/index.html` importing from `/core/runtime/stage.js`, `/core/runtime/motion.js`, `/core/runtime/physical-world.js` (`createPhysicalWorld`, `PhysicalMaterials`, `drawMonumentType`, `drawPhysicalCaption`, `drawBoringCorporateSlide`, `drawPaperTearOverlay` — Three.js `ACESFilmicToneMapping` + `PCFSoftShadowMap` real cast shadows!), `/core/runtime/cinema.js`, `/core/runtime/cinema-fx.js`, `/core/runtime/primitives.js`, `/core/runtime/sketch-fx.js`, `/core/runtime/shaders.js`, and `/core/runtime/three-helpers.js`:
- **Physical World Over Dashboards**: Follow `director-playbook.md` §0 — turn abstract ideas into lit 3D/spatial physical consequences (towers piercing clouds, draining glass tanks, desert monoliths, sunlit levers) rather than dark SaaS boxes of glowing rectangles. Alternate bright daylight/gallery worlds with dramatic dark scenes, and enforce a strict Type Budget (1 monumental phrase/number per beat, zero tiny badge clutter).
- **Multi-Act Cinema Structure**: Structure every film into 4–6 distinct camera acts with `resolveScene(t, SCENES)`, bespoke medium-matched captions (`drawStyledCaptions` — never a generic template box!), and filmic cuts (`drawCutTransition`).
- **Pure Function of `t`**: Never call `Math.random()` or `Date.now()`. Use `createRng(seed)` and `noise2D(x, y, seed)` from `motion.js`.
- **Anti-Slideshow Camera**: Wrap beats in `st.useCamera({ zoom, x, y, shake, t }, () => { ... })` so the frame breathes continuously.
- **Registered Typography**: Draw all primary headlines, numbers, labels, and chips via `st.drawText(...)`, `st.drawParagraph(...)`, and `st.drawChip(...)` so they are automatically projected and checked by `readcheck`.
- **Sound Events**: Populate `events: [{ t, sfx, gain }]` using the 14 built-in procedural Foley cues (`paper_flip`, `marker`, `whoosh`, `pop`, `click`, `keystroke`, `riser`, `sub_drop`, `chime`, `radar_ping`, `data_tick`, `glitch`, `shutter`, `stamp`).

#### External 3D Assets (`.glb` Drop-In Convention)
Drop a local glTF 2.0 binary (Blender / open-source model, Draco compression supported) into your project, e.g. `./assets/model.glb`, and load it with `/core/runtime/glb-loader.js`:

```js
import { loadGLB } from "/core/runtime/glb-loader.js";

const model = await loadGLB("./assets/model.glb", {
  targetSize: 4,      // longest axis normalized to stage units
  anchor: "bottom",   // center X/Z and rest base on y = 0
  clip: 0,            // clip name, index, array, or "all"
  loop: "repeat",
});
world.scene.add(model.root);

st.start((t, stage) => {
  model.setTime(t); // absolute-time AnimationMixer scrub (deterministic on any seek)
  // ...update camera, render Three.js scene...
  model.registerBounds(stage, world.camera, { label: "model.glb", padding: 10 });
  // ...draw registered 2D text away from the projected Box3 obstacle...
});
```

- `loadGLB` wraps `GLTFLoader` + `DRACOLoader`, auto-normalizes scale/bounding box, and applies shadow/PBR defaults (`envMapIntensity`, cast/receive shadows). Your HTML needs the standard `three` import map used by the style demos. See `styles/glb-3d-showcase/` for a complete dual-aspect template and `demo/assets/orbital-relay.glb` (keyframed + skinned animation).
- `model.setTime(t)` resets active actions before `mixer.setTime(...)`, so scrubbing forward, backward, or frame-by-frame in headless capture always produces the same pose.
- `model.registerBounds(stage, camera)` projects the posed mesh `Box3` into stage pixels and records a `readcheck` obstacle. Keep primary 2D labels clear of it in both 16:9 and 9:16; readcheck fails if more than 25% of a text box overlaps a registered obstacle. Use `stage.registerObstacleRect({ x0, y0, x1, y1, label })` for custom 3D obstacles.

### Step 4 · Mandatory Dual-Aspect Readcheck QA Gate
Before rendering MP4, ALWAYS run automated visual QA (`[dual-aspect-qa.md](references/dual-aspect-qa.md)`):

```bash
node "$EXPLAINER_ROOT/core/render/readcheck.mjs" <project-html-or-style> --aspect both
```

- If `passed: false` (any text clipped near frame edges or overlapping another label >32%, or blank/frozen frames), fix layout coordinates in `index.html` and re-run until `"passed": true`! (Bound auto-repair loops to at most 3 passes.)

### Step 5 · Mix `-14 LUFS` Audio & Render Final 1080p MP4
Use the one-command film builder (or run `mix_master.py` + `render-video.mjs` directly, see [references/audio-tts-guide.md](references/audio-tts-guide.md)):

```bash
node "$EXPLAINER_ROOT/core/build-film.mjs" <project-html-or-style> \
  --aspect 16:9 \
  --fps 30 \
  --out out/explainer-16x9.mp4 \
  --poster out/poster.webp
```

Finally, extract 2–3 representative PNG frames with `ffmpeg` and inspect them visually to confirm visual polish before delivering the MP4 path to the user.

## Cost

Everything here is free and runs locally apart from the `edge-tts` call. The upstream project also advertises paid voice and AI video services and ships an adapter for one (`core/audio/openspeaker-tts.mjs`); those are not used here.
