import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

VOICE = "id-ID-ArdiNeural"
W, H = 1280, 720
BG = (15, 23, 42)
FG = (226, 232, 240)
MUTED = (100, 116, 139)
ACCENT = (45, 212, 191)

FONT_DIR = Path.home() / ".local" / "share" / "fonts"


def ensure_local_bin():
    lb = str(Path.home() / ".local" / "bin")
    if lb not in os.environ.get("PATH", ""):
        os.environ["PATH"] = os.environ.get("PATH", "") + os.pathsep + lb


def tool(name):
    p = shutil.which(name)
    if p:
        return p
    cand = Path.home() / ".local" / "bin" / name
    if cand.exists():
        return str(cand)
    sys.exit(f"ERROR: '{name}' tidak ditemukan")


def load_font(name, size):
    path = FONT_DIR / name
    if not path.exists():
        sys.exit(f"ERROR: font tidak ditemukan: {path}")
    return ImageFont.truetype(str(path), size)


def split_slides(deck_text):
    body = re.sub(r"^---\n.*?\n---\n", "", deck_text, count=1, flags=re.S)
    chunks = [c.strip() for c in re.split(r"\n---+\n", body) if c.strip()]
    return chunks


def narration_of(chunk):
    m = re.search(r"<!--\s*narasi:\s*(.*?)-->", chunk, flags=re.S | re.I)
    if not m:
        return None
    text = re.sub(r"\[\[([^\]|]+)(\|[^\]]*)?\]\]", r"\1", m.group(1))
    text = re.sub(r"\s+", " ", text).strip()
    return text or None


def parse_content(chunk):
    visible = re.sub(r"<!--.*?-->", "", chunk, flags=re.S)
    title, lines = None, []
    for raw in visible.splitlines():
        line = raw.strip()
        if not line:
            continue
        if line.startswith("#"):
            t = line.lstrip("#").strip()
            title = t if title is None else title
            lines.append(("body", t))
        elif re.match(r"^[-*]\s+", line):
            lines.append(("bullet", re.sub(r"^[-*]\s+", "", line)))
        elif re.match(r"^\d+[.)]\s+", line):
            lines.append(("bullet", re.sub(r"^\d+[.)]\s+", "", line)))
        else:
            lines.append(("body", line))
    return title or "(tanpa judul)", lines


def wrap(draw, text, font, max_w):
    words, out, cur = text.split(), [], ""
    for w in words:
        trial = f"{cur} {w}".strip()
        if draw.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                out.append(cur)
            cur = w
    if cur:
        out.append(cur)
    return out


def render_slide(idx, total, title, lines, tmp_png):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    f_title = load_font("DejaVuSans-Bold.ttf", 54)
    f_body = load_font("DejaVuSans.ttf", 34)
    f_small = load_font("DejaVuSans.ttf", 20)

    d.rectangle([(0, 0), (W, 8)], fill=ACCENT)
    d.text((80, 70), title, font=f_title, fill=FG)
    tw = d.textlength(title, font=f_title)
    d.rectangle([(80, 150), (80 + min(tw, 400), 156)], fill=ACCENT)

    y = 210
    max_w = W - 160
    for kind, text in lines:
        if y > H - 100:
            break
        font = f_body
        if kind == "bullet":
            d.ellipse([(88, y + 12), (100, y + 24)], fill=ACCENT)
            x = 124
        else:
            x = 92
        for seg in wrap(d, text, font, max_w - (x - 80)):
            d.text((x, y), seg, font=font, fill=FG)
            y += 48
        y += 16

    d.text((80, H - 52), "Pustaka Buku", font=f_small, fill=MUTED)
    label = f"{idx}/{total}"
    lw = d.textlength(label, font=f_small)
    d.text((W - 80 - lw, H - 52), label, font=f_small, fill=MUTED)
    img.save(tmp_png)


def main():
    if len(sys.argv) != 3:
        sys.exit(f"Pemakaian: {sys.argv[0]} <deck.md> <output.mp4>")
    deck_path, out_path = Path(sys.argv[1]), Path(sys.argv[2])
    out_path.parent.mkdir(parents=True, exist_ok=True)
    ensure_local_bin()
    ffmpeg, ffprobe = tool("ffmpeg"), tool("ffprobe")

    slides = split_slides(deck_path.read_text(encoding="utf-8"))
    if not slides:
        sys.exit("ERROR: tidak ada slide terdeteksi di deck")
    parsed = [parse_content(c) for c in slides]
    narrations = [narration_of(c) for c in slides]

    with tempfile.TemporaryDirectory() as td:
        tdp = Path(td)
        segments = []
        for i, ((title, lines), narr) in enumerate(zip(parsed, narrations), start=1):
            png = tdp / f"s{i:03d}.png"
            render_slide(i, len(slides), title, lines, png)

            seg = tdp / f"seg{i:03d}.mp4"
            if narr:
                audio = tdp / f"nar{i:03d}.mp3"
                subprocess.run(
                    [sys.executable, "-m", "edge_tts", "--voice", VOICE,
                     "--text", narr, "--write-media", str(audio)],
                    check=True, capture_output=True,
                )
                cmd = ["-loop", "1", "-i", str(png), "-i", str(audio)]
            else:
                cmd = ["-loop", "1", "-i", str(png),
                       "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono",
                       "-t", "3"]
            subprocess.run(
                [ffmpeg, "-y"] + cmd + [
                    "-c:v", "libx264", "-tune", "stillimage", "-pix_fmt", "yuv420p",
                    "-r", "10", "-c:a", "aac", "-shortest", "-movflags", "+faststart",
                    str(seg),
                ],
                check=True, capture_output=True,
            )
            segments.append(seg)

        lst = tdp / "list.txt"
        lst.write_text("".join(f"file '{s}'\n" for s in segments))
        subprocess.run(
            [ffmpeg, "-y", "-f", "concat", "-safe", "0", "-i", str(lst),
             "-c", "copy", "-movflags", "+faststart", str(out_path)],
            check=True, capture_output=True,
        )
        dur = float(subprocess.run(
            [ffprobe, "-v", "quiet", "-show_entries", "format=duration",
             "-of", "csv=p=0", str(out_path)],
            check=True, capture_output=True, text=True,
        ).stdout.strip())

    print(f"OK: {out_path} ({len(slides)} slide, {dur:.0f}s)")


if __name__ == "__main__":
    main()
