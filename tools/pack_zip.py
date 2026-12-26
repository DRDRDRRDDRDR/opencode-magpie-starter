#!/usr/bin/env python3
"""把仓库里的 Markdown 教程打成 zip，供 Release 上传。

用法：python tools/pack_zip.py
产物：dist/opencode-magpie-starter-tutorial.zip
"""
import pathlib
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "dist" / "opencode-magpie-starter-tutorial.zip"


def main() -> None:
    docs = sorted(p for p in ROOT.glob("*.md"))
    conf = sorted(p for p in (ROOT / "config").glob("*") if p.is_file())
    if not docs:
        raise SystemExit("仓库根目录没有 .md 文件，先写教程")
    OUT.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as zf:
        for p in docs:
            zf.write(p, p.relative_to(ROOT).as_posix())
        for p in conf:
            zf.write(p, p.relative_to(ROOT).as_posix())
    size = OUT.stat().st_size
    print(f"{OUT}  {size} bytes  {len(docs) + len(conf)} entries")


if __name__ == "__main__":
    main()
