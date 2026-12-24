import argparse, os, sys
from .core import extract_frames, contact_sheet, checklist_markdown

def main(argv=None):
    p = argparse.ArgumentParser(prog="aiglitch-check",
        description="Frame-by-frame QA for AI-generated video: extract frames, build a contact sheet, and generate a glitch checklist (hands, feet/shoes, contact points, face, text, background).")
    p.add_argument("video")
    p.add_argument("--every", type=float, default=0.5, help="seconds between sampled frames")
    p.add_argument("--out", default="glitch-check-out")
    args = p.parse_args(argv)
    stamps, frames = extract_frames(args.video, os.path.join(args.out, "frames"), args.every)
    sheet = contact_sheet(frames, os.path.join(args.out, "contact-sheet.jpg"))
    report = os.path.join(args.out, "checklist.md")
    with open(report, "w", encoding="utf-8") as f: f.write(checklist_markdown(args.video, stamps))
    print(f"{len(frames)} frames -> {sheet}")
    print(f"Checklist -> {report}")
    return 0

if __name__ == "__main__": sys.exit(main())
