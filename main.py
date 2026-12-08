import os
from pathlib import Path

ENTRY = 'Recalculating. I have confidently guided us somewhere neither of us can pronounce; in 400 metres, turn around and call it the scenic route.'

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
