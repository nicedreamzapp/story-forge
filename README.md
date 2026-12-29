<div align="center">

# 🎬 Story Forge

### A whole film studio on one laptop. No cloud. No bill. No limits.

![100% local](https://img.shields.io/badge/cloud_calls-0-brightgreen?style=for-the-badge)
![Apple Silicon](https://img.shields.io/badge/runs_on-Apple_Silicon-black?style=for-the-badge&logo=apple)
![Self-reviewing](https://img.shields.io/badge/reviews_its_own_work-yes-blueviolet?style=for-the-badge)
![MIT](https://img.shields.io/badge/code-MIT-orange?style=for-the-badge)

**Pictures ✦ motion ✦ voices ✦ original music ✦ titles ✦ a finished cut**<br>
Any kind of video, any style: explainers, documentaries, promos, music shorts, and fully animated films.

</div>

<a id="what"></a>
<picture><source media="(max-width: 610px), (min-width: 768px) and (max-width: 895px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/story-forge/4448170212ea4d89854a3f5c59f04bb3dd4cd44b/assets/readme/s01-banner-m.svg"><source media="(max-width: 1149px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/story-forge/4448170212ea4d89854a3f5c59f04bb3dd4cd44b/assets/readme/s01-banner-mid.svg"><img src="https://raw.githubusercontent.com/nicedreamzapp/story-forge/4448170212ea4d89854a3f5c59f04bb3dd4cd44b/assets/readme/s01-banner.svg" width="100%" alt="01. What this is. A written story becomes a finished video on my own Mac"></picture>

**0 cloud calls**

💻 **Apple Silicon** · Built on an M5 Max with 128GB of memory.

🎬 **Any kind of video** · Explainers, documentaries, promos, music shorts and animated films.


I made Story Forge to turn a written story into a finished video on my own Mac, with no cloud service. You write a script (or let the director break a story into beats), and it makes the pictures, the motion, the voices and the music, then cuts them together. It is for people who want to make short films, explainers or music pieces locally and are comfortable with a terminal.

Requirements: a Mac with Apple Silicon (I build on an M5 Max with 128GB of memory), ffmpeg, and Python 3 (I ran the parser and its tests on 3.11). The quick start further down also needs a running ComfyUI with the Flux and Wan or LTX models loaded. `./bin/sf doctor` lists what is missing on your machine.

<img src="https://raw.githubusercontent.com/nicedreamzapp/story-forge/4448170212ea4d89854a3f5c59f04bb3dd4cd44b/assets/readme/s01-rule.svg" width="100%" alt="">


<a id="films"></a>
<picture><source media="(max-width: 610px), (min-width: 768px) and (max-width: 895px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/story-forge/4448170212ea4d89854a3f5c59f04bb3dd4cd44b/assets/readme/s02-banner-m.svg"><source media="(max-width: 1149px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/story-forge/4448170212ea4d89854a3f5c59f04bb3dd4cd44b/assets/readme/s02-banner-mid.svg"><img src="https://raw.githubusercontent.com/nicedreamzapp/story-forge/4448170212ea4d89854a3f5c59f04bb3dd4cd44b/assets/readme/s02-banner.svg" width="100%" alt="02. Watch the films. The Oldest Tree, The Bear Sister and The Lucid Engine"></picture>
<picture><source media="(max-width: 610px), (min-width: 768px) and (max-width: 895px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/story-forge/4448170212ea4d89854a3f5c59f04bb3dd4cd44b/assets/readme/s02-r1-m.svg"><source media="(max-width: 1149px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/story-forge/4448170212ea4d89854a3f5c59f04bb3dd4cd44b/assets/readme/s02-r1-mid.svg"><img src="https://raw.githubusercontent.com/nicedreamzapp/story-forge/4448170212ea4d89854a3f5c59f04bb3dd4cd44b/assets/readme/s02-r1.svg" width="100%" alt="The Oldest Tree. October 2026 progress film, 2:53, 49 shots. The Bear Sister. Made on the first pipeline, May and June 2026. The Lucid Engine. Made on the first pipeline, May and June 2026."></picture>

<a id="all-films"></a>
### 🍿 Every video, one page

Click any thumbnail to watch it, or [**▶ open the films page**](https://nicedreamzapp.github.io/story-forge/films.html). It is laid out like YouTube: shelves by kind of film, a preview when you hover, full screen in one tap. Only the newest cut of each film is kept.

<table>
<tr><td align="center" width="25%"><a href="https://nicedreamzapp.github.io/story-forge/films.html#0"><img src="docs/assets/films/sf-hyperion-film-web-18188660.jpg" width="100%" alt="Hyperion lidar film"></a><br><sub><b>Hyperion lidar film</b> · 2:23</sub></td><td align="center" width="25%"><a href="https://nicedreamzapp.github.io/story-forge/films.html#1"><img src="docs/assets/films/sf-cemani-18188660.jpg" width="100%" alt="Cemani village"></a><br><sub><b>Cemani village</b> · 2:09</sub></td><td align="center" width="25%"><a href="https://nicedreamzapp.github.io/story-forge/films.html#2"><img src="docs/assets/films/cemani-v10-7a2fb5ec863a_cemani-v10-thumb.jpg" width="100%" alt="Four wheel steering, two arms"></a><br><sub><b>Four wheel steering, two arms</b> · 1:08</sub></td><td align="center" width="25%"><a href="https://nicedreamzapp.github.io/story-forge/films.html#3"><img src="docs/assets/films/sf-cemani-redo-9x16-18188660.jpg" width="100%" alt="Cemani redo (vertical)"></a><br><sub><b>Cemani redo (vertical)</b> · 1:39</sub></td></tr>
<tr><td align="center" width="25%"><a href="https://nicedreamzapp.github.io/story-forge/films.html#4"><img src="docs/assets/films/sf-cemani-tnkr-promo-9x16-18188660.jpg" width="100%" alt="Cemani TNKR promo (vertical)"></a><br><sub><b>Cemani TNKR promo (vertical)</b> · 1:39</sub></td><td align="center" width="25%"><a href="https://nicedreamzapp.github.io/story-forge/films.html#5"><img src="docs/assets/films/sf-cemani-fill-18188660.jpg" width="100%" alt="Cemani order fill"></a><br><sub><b>Cemani order fill</b> · 1:08</sub></td><td align="center" width="25%"><a href="https://nicedreamzapp.github.io/story-forge/films.html#6"><img src="docs/assets/films/sf-cemani-jobs-18188660.jpg" width="100%" alt="Cemani jobs"></a><br><sub><b>Cemani jobs</b> · 0:27</sub></td><td align="center" width="25%"><a href="https://nicedreamzapp.github.io/story-forge/films.html#7"><img src="docs/assets/films/sf-cemani-stock-v2-18188660.jpg" width="100%" alt="Cemani stock v2"></a><br><sub><b>Cemani stock v2</b> · 0:28</sub></td></tr>
<tr><td align="center" width="25%"><a href="https://nicedreamzapp.github.io/story-forge/films.html#8"><img src="docs/assets/films/sf-cemani-montage-final-18188660.jpg" width="100%" alt="Cemani montage"></a><br><sub><b>Cemani montage</b> · 1:30</sub></td><td align="center" width="25%"><a href="https://nicedreamzapp.github.io/story-forge/films.html#9"><img src="docs/assets/films/sf-which-human-18188660.jpg" width="100%" alt="Which Human"></a><br><sub><b>Which Human</b> · 0:47</sub></td><td align="center" width="25%"><a href="https://nicedreamzapp.github.io/story-forge/films.html#10"><img src="docs/assets/films/sf-hank-doug-wild-rescue-trailer-v53-18188660.jpg" width="100%" alt="Hank & Doug Wild Rescue trailer"></a><br><sub><b>Hank & Doug Wild Rescue trailer</b> · 1:04</sub></td><td align="center" width="25%"><a href="https://nicedreamzapp.github.io/story-forge/films.html#11"><img src="docs/assets/films/things-we-remember-short-3min-fast-93893bed7703-thumb.jpg" width="100%" alt="Things We Remember"></a><br><sub><b>Things We Remember</b> · 3:00</sub></td></tr>
<tr><td align="center" width="25%"><a href="https://nicedreamzapp.github.io/story-forge/films.html#12"><img src="docs/assets/films/sf-last-signal-v2c-1080p-18188660.jpg" width="100%" alt="Last Signal"></a><br><sub><b>Last Signal</b> · 0:46</sub></td><td align="center" width="25%"><a href="https://nicedreamzapp.github.io/story-forge/films.html#13"><img src="docs/assets/films/sf-episode-v1-18188660.jpg" width="100%" alt="Circus Train episode 1"></a><br><sub><b>Circus Train episode 1</b> · 1:47</sub></td><td align="center" width="25%"><a href="https://nicedreamzapp.github.io/story-forge/films.html#14"><img src="docs/assets/films/sf-the-little-robot-who-built-himself-18188660.jpg" width="100%" alt="The Little Robot Who Built Himself"></a><br><sub><b>The Little Robot Who Built Himself</b> · 3:56</sub></td><td align="center" width="25%"><a href="https://nicedreamzapp.github.io/story-forge/films.html#15"><img src="docs/assets/films/sf-lachish-full-credits-8mbps-18188660.jpg" width="100%" alt="Lachish siege"></a><br><sub><b>Lachish siege</b> · 3:19</sub></td></tr>
<tr><td align="center" width="25%"><a href="https://nicedreamzapp.github.io/story-forge/films.html#16"><img src="docs/assets/films/sf-joshua-gibeon-part1-18188660.jpg" width="100%" alt="Joshua at Gibeon part 1"></a><br><sub><b>Joshua at Gibeon part 1</b> · 1:48</sub></td><td align="center" width="25%"><a href="https://nicedreamzapp.github.io/story-forge/films.html#17"><img src="docs/assets/films/sfx-herculaneum-recap-18188660-thumb.jpg" width="100%" alt="Herculaneum scrolls"></a><br><sub><b>Herculaneum scrolls</b> · 2:13</sub></td><td align="center" width="25%"><a href="https://nicedreamzapp.github.io/story-forge/films.html#18"><img src="docs/assets/films/sf-the-oldest-tree-youtube-18188660.jpg" width="100%" alt="The Oldest Tree"></a><br><sub><b>The Oldest Tree</b> · 2:53</sub></td><td align="center" width="25%"><a href="https://nicedreamzapp.github.io/story-forge/films.html#19"><img src="docs/assets/films/sf-antarctica-the-continent-we-just-met-18188660.jpg" width="100%" alt="Antarctica"></a><br><sub><b>Antarctica</b> · 4:01</sub></td></tr>
<tr><td align="center" width="25%"><a href="https://nicedreamzapp.github.io/story-forge/films.html#20"><img src="docs/assets/films/sf-flowers-montage-fast-scored-18188660.jpg" width="100%" alt="Flowers montage"></a><br><sub><b>Flowers montage</b> · 0:21</sub></td><td align="center" width="25%"><a href="https://nicedreamzapp.github.io/story-forge/films.html#21"><img src="docs/assets/films/sf-model-race-qwen4-web-18188660.jpg" width="100%" alt="Model race (Qwen4)"></a><br><sub><b>Model race (Qwen4)</b> · 1:14</sub></td><td align="center" width="25%"><a href="https://nicedreamzapp.github.io/story-forge/films.html#22"><img src="docs/assets/films/vault-job-v5-elYKOjON63j9-thumb.jpg" width="100%" alt="The Vault Job"></a><br><sub><b>The Vault Job</b> · 1:38</sub></td><td align="center" width="25%"><a href="https://nicedreamzapp.github.io/story-forge/films.html#23"><img src="docs/assets/films/model-picker-dmv-LZqh3eg3COeV-thumb.jpg" width="100%" alt="Galactic DMV: picking a model"></a><br><sub><b>Galactic DMV: picking a model</b> · 1:08</sub></td></tr>
<tr><td align="center" width="25%"><a href="https://nicedreamzapp.github.io/story-forge/films.html#24"><img src="docs/assets/films/sf-model-review-h3-18188660.jpg" width="100%" alt="Model review H3"></a><br><sub><b>Model review H3</b> · 1:45</sub></td><td align="center" width="25%"><a href="https://nicedreamzapp.github.io/story-forge/films.html#25"><img src="docs/assets/films/sf-moonstone-v2-opus-18188660.jpg" width="100%" alt="Moonstone v2"></a><br><sub><b>Moonstone v2</b> · 0:29</sub></td><td align="center" width="25%"><a href="https://nicedreamzapp.github.io/story-forge/films.html#26"><img src="docs/assets/films/job-cleanup-derelict-clean-newopen-C7y0QlEZYGTl-thumb.jpg" width="100%" alt="Four decks, one ship"></a><br><sub><b>Four decks, one ship</b> · 0:35</sub></td><td align="center" width="25%"><a href="https://nicedreamzapp.github.io/story-forge/films.html#27"><img src="docs/assets/films/trust-pH1vpiyaQNyP-thumb.jpg" width="100%" alt="Local agent demo"></a><br><sub><b>Local agent demo</b> · 6:22</sub></td></tr>
<tr><td align="center" width="25%"><a href="https://nicedreamzapp.github.io/story-forge/films.html#28"><img src="docs/assets/films/lost-letters-take3-Ed5fxNTqHpo8-thumb.jpg" width="100%" alt="Lost Letters"></a><br><sub><b>Lost Letters</b> · 1:17</sub></td><td align="center" width="25%"><a href="https://nicedreamzapp.github.io/story-forge/films.html#29"><img src="docs/assets/films/nomad-commercial-v7-r9vp4f79sj_nomad-commercial-v7-thumb.jpg" width="100%" alt="Nomad micro RV commercial"></a><br><sub><b>Nomad micro RV commercial</b> · 0:47</sub></td><td align="center" width="25%"><a href="https://nicedreamzapp.github.io/story-forge/films.html#30"><img src="docs/assets/films/hemp-hoodie-v3-5e3wpp86w0yz-thumb.jpg" width="100%" alt="Hemp Hoodie v3"></a><br><sub><b>Hemp Hoodie v3</b> · 0:30</sub></td><td align="center" width="25%"><a href="https://nicedreamzapp.github.io/story-forge/films.html#31"><img src="docs/assets/films/v5-dive-v3-7314314107cd-thumb.jpg" width="100%" alt="Product dive test"></a><br><sub><b>Product dive test</b> · 0:16</sub></td></tr>
<tr><td align="center" width="25%"><a href="https://nicedreamzapp.github.io/story-forge/films.html#32"><img src="docs/assets/films/creatures-slow1-ddc603011b-thumb.jpg" width="100%" alt="Sacred geometry creatures"></a><br><sub><b>Sacred geometry creatures</b> · 1:40</sub></td><td align="center" width="25%"><a href="https://nicedreamzapp.github.io/story-forge/films.html#33"><img src="docs/assets/films/crystal-walker-10af689a09-thumb.jpg" width="100%" alt="Crystal walker"></a><br><sub><b>Crystal walker</b> · 1:00</sub></td><td align="center" width="25%"><a href="https://nicedreamzapp.github.io/story-forge/films.html#34"><img src="docs/assets/films/gears-5d-thumb.jpg" width="100%" alt="5D Cube in 3,962 Gears"></a><br><sub><b>5D Cube in 3,962 Gears</b> · 1:28</sub></td></tr>
</table>

### 🐻 Newest: Hank & Doug's Wild Rescue (November 2026 progress film)

<a href="https://youtu.be/8_0J0OSYS_k"><img src="./hank-doug-hero.jpg" width="480" alt="Hank and Doug's Wild Rescue: the animal rescue wagon crossing a hill at sunset under the painted title. Click to watch on YouTube"></a>

A bloodhound who used to hunt bears, the bear who changed his mind, and the all-animal rescue wagon they run now. Painted storybook look, **64 s**, 16 shots, narrated, one original song all the way through. Every still, every animated shot, every voice and the mix ran on one **M5 Max with 128GB**; the song came from Song Forge on our Mac mini.

**New this month.** One anthem through the whole film: Song Forge (ACE-Step) wrote twelve takes and take 9 was the only one where Whisper could hear the chorus, so its instrumental runs under the story, three sung "Hank and Doug" hooks sit in the narration gaps, and the full chorus carries the rescues and the title. Sound effects are 17 real CC0 recordings from Freesound ([licences](projects/hank_doug_trailer/sfx/library/LICENSES.md)), each filtered and placed on its action frame, with a click and hiss audit on the delivered mix and every stem (0 hiss windows, 0 clipping).

**Doug keeps his colour.** Krea painted Doug caramel with a black saddle on every seed, and recolouring after animation went olive in motion. Now the coat is fixed on the still (FLUX.2 klein reference edits against his master portrait, plus a coat recolour inside his box) and only then does LTX-2.5 animate it; the continuity judge's Doug colour check passed 9 of 9 on the final cut. The matte painting look comes from one style prefix on every Krea 2 still: gouache and oil brush strokes, sage, slate, ochre and rust, no glossy CG.

Stack: Krea 2 Turbo stills · FLUX.2 klein 9B reference edits · LTX-2.5 image-to-video and audio-to-video · Chatterbox and Kokoro voices · Song Forge (ACE-Step) anthem · Demucs · 17 CC0 Freesound effects · Qwen3-VL-32B + Whisper QC · FFmpeg.

[▶ Watch](https://youtu.be/8_0J0OSYS_k) · [📁 Project folder](./projects/hank_doug_trailer/) · [🔍 Known defects](projects/hank_doug_trailer/stages/07_gates/known_defects.md)

### 🤖 I Painted a Movie in MS Paint (November 2, 2026)

<a href="https://youtu.be/xV0TARs8QnQ"><img src="./robot-explainer-thumb.jpg" width="100%" alt="I Painted a Movie in MS Paint: a mossy robot in a sunlit forest. Click to watch on YouTube"></a>

A giant robot has knelt in a forest so long that moss grows over it, then it wakes up and launches into the sky. **Every frame was painted into [MattPaint](https://github.com/nicedreamzapp/MattPaint)**, my Paint app, about 90 million strokes per 10 second shot. No image or video model, no stock assets: the whole world was written as Blender Python from one sentence, Blender 5.1.1 Cycles on Metal worked out the light, and MattPaint painted every frame on screen. Song Forge scored it, the narration is my cloned voice (ChatterBox), and Story Forge cut it. The scene writing is the one cloud step; everything else ran on the M5.

[▶ **Watch the explainer**](https://youtu.be/xV0TARs8QnQ) · [🎨 MattPaint, the sister project](https://github.com/nicedreamzapp/MattPaint) · [📜 The scene code](https://github.com/nicedreamzapp/MattPaint/tree/gen6-scene-engine/fast/blender)

### 🛸 THE LAST SIGNAL v2 (November 2 2026)

[▶ **Watch v2**](https://youtu.be/hbihC91Bgkc) · [v1 for comparison](https://youtu.be/HSgm6hOsLTs)

The same trailer rebuilt after v1 went up on Reddit. Same story, same cut and same mix (**46.6 s**, 50 cuts, 4K, 5.1 plus stereo), but every picture and every second of motion is new.

**What the feedback taught us, and what changed:**
- 🖼️ **Stills: Krea 2 replaced Z-Image.** "Krea 2 is a better model than ZIT" came up on my thread. Krea 2 Turbo (bf16) now makes every text to image still; Z-Image Turbo stays only for image to image work (ship polish, the creature guide).
- 🎞️ **Motion: Kandinsky 6 Pro replaced LTX 2.5.** "LTX just hallucinates too much and it isn't very prompt accurate." Kandinsky 6 Pro (29B, bf16, MIT) is now the default motion engine ([`bin/make-k6`](bin/make-k6)), about 12 minutes for a 3 s clip at a 68.7 GB peak on the M5. LTX 2.5 stays as the fast previs drafter. The research and the bake off: [`MODEL-CONSENSUS-2026-11.md`](MODEL-CONSENSUS-2026-11.md), [`VIDEO-MODEL-2026-11-01.md`](VIDEO-MODEL-2026-11-01.md).
- 🙂 **Faces: LTX 2.5 IC LoRA Refine instead of SeedVR2.** In our side by side on the captain close-up, SeedVR2 drew fake looking wrinkles; Refine kept the skin natural. Face cuts now upscale with Refine, tiled ([`UPSCALE-TEST-2026-11-02.md`](UPSCALE-TEST-2026-11-02.md)).
- 🚀 **Scenes: SeedVR2 3B kept.** It is still crisper on ships, sets and hard surfaces. Its batches are capped at 37 frames after a memory crash. [`bin/upscale-route`](bin/upscale-route) picks the upscaler per cut: SeedVR2 by default, Refine when an on device face probe finds a face, plain resize for cuts under 0.9 s.
- 🎬 **Shot fixes:** the cockpit uses a compact side stick instead of a tall floor lever, the running shot and the crew walk were re-rendered with a locked off camera so the actors close on the lens instead of running in place, and the yank cuts are face locked to the crewmate.

**New: frame by frame QC.** The v1 review looked at one frame every 1.5 s and missed a sub-second sprint cut where the captain's face changed from frame to frame while she ran in place. [`tools/qc_cuts.py`](tools/qc_cuts.py) now walks every cut in the edit at 12 fps (every frame when a cut is shorter than that), writes a strip of consecutive frames per cut, scores each face against the cut and the cast reference (InsightFace ArcFace), and checks that running and walking cuts actually move forward. The final v2 pass: 50 cuts checked, 0 flagged, and every strip read by eye before calling it done.

<img src="https://raw.githubusercontent.com/nicedreamzapp/story-forge/07120e9950a8f31489af730ebf01be7b6dba8990/assets/readme/last-signal-v2-qc-sprint.jpg" width="640" alt="qc_cuts strip of the v2 sprint cut: eight consecutive frames of the captain running toward the camera, each with its face identity score between 0.97 and 0.99">

*The fixed sprint cut in v2, every frame with its identity score.*

Tools: Krea 2 Turbo · Z-Image Turbo i2i · Blender (opening) · Kandinsky 6 Pro · SeedVR2 3B · LTX 2.5 Refine · inswapper 128 + InsightFace face lock · ChatterBox · ACE Step 1.5 · MMAudio · ffmpeg.

[▶ Watch v2](https://youtu.be/hbihC91Bgkc) · [📁 Project folder](./projects/last_signal/) · [🔍 qc_cuts.py](tools/qc_cuts.py)

### 🛸 THE LAST SIGNAL v1 (sci-fi teaser, October 31 2026)

<a href="https://youtu.be/HSgm6hOsLTs"><img src="./last-signal-hero.jpg" width="480" alt="THE LAST SIGNAL"></a>

A cargo ship follows a signal nobody has charted, and the planet at the end of it already knows the captain's name. **46.6 s**, 50 cuts, 4K deliverable, 5.1 surround plus stereo.

Made in one day on one **MacBook Pro M5 Max with 128GB**, one model in memory at a time: story locked around 2 AM, finished trailer at **5:38 PM**. About 5 h of that was LTX-2.5 motion, about 3.4 h the SeedVR2 upscale, and about 2 h were stalls (the full ledger is in the plan).

**New this film: previs first.** Every shot gets a fast LTX-2.5 distilled draft, a rough cut decides which seconds actually make the trailer, and only those get the slow hq pass. Also new: [`bin/make-sfx`](bin/make-sfx) (MMAudio, picture-synced), [`bin/grade`](bin/grade) with our own [LUTs](luts/), and [`bin/surround-mix`](bin/surround-mix), our 5.1 panner.

Stack: Blender 5.1.1 Cycles (Metal) ship · Z-Image-Turbo bf16 stills (creature from a MattPaint layout via img2img) · LTX-2.5 MLX bf16 previs + hq · SeedVR2-3B upscale (held shots at 720p, then resized to 4K, so not native 4K detail) · MMAudio SFX + numpy sub-bass · ChatterBox voices · ACE-Step score · Qwen3-VL-32B + Whisper QC (film_qc 51/53) · ArcFace face check + inswapper face lock · FFmpeg.

Honest about the rough spots: [known defects](projects/last_signal/stages/07_gates/known_defects.md).

[▶ Watch](https://youtu.be/HSgm6hOsLTs) · [📁 Project folder](./projects/last_signal/) · [⏱ Plan and time ledger](./projects/last_signal/PRODUCTION-PLAN.md)

### 🌲 The Oldest Tree (October 2026 progress film)

<a href="https://youtu.be/OaGwc2lGpCo"><img src="./oldest-tree-hero.jpg" width="480" alt="The Oldest Tree"></a>

A girl, her grandfather, and the oldest redwood in the forest. He's starting to forget things; the tree remembers for him. Photoreal, **2:53**, 49 shots, narrated, original score.

Every month I make a new film to show how far local video has come. This one is about the limit of what one **M5 Max with 128GB** can do today: **2,130** stills generated and judged by a local vision model (28% passed), **270** LTX-2.5 animation renders, about **105 hours** of measured compute.

**New this month: face check + face lock.** The first cut let a different, younger girl into one shot and every gate passed her. [`face_check.py`](pipeline-tools/face_check.py) now compares every face with the cast portraits (ArcFace) on each still before lock and each clip before keep. And because LTX-2.5 redraws a small child's face the moment she moves (six seeds never converged), [`face_lock.py`](pipeline-tools/face_lock.py) re-renders every face in every animated clip with its canon identity (inswapper), keeping the motion. `forge-shot` runs both automatically; talk shots are skipped to protect lip sync. That let us film the two scenes that never held before and recast the grown-up granddaughter at a believable 40.

Stack: Qwen-Image stills · LTX-2.5 image-to-video · LTX-2 distilled audio-to-video for lip sync · Chatterbox and Kokoro voices · Song Forge (ACE-Step) score · Qwen3-VL judge · insightface ArcFace + inswapper face lock · Whisper · FFmpeg.

[▶ Watch](https://youtu.be/OaGwc2lGpCo) · [📁 Project folder](./projects/oldest_tree/)

<table>
<tr>
<td width="50%" valign="top">

<a href="https://youtu.be/_bFQTl7_vF4"><img src="./hero-screenshot.jpg" width="480" alt="The Bear Sister"></a>

### 🐻 The Bear Sister
A lost child, a mother bear, and a homecoming twenty winters later. Two acts, two art styles, **4:08**, 43 scenes.

[▶ Watch](https://youtu.be/_bFQTl7_vF4) · [📥 Download](./saga.mp4) · [📖 Read the story](./STORYBOOK.md)

</td>
<td width="50%" valign="top">

<a href="https://www.youtube.com/watch?v=31ZeFu-ePcc"><img src="./lucid-hero.jpg" width="480" alt="The Lucid Engine"></a>

### 🌀 The Lucid Engine
An uploaded mind pieces together how the world ended. Psychedelic sci-fi, five acts, **~4:30**, original score.

[▶ Watch](https://www.youtube.com/watch?v=31ZeFu-ePcc) · [📥 Download](https://github.com/nicedreamzapp/story-forge/releases/tag/lucid-engine)

</td>
</tr>
</table>

> 🕰️ The Bear Sister and The Lucid Engine were made on the **first** pipeline (May and June 2026). Nearly every stage has been upgraded since. Here's what runs today 👇

### 🎨 Related: MattPaint

[MattPaint](https://github.com/nicedreamzapp/MattPaint) is my Paint app for the web, and it now makes films where every frame is painted on screen. A frame is rendered, painted into the MattPaint canvas while you watch, saved from that canvas, and the frames are joined into a video. Robot in the Forest (above) is the first: Blender Cycles light, about 590k strokes a frame, 120 frames in 7 minutes. In the photoreal path the strokes are one color horizontal lines painted top to bottom, like a printer; the older gen 6 engine is the one with brush style strokes. The film code is on MattPaint's [`gen6-scene-engine`](https://github.com/nicedreamzapp/MattPaint/tree/gen6-scene-engine/fast) branch (`pt_film.py`, `paint_frames.py`, `slow_paint.py`, `blender/`).

### 🧪 Next: new ways of blending video

These are plans, not results. Nothing below has been rendered yet. Every experiment goes through the same [`qc_cuts.py`](tools/qc_cuts.py) frame by frame check (face identity, forward motion, a strip per cut) before it counts.

- 🖌️ **The MattPaint method as its own shot type.** How MattPaint makes a film today: the scene is written as Blender Python, Blender Cycles on Metal renders each frame (about 3.6 s a frame), [`paint_frames.py`](https://github.com/nicedreamzapp/MattPaint/blob/gen6-scene-engine/fast/paint_frames.py) watches the render folder and paints each frame into MattPaint on screen as it lands, keeps the canvas it painted, and joins the frames into an mp4. Its path traced sibling, `pt_film.py`, animates on twos (12 drawings a second, each held two frames) with a fixed noise seed so the grain does not crawl. The plan is to make that a shot type inside Story Forge, so one film can cut between painted shots and generated ones, with Story Forge adding the sound, score and finished cut.
- 🔑 **Painted keyframes driving image to video.** Use a MattPaint painted frame as the start still for Kandinsky 6 Pro or LTX 2.5 image to video, so the motion model animates a painting instead of a generated picture, then compare it with the same shot from a Krea 2 still.
- 🎨 **MattPaint passes over generated footage.** Feed Kandinsky 6 or LTX clips, frame by frame, through the same painting step, to see whether one painted look can pull shots from different models into a single style.
- 🧱 **Blender as structure, generated texture on top.** Precise motion (ships, vehicles, camera moves) is already blocked in Blender and used as the start frame. The next step is to keep the Blender render as the structure for the whole shot and let the video model paint the surface on top.
- 🔀 **Mixing models per shot on purpose.** `upscale-route` already picks an upscaler per cut. The same idea for motion: Kandinsky 6 Pro for scenes, LTX 2.5 audio to video for lip sync close-ups, Wan Animate 2 for acting once it renders a clean clip, and Blender plus MattPaint for painted shots.

<img src="https://raw.githubusercontent.com/nicedreamzapp/story-forge/4448170212ea4d89854a3f5c59f04bb3dd4cd44b/assets/readme/s02-rule.svg" width="100%" alt="">


<a id="built"></a>
<picture><source media="(max-width: 610px), (min-width: 768px) and (max-width: 895px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/story-forge/4448170212ea4d89854a3f5c59f04bb3dd4cd44b/assets/readme/s03-banner-m.svg"><source media="(max-width: 1149px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/story-forge/4448170212ea4d89854a3f5c59f04bb3dd4cd44b/assets/readme/s03-banner-mid.svg"><img src="https://raw.githubusercontent.com/nicedreamzapp/story-forge/4448170212ea4d89854a3f5c59f04bb3dd4cd44b/assets/readme/s03-banner.svg" width="100%" alt="03. What I built. The pipeline, the judges and the director"></picture>
<picture><source media="(max-width: 610px), (min-width: 768px) and (max-width: 895px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/story-forge/4448170212ea4d89854a3f5c59f04bb3dd4cd44b/assets/readme/s03-r1-m.svg"><source media="(max-width: 1149px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/story-forge/4448170212ea4d89854a3f5c59f04bb3dd4cd44b/assets/readme/s03-r1-mid.svg"><img src="https://raw.githubusercontent.com/nicedreamzapp/story-forge/4448170212ea4d89854a3f5c59f04bb3dd4cd44b/assets/readme/s03-r1.svg" width="100%" alt="A script language. The.sf language with its own parser, resolver and emitter. A director. Runs until every beat has footage that passed. Judges. Vision and audio judges check each shot."></picture>

**Matt Macosko** designed and built the pipeline. The models (Qwen-Image, LTX, Wan, Flux, Kokoro, ChatterBox, ACE-Step, Qwen3-VL, Whisper) are upstream open models; the code here is what turns them into a film.

- 📜 **A script language, `.sf`**, with its own parser, resolver and emitter ([`story_forge/`](story_forge/)), a CLI ([`bin/sf`](bin/sf)), style/format packs and tests
- 🎬 **A director that runs until the film is done** ([`bin/forge-director`](bin/forge-director)): finds beats with no passing footage, drives each one, escalates instead of repeating, and marks a shot BLOCKED with its reason
- 🎯 **A shot builder that proves each shot** ([`bin/forge-shot`](bin/forge-shot)): still → judge → identity check → lock → animate → judge the clip → trim to the part that holds
- 👁️ **Vision and audio judges** ([`beat_gate.py`](pipeline-tools/beat_gate.py), [`film_qc.py`](pipeline-tools/film_qc.py)): blind description then verdict, majority vote across frames, set continuity, mouths, identity, every line heard
- 🧱 **A spec linter** ([`spec_lint.py`](pipeline-tools/spec_lint.py)) that blocks a shot spec repeating a known mistake before any GPU time is spent
- 💾 **Memory scheduling** ([`core.py`](core.py), [`bin/mem-gate`](bin/mem-gate)) so heavy local models take turns instead of crashing the machine
- ✂️ **Assembly** ([`bin/build-episode`](bin/build-episode), [`bin/forge-finish`](bin/forge-finish)): preflight checks, score, title cards, ducked mix, finishing grade, final QC
- 🖥️ **A local web UI** ([`server.py`](server.py), [`ui/`](ui/)) for rendering, live status and reviewing clips

<img src="https://raw.githubusercontent.com/nicedreamzapp/story-forge/4448170212ea4d89854a3f5c59f04bb3dd4cd44b/assets/readme/s03-rule.svg" width="100%" alt="">


<a id="pipeline"></a>
<picture><source media="(max-width: 610px), (min-width: 768px) and (max-width: 895px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/story-forge/4448170212ea4d89854a3f5c59f04bb3dd4cd44b/assets/readme/s04-banner-m.svg"><source media="(max-width: 1149px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/story-forge/4448170212ea4d89854a3f5c59f04bb3dd4cd44b/assets/readme/s04-banner-mid.svg"><img src="https://raw.githubusercontent.com/nicedreamzapp/story-forge/4448170212ea4d89854a3f5c59f04bb3dd4cd44b/assets/readme/s04-banner.svg" width="100%" alt="04. The pipeline today. Make, sound, check"></picture>
<picture><source media="(max-width: 610px), (min-width: 768px) and (max-width: 895px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/story-forge/4448170212ea4d89854a3f5c59f04bb3dd4cd44b/assets/readme/s04-r1-m.svg"><source media="(max-width: 1149px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/story-forge/4448170212ea4d89854a3f5c59f04bb3dd4cd44b/assets/readme/s04-r1-mid.svg"><img src="https://raw.githubusercontent.com/nicedreamzapp/story-forge/4448170212ea4d89854a3f5c59f04bb3dd4cd44b/assets/readme/s04-r1.svg" width="100%" alt="Make. Pictures and motion. Sound. Voices and original music. Check. A local vision judge reviews each shot."></picture>

<div align="center">

### 📝 ➜ 🎨 ➜ 👁️ ➜ 🎞️ ➜ 👁️ ➜ 🎙️ ➜ ✂️ ➜ 🔍 ➜ 🍿

</div>

| Step | | What happens |
|:---:|:---:|---|
| **1** | 📝 | **Write it.** The story is broken into beats, the moments the film can't skip |
| **2** | 🎨 | **Draw it.** Qwen-Image 2.1 paints each shot, using the locked character designs as reference |
| **3** | 👁️ | **Judge it.** An AI looks at the picture: right moment? right character? If not, it says *why*, and that goes into the next try 🔁 |
| **4** | 🎞️ | **Move it.** LTX-2.5 brings the approved picture to life in about a minute |
| **5** | 👁️ | **Judge it again.** Is the clip still showing the right thing? Only the part that works is kept ✂️ |
| **6** | 🎙️ | **Voice it.** Narrator, character voices, and an original music score |
| **7** | ✂️ | **Cut it.** Every shot goes together in story order, with the music dipping under dialogue |
| **8** | 🔍 | **Final check.** AI eyes and ears watch the whole film: right mouths, clean faces, every line heard |
| **9** | 🍿 | **Film!** |

**How it fits together.** `forge` points the director at a project folder, where the film's state lives: `beats.json` (the story spine), `shots.json` (shot specs), `director_state.json` (attempts and blocks) and `shot_lessons.json`. Each cycle the director re-reads the specs, lints them, picks the next beat with no passing footage and hands it to `forge-shot`. That rolls seeds for a still until the vision judge passes it and the identity check matches the character's master, locks it, animates it, then judges the clip and keeps only the stretch that holds the beat. A failed still or clip comes back with a concrete correction from the judge, and that goes into the next prompt, and after repeated failures the director tightens the attempt (shorter clip, locked camera, new seeds) before marking it BLOCKED. The models never share the machine at once: the in-process judge is unloaded before animation, ComfyUI is restarted clean before each render, a memory gate runs before every heavy step, the still and animate phases hold their memory one at a time, and renders wait for Song Forge's customer jobs. When every spine beat has footage, `build-episode` checks the edit list against the beats, runs the story gate, lays in the score and title cards, assembles the cut and runs `film_qc` over the result.

**Folders are the orchestration.** The film pipeline is also written down as eight numbered stage folders under [`pipeline/`](pipeline/CONTEXT.md), following [ICM](https://github.com/RinDig/Interpretable-Context-Methodology). Each stage's `CONTEXT.md` says what it reads, what it writes, and the one thing a human checks before the next stage starts, and each approval is a file on disk. [`bin/film-status`](bin/film-status) reads a project folder and says which stage the film is in and what it still needs, so any agent with no memory of the film can pick it up.

<table>
<tr>
<td width="33%" valign="top">

### 🎨 Make
- **Stills:** Qwen-Image 2.1, with each character's locked master as a reference picture
- **Motion:** LTX-2.5, about **69 seconds** per shot (it used to take 13–16 min on Wan)
- **Stunts:** real footage drives the character (Wan 2.2 Animate)

</td>
<td width="33%" valign="top">

### 🎙️ Sound
- **Narrator:** Kokoro "Heart"
- **Characters:** ChatterBox, one voice each
- **Talking close-ups:** the video is generated *from* the voice recording
- **Music:** original score from Song Forge / ACE-Step

</td>
<td width="33%" valign="top">

### 👁️ Check
- **Eyes:** Qwen3-VL-32B looks at every shot
- **Ears:** Whisper checks every line lands on time
- **Memory guard:** refuses a render the machine can't afford
- **Never:** fake a pass

</td>
</tr>
</table>

<img src="https://raw.githubusercontent.com/nicedreamzapp/story-forge/4448170212ea4d89854a3f5c59f04bb3dd4cd44b/assets/readme/s04-rule.svg" width="100%" alt="">


<a id="reviews"></a>
<picture><source media="(max-width: 610px), (min-width: 768px) and (max-width: 895px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/story-forge/4448170212ea4d89854a3f5c59f04bb3dd4cd44b/assets/readme/s05-banner-m.svg"><source media="(max-width: 1149px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/story-forge/4448170212ea4d89854a3f5c59f04bb3dd4cd44b/assets/readme/s05-banner-mid.svg"><img src="https://raw.githubusercontent.com/nicedreamzapp/story-forge/4448170212ea4d89854a3f5c59f04bb3dd4cd44b/assets/readme/s05-banner.svg" width="100%" alt="05. It reviews its own work. Gates and four rules that keep it honest"></picture>

**86 of 91 checks passed on an episode that made no sense**

🙈 **Judge blind first** · Describe the frame, then hear the beat.

🚦 **Seven gates** · Beat, forbidden, identity, set, spine, technical, memory.


> **The story that started it:** one episode passed **86 of 91** automated checks and still made no sense. The bear was supposed to shoulder a jammed door open. Instead he poked the wall with a stick. Every check passed anyway, because none of them asked what the picture actually *showed*.

So now a local vision model judges every shot against its story beat before it's kept.

| 🚦 Gate | ❓ The question it asks |
|---|---|
| 🎯 **Beat** | Does this picture actually show what the script says happens here? |
| 🚫 **Forbidden** | Is anything in frame that rules the shot out? |
| 🐻 **Identity** | Is this still the same character as the locked master? |
| 🚂 **Set** | Is this the same train as last scene, or did it invent a new one? |
| 🦴 **Spine** | Is every beat the film can't live without actually on screen? |
| 🎤 **Technical** | Right mouth on the right line, no melting faces, every word heard on time? |
| 💾 **Memory** | Can the laptop afford this render without crashing? |

<table>
<tr>
<td width="50%" valign="top">

### ✨ Four rules that keep it honest
1. 🙈 **Judge blind first.** Describe the frame, *then* hear the beat. Tell a model the answer first and it just agrees.
2. 🗳️ **One frame isn't a verdict.** It votes across several frames and prints every ballot.
3. 📚 **Failures teach.** The reason a shot failed goes into the next attempt, and into memory for every future film.
4. 🙅 **No quiet shortcuts.** Can't pass? It's reported **UNBUILT**. Can't judge? It says **UNCHECKED**.

</td>
<td width="50%" valign="top">

### 📈 The receipts
- First run on a "finished" episode: **2 of 11 shots passed.** It spotted the stick in the door without being told.
- Rebuilding that scene: 3 of 4 tries showed the right action, **2 of those 3 drifted off-model**, and the one that passed both got locked.
- The human verdict: *"looks like he's leaning in and trying to push a door open."* ✅

</td>
</tr>
</table>

<img src="https://raw.githubusercontent.com/nicedreamzapp/story-forge/4448170212ea4d89854a3f5c59f04bb3dd4cd44b/assets/readme/s05-rule.svg" width="100%" alt="">


<a id="try"></a>
<picture><source media="(max-width: 610px), (min-width: 768px) and (max-width: 895px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/story-forge/4448170212ea4d89854a3f5c59f04bb3dd4cd44b/assets/readme/s06-banner-m.svg"><source media="(max-width: 1149px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/story-forge/4448170212ea4d89854a3f5c59f04bb3dd4cd44b/assets/readme/s06-banner-mid.svg"><img src="https://raw.githubusercontent.com/nicedreamzapp/story-forge/4448170212ea4d89854a3f5c59f04bb3dd4cd44b/assets/readme/s06-banner.svg" width="100%" alt="06. Where it stands and how to try it. Oct 3, 2026"></picture>
<picture><source media="(max-width: 610px), (min-width: 768px) and (max-width: 895px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/story-forge/4448170212ea4d89854a3f5c59f04bb3dd4cd44b/assets/readme/s06-r1-m.svg"><source media="(max-width: 1149px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/story-forge/4448170212ea4d89854a3f5c59f04bb3dd4cd44b/assets/readme/s06-r1-mid.svg"><img src="https://raw.githubusercontent.com/nicedreamzapp/story-forge/4448170212ea4d89854a3f5c59f04bb3dd4cd44b/assets/readme/s06-r1.svg" width="100%" alt="~69 s a shot with LTX-2.5. 13-16 min a shot on Wan. 2:53 The Oldest Tree, 49 shots."></picture>

| | |
|---|---|
| ✅ **Full films, hands-off** | The director keeps working until every beat has footage that passed. Latest film: **The Oldest Tree**, 2:53, 49 shots, every face checked and locked to the cast |
| ✅ **~10× faster animation** | LTX-2.5: **~69 s** a shot vs **13–16 min** on Wan |
| ✅ **Voice-driven close-ups** | The video is made from the voice recording, so the mouth follows real speech |
| ✅ **Firsts on a Mac** | LTX 13B running on Apple Silicon · 1-step Wan distillation · a speed harness gated on image quality |
| 🧪 **Tried, measured, dropped** | A hand-written Metal kernel (no real gain) · Bernini-R (25× slower for the same result) · Wav2Lip (paints human lips on cartoons 😬) |
| ⏳ **Next up** | The Mac mini as a second render node · finishing pass built into assembly · new engines in the chat UI |


### 🏁 Try it

```bash
git clone https://github.com/nicedreamzapp/story-forge && cd story-forge
./bin/sf doctor                                     # 🩺 what's missing
./bin/sf render story_forge/examples/test_tiny.sf   # 🎬 ~2 min on an M5 Max
./bin/sf render story_forge/examples/test_tiny.sf --dry   # parse only, no ComfyUI needed
```

These commands run the **original `.sf` path**: parse a script, then Flux still → Wan/LTX motion → narration → ffmpeg stitch. It has no judges and no director. Need: **ComfyUI** running · **Flux** + **Wan 2.2** / **LTX** loaded in it · **ffmpeg** · optional **piper**-compatible voice. `sf doctor` tells you what's missing.

The **gated director pipeline** (everything in "The pipeline today") needs the extra requirements below.

**🛞 Product promos (new, Oct 22 2026).** A narrated product film from the real CAD, in one command:
Blender Cycles renders of the GLBs, the narrator's voice heard back by whisper, cuts and titles on the
words, a ducked music bed, an end card that lands after the last word, then gates (whisper the final mix
against the script, loudness, design check of every shot, frame strips) and a thumbnail + `youtube.json`.
It is how the [SITKA promo](https://youtu.be/XvE-1hMoaXw) was made by hand, encoded. Contract:
`pipeline/formats/promo/CONTEXT.md`; example project: `projects/sitka_demo/`.

```bash
./bin/film-status projects/my_promo --init --format promo   # stamp script.md, promo.json, coverage.json, design.json
./bin/make-promo projects/my_promo                            # every stage; stops at the first failing gate
```

<details>
<summary>🎛️ <b>The full gated pipeline</b> (forge / director / forge-shot)</summary>

<br>

```bash
./bin/forge new "a documentary about the harbour" --kind doc   # start a film
./bin/forge "hank and doug"                                    # pick up exactly where it stopped
./bin/forge status                                             # built · blocked · next
```

Extra requirements: mflux + Qwen-Image 2.1, [ltx-2-mlx](https://github.com/dgrauet/ltx-2-mlx), a Qwen3-VL-32B judge on MLX, and mlx-whisper. It still has some paths hard-coded to the machine it was built on. It's published so you can read the method and borrow from it.

| Tool | Job |
|---|---|
| [`forge-animatic`](bin/forge-animatic) | 🎞️ Story reel on the locked stills before anything gets animated |
| [`forge-director`](bin/forge-director) | 🎬 Keeps going until the film is done; escalates instead of repeating the same failure |
| [`forge-shot`](bin/forge-shot) | 🎯 Still → judge → lock → animate → judge the clip → trim to the part that works |
| [`build-episode`](bin/build-episode) | ✂️ Score, title cards, assembly, QC |
| [`forge-finish`](bin/forge-finish) | 🌅 Glow, color grade, contrast |
| [`film_qc.py`](pipeline-tools/film_qc.py) | 🔍 The final verdict |

Rules the code enforces: [`RULES.md`](RULES.md) · lessons from past films: [`LESSONS.json`](LESSONS.json) · speed experiments: [`RENDER_SPEED_RESEARCH.md`](RENDER_SPEED_RESEARCH.md)

</details>

<details>
<summary>📜 <b>The <code>.sf</code> script language</b></summary>

<br>

```
$style = "Studio Ghibli watercolor, soft snowfall, golden hour"
film "Cabin Open" slug=cabin_open scene_dur=8.5

voice warm:  piper/en_US-libritts_r-medium speaker=0 length=1.18
music wintry: ace/wintry-soft-piano vol=0.35
@mix duck voice -> music threshold=-22 ratio=4

scene snow_walk:
    still flux:
        prompt: "{$style}, a child in a red cloak crossing a snowfield"
    motion wan:                     # or  motion ltx:  for B-roll
        prompt: "gentle push-in, soft falling snow"
        duration: 5.0
    narrate warm:
        line: "The snow came down like a hush."
    music wintry vol=0.30
```

Parser, resolver and emitter live in [`story_forge/`](story_forge/). Full example: [`cabin_open.sf`](story_forge/examples/cabin_open.sf). `with lipsync` exists for real human faces only. It never goes on cartoon characters.

</details>

<details>
<summary>🥪 <b>Keyframe sandwich</b>: pinning the last frame too (it made things worse here)</summary>

<br>

The idea: pin the *last* frame as well as the first, so a character can't drift. On LTX 13B distilled, a walking shot came out **worse** with the anchor. At strength 1.0 the figure smeared, at 0.7 it blurred, and with no anchor it stayed clean. So it's **off by default**. If you want it: `still.end_prompt` / `still.end_path`, LTX only. Example: [`keyframe_sandwich.sf`](story_forge/examples/keyframe_sandwich.sf).

</details>

<details>
<summary>🪄 <b>Clever bits</b></summary>

<br>

- 🗣️ **Narration lines up with each scene.** Every line is placed at its scene's start time, so the audio never drifts ahead of the picture.
- 🔥 **Warm storyteller EQ.** Highpass, low-shelf warmth, softened sibilance, gentle compression, a small room echo, −16 LUFS.
- 🎚️ **Auto-ducking.** The music dips about 10 dB whenever someone speaks.
- 🏃 **Wan plays at real speed.** Nothing gets stretched into dreamy slow-mo.
- 🔀 **Engine picked per shot.** Wan for the hero shots, LTX for the atmosphere.
- 🚫 **No fake motion.** Never shakes a still, never paints mouths.

</details>

<img src="https://raw.githubusercontent.com/nicedreamzapp/story-forge/4448170212ea4d89854a3f5c59f04bb3dd4cd44b/assets/readme/s06-rule.svg" width="100%" alt="">


<a id="why"></a>
<picture><source media="(max-width: 610px), (min-width: 768px) and (max-width: 895px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/story-forge/4448170212ea4d89854a3f5c59f04bb3dd4cd44b/assets/readme/s07-banner-m.svg"><source media="(max-width: 1149px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/story-forge/4448170212ea4d89854a3f5c59f04bb3dd4cd44b/assets/readme/s07-banner-mid.svg"><img src="https://raw.githubusercontent.com/nicedreamzapp/story-forge/4448170212ea4d89854a3f5c59f04bb3dd4cd44b/assets/readme/s07-banner.svg" width="100%" alt="07. Why local and credits. Zero dollars, just electricity"></picture>
<picture><source media="(max-width: 610px), (min-width: 768px) and (max-width: 895px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/story-forge/4448170212ea4d89854a3f5c59f04bb3dd4cd44b/assets/readme/s07-r1-m.svg"><source media="(max-width: 1149px)" srcset="https://raw.githubusercontent.com/nicedreamzapp/story-forge/4448170212ea4d89854a3f5c59f04bb3dd4cd44b/assets/readme/s07-r1-mid.svg"><img src="https://raw.githubusercontent.com/nicedreamzapp/story-forge/4448170212ea4d89854a3f5c59f04bb3dd4cd44b/assets/readme/s07-r1.svg" width="100%" alt="$0 for a 4-min film, just electricity. ~$204 Runway Gen-3 for the same film."></picture>

| Service | Cost for a 4-min film (~51 clips) |
|---|---|
| 🟥 Runway Gen-3 | ~$204 |
| 🟧 Pika 2.0 | ~$102–153 |
| 🟨 Sora / Luma | ~$128 |
| 🟦 Kling | ~$89 |
| 🟩 **Story Forge** | **$0**, just electricity ⚡ |

No upload. No queue. No subscription. No telemetry. **Your laptop, your film.** 💚

I took the same no-cloud idea to coding with [claude-code-local](https://github.com/nicedreamzapp/claude-code-local), which runs Claude Code on a Mac with local MLX models and no API key.


<div align="center">

### 🙌 Built on the shoulders of

Qwen-Image · LTX · Wan · Flux · Kokoro · ChatterBox · ACE-Step · Qwen3-VL · Whisper · ffmpeg<br>
Full credits and licenses → [CREDITS.md](CREDITS.md)

**Code:** [MIT](LICENSE) · **Films:** [see LICENSE-ASSETS](LICENSE-ASSETS.md) (*The Bear Sister* is CC BY-NC-SA 4.0)

🐛 Something broken? [Open an issue](https://github.com/nicedreamzapp/story-forge/issues/new) with your Mac chip, RAM, and the stage that failed.

*Story by Matt Macosko · made on one MacBook Pro · zero cloud* ✨

</div>

<img src="https://raw.githubusercontent.com/nicedreamzapp/story-forge/4448170212ea4d89854a3f5c59f04bb3dd4cd44b/assets/readme/s07-rule.svg" width="100%" alt="">

---

**More from me:** [Claude Code Local](https://github.com/nicedreamzapp/claude-code-local), Claude Code on your own computer when your usage runs out · [MLX models on Hugging Face](https://huggingface.co/divinetribe) · [all my projects](https://github.com/nicedreamzapp)

<!-- ND-MORE:START -->

---

### More from Nice Dreamz LLC

This project is one of many open source tools, apps and hardware builds from Nice Dreamz LLC.

**[See every project and app →](https://nicedreamzwholesale.com/software/)** · [This project's page](https://nicedreamzwholesale.com/software/story-forge/) · [Local AI models](https://nicedreamzwholesale.com/software/local-ai-models/) · [Work with me](https://nicedreamzwholesale.com/software/work-with-me/) · [claude-code-local](https://github.com/nicedreamzapp/claude-code-local)

<!-- ND-MORE:END -->
