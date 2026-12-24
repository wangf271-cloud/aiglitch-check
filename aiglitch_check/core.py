import math, os, subprocess

# The three places AI video breaks first, from real repair work:
CHECKPOINTS = [
    ("hands", "Hands & fingers", "Count fingers; look for fused digits, extra joints, hands melting into objects."),
    ("feet", "Feet & shoes", "Toes through soles, heels growing from arches, shoes vanishing or swapping feet."),
    ("contact", "Contact points", "Where body meets object/floor: floating, sinking, or merging instead of touching."),
    ("face", "Face stability", "Identity drift, asymmetric eyes, teeth flicker between frames."),
    ("text", "Text & logos", "Garbled lettering, morphing signs, unstable UI elements."),
    ("background", "Background continuity", "Doors/windows appearing, furniture shifting, light source jumping."),
]

def probe_duration(path):
    out = subprocess.run(["ffprobe","-v","error","-show_entries","format=duration",
                          "-of","csv=p=0",path], capture_output=True, text=True)
    return float(out.stdout.strip())

def frame_timestamps(duration, every=0.5):
    n = max(1, int(math.ceil(duration / every)))
    return [round(i * every, 2) for i in range(n)]

def extract_frames(video, out_dir, every=0.5):
    os.makedirs(out_dir, exist_ok=True)
    dur = probe_duration(video)
    stamps = frame_timestamps(dur, every)
    paths = []
    for i, t in enumerate(stamps):
        p = os.path.join(out_dir, f"frame_{i:03d}_{t:.1f}s.jpg")
        subprocess.run(["ffmpeg","-y","-v","error","-ss",str(t),"-i",video,
                        "-frames:v","1","-q:v","3",p], check=True)
        paths.append(p)
    return stamps, paths

def contact_sheet(frame_paths, out_path, cols=4, thumb_w=320):
    from PIL import Image, ImageDraw
    thumbs = []
    for p in frame_paths:
        im = Image.open(p); r = thumb_w / im.width
        thumbs.append(im.resize((thumb_w, int(im.height * r))))
    rows = math.ceil(len(thumbs) / cols)
    cell_h = max(t.height for t in thumbs) + 22
    sheet = Image.new("RGB", (cols * thumb_w, rows * cell_h), (18, 18, 18))
    d = ImageDraw.Draw(sheet)
    for i, t in enumerate(thumbs):
        x, y = (i % cols) * thumb_w, (i // cols) * cell_h
        sheet.paste(t, (x, y + 22))
        d.text((x + 6, y + 5), os.path.basename(frame_paths[i]), fill=(255, 220, 160))
    sheet.save(out_path, quality=90)
    return out_path

def checklist_markdown(video, stamps):
    lines = [f"# AI Glitch Check: {os.path.basename(video)}", "",
             f"Frames sampled: {len(stamps)} (every frame below, check each checkpoint)", ""]
    for key, title, desc in CHECKPOINTS:
        lines += [f"## {title}", desc, ""]
        lines += [f"- [ ] {t:.1f}s" for t in stamps]
        lines.append("")
    return "\n".join(lines)
