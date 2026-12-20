#!/usr/bin/env python3
"""Output the guilty-cat entry image to /output/entry.png (stdlib only)."""
import pathlib
import shutil

def main() -> None:
    src = pathlib.Path(__file__).resolve().parent / "entry.png"
    out = pathlib.Path("/output/entry.png")
    out.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, out)

if __name__ == "__main__":
    main()
