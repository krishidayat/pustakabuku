import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

VOICES = {"A": "id-ID-ArdiNeural", "B": "id-ID-GadisNeural"}
SILENCE_SEC = "0.45"


def find_tool(name):
    p = shutil.which(name)
    if p:
        return p
    cand = Path.home() / ".local" / "bin" / name
    if cand.exists():
        return str(cand)
    sys.exit(f"ERROR: '{name}' tidak ditemukan di PATH maupun ~/.local/bin")


def parse_dialogue(path):
    segments = []
    for raw in Path(path).read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        m = re.match(r"^([AB])[:：]\s*(.+)$", line)
        if m:
            speaker, text = m.group(1), m.group(2).strip()
        elif segments:
            speaker, text = segments[-1][0], line
        else:
            continue
        text = re.sub(r"\[\[([^\]|]+)(\|[^\]]*)?\]\]", r"\1", text)
        text = re.sub(r"\*+([^*]+)\*+", r"\1", text)
        segments.append((speaker, text))
    return segments


def main():
    if len(sys.argv) != 3:
        sys.exit(f"Pemakaian: {sys.argv[0]} <script-dialog.md> <output.mp3>")
    script_path, out_path = Path(sys.argv[1]), Path(sys.argv[2])
    out_path.parent.mkdir(parents=True, exist_ok=True)

    segments = parse_dialogue(script_path)
    if not segments:
        sys.exit("ERROR: tidak ada baris dialog valid ('A:' atau 'B:')")

    ffmpeg = find_tool("ffmpeg")
    edge = [sys.executable, "-m", "edge_tts"]

    with tempfile.TemporaryDirectory() as td:
        tdp = Path(td)
        parts = []
        for i, (speaker, text) in enumerate(segments):
            f = tdp / f"{i:04d}.mp3"
            subprocess.run(
                edge + ["--voice", VOICES[speaker], "--text", text, "--write-media", str(f)],
                check=True, capture_output=True,
            )
            parts.append(f)

        sil = tdp / "silence.mp3"
        subprocess.run(
            [ffmpeg, "-y", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono",
             "-t", SILENCE_SEC, "-c:a", "libmp3lame", "-q:a", "6", str(sil)],
            check=True, capture_output=True,
        )

        lst = tdp / "list.txt"
        with open(lst, "w") as fh:
            for i, f in enumerate(parts):
                fh.write(f"file '{f}'\n")
                if i < len(parts) - 1:
                    fh.write(f"file '{sil}'\n")

        subprocess.run(
            [ffmpeg, "-y", "-f", "concat", "-safe", "0", "-i", str(lst),
             "-c:a", "libmp3lame", "-q:a", "3", str(out_path)],
            check=True, capture_output=True,
        )

    print(f"OK: {out_path} ({len(segments)} segmen dialog)")


if __name__ == "__main__":
    main()
