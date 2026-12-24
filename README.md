# AI Glitch Check

Frame-by-frame QA for AI-generated video, before you publish it.

AI video rarely breaks in the face first. It breaks in the **shoes**
(toes through the sole, a heel growing out of the arch), the **hands**
(fused fingers), and the **contact points** (a foot floating above the
floor, a hand melting into a cup). This tool samples your clip into
frames, builds a contact sheet you can scan in seconds, and generates
a checklist so you inspect every checkpoint at every timestamp instead
of eyeballing playback and hoping.

## Install

Requires Python 3.9+ and `ffmpeg` on PATH.

```bash
pip install git+https://github.com/wangf271-cloud/aiglitch-check.git
```

Or from a clone:

```bash
git clone https://github.com/wangf271-cloud/aiglitch-check.git
cd aiglitch-check
pip install .
```

## Usage

```bash
aiglitch-check clip.mp4 --every 0.5
```

Outputs in `glitch-check-out/`:

- `frames/` — sampled frames, named by timestamp
- `contact-sheet.jpg` — all frames on one sheet for a fast visual scan
- `checklist.md` — per-checkpoint checkboxes for every sampled second

## The checkpoints

1. **Hands & fingers** — count them; look for fused digits and extra joints
2. **Feet & shoes** — toes through soles, vanishing shoes, swapped feet
3. **Contact points** — floating, sinking, or merging instead of touching
4. **Face stability** — identity drift, asymmetric eyes, teeth flicker
5. **Text & logos** — garbled lettering, morphing signs
6. **Background continuity** — furniture shifting, light sources jumping

## Why I built it

I generate AI video and kept catching glitches only after publishing —
a shoe melting in frame 12, fingers fusing for half a second. Checking
by scrubbing playback missed them; checking a contact sheet against a
fixed checklist doesn't.

## License

MIT
