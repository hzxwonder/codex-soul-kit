#!/usr/bin/env python3
"""
Build a dual-weight macOS/desktop reading font family ("LXGW WenKai Reading")
by pairing:
  - Regular (400): LXGW WenKai GB Screen (thickened screen-reading Kai font)
  - Bold    (700): LXGW ZhenKai GB       (same author's bold-optimized Kai font)

Why?
  LXGW WenKai GB Screen is a single-weight font (Regular only), so Electron /
  Codex Desktop renders headings and **bold** text with almost no visible weight
  increase on macOS. Pairing it with LXGW ZhenKai GB under one RIBBI font family
  gives cozy WenKai body text AND unmistakably bold headings/**bold** highlights.

License note:
  Both LXGW WenKai and LXGW ZhenKai are open-source fonts by @lxgw under
  SIL Open Font License 1.1. This script downloads them directly from official
  GitHub Releases for personal/local use and does NOT bundle font binaries.

Requirements:
  pip install fonttools
"""

from __future__ import annotations

import argparse
import urllib.request
from pathlib import Path
from fontTools.ttLib import TTFont

WENKAI_SCREEN_URL = (
    "https://github.com/lxgw/LxgwWenKai-Screen/releases/download/"
    "v1.530/LXGWWenKaiGBScreen.ttf"
)
ZHENKAI_GB_URL = (
    "https://github.com/lxgw/LxgwZhenKai/releases/download/"
    "v0.825/LXGWZhenKaiGB-Regular.ttf"
)

FAMILY_EN = "LXGW WenKai Reading"
FAMILY_ZH = "霞鹜文楷阅读版"


def download_if_missing(url: str, dst: Path) -> Path:
    if dst.exists() and dst.stat().st_size > 1_000_000:
        print(f"[skip] already exists: {dst}")
        return dst
    dst.parent.mkdir(parents=True, exist_ok=True)
    print(f"[download] {url} -> {dst}")
    urllib.request.urlretrieve(url, dst)
    return dst


def rebrand(src_path: Path, dst_path: Path, is_bold: bool, ver_tag: str) -> None:
    font = TTFont(src_path)
    sub_en = "Bold" if is_bold else "Regular"
    ps_name = f"LXGWWenKaiReading-{sub_en}"
    full_en = f"{FAMILY_EN} Bold" if is_bold else FAMILY_EN
    full_zh = f"{FAMILY_ZH} Bold" if is_bold else FAMILY_ZH
    unique_id = f"{ps_name}-{ver_tag}"

    # 1. OS/2 weight and selection flags
    os2 = font["OS/2"]
    os2.usWeightClass = 700 if is_bold else 400
    if is_bold:
        os2.fsSelection = (os2.fsSelection | 0x0020) & ~0x0040  # BOLD on, REGULAR off
    else:
        os2.fsSelection = (os2.fsSelection & ~0x0020) | 0x0040  # BOLD off, REGULAR on

    # 2. head.macStyle bold bit
    head = font["head"]
    if is_bold:
        head.macStyle |= 0x0001
    else:
        head.macStyle &= ~0x0001

    # 3. Clean RIBBI name table (drop 16/17/21/22 so macOS/Chromium resolve Regular+Bold cleanly)
    name_table = font["name"]
    name_table.names = [
        rec
        for rec in name_table.names
        if rec.nameID not in (1, 2, 3, 4, 6, 16, 17, 21, 22)
    ]

    def set_names(name_id: int, en_val: str, zh_val: str | None = None) -> None:
        name_table.setName(en_val, name_id, 3, 1, 0x0409)  # Windows English US
        name_table.setName(en_val, name_id, 1, 0, 0)       # Mac Roman English
        if zh_val is not None:
            name_table.setName(zh_val, name_id, 3, 1, 0x0804)  # Windows Simplified Chinese

    set_names(1, FAMILY_EN, FAMILY_ZH)
    set_names(2, sub_en, sub_en)
    set_names(3, unique_id)
    set_names(4, full_en, full_zh)
    set_names(6, ps_name)

    dst_path.parent.mkdir(parents=True, exist_ok=True)
    font.save(dst_path)
    print(
        f"[built] {dst_path} "
        f"(weight={os2.usWeightClass}, upm={head.unitsPerEm}, "
        f"asc={font['hhea'].ascent}, desc={font['hhea'].descent})"
    )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Pair LXGW WenKai GB Screen (Regular) + LXGW ZhenKai GB (Bold) into one font family."
    )
    parser.add_argument(
        "--cache-dir",
        type=Path,
        default=Path("/tmp/lxgw_font_cache"),
        help="Directory to cache downloaded source TTF files.",
    )
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=Path.home() / "Library" / "Fonts",
        help="Output directory for generated TTFs (default: ~/Library/Fonts on macOS).",
    )
    parser.add_argument("--regular-src", type=Path, default=None, help="Optional local LXGWWenKaiGBScreen.ttf")
    parser.add_argument("--bold-src", type=Path, default=None, help="Optional local LXGWZhenKaiGB-Regular.ttf")
    args = parser.parse_args()

    regular_src = args.regular_src or download_if_missing(
        WENKAI_SCREEN_URL, args.cache_dir / "LXGWWenKaiGBScreen.ttf"
    )
    bold_src = args.bold_src or download_if_missing(
        ZHENKAI_GB_URL, args.cache_dir / "LXGWZhenKaiGB-Regular.ttf"
    )

    rebrand(regular_src, args.out_dir / "LXGWWenKaiReading-Regular.ttf", is_bold=False, ver_tag="1.530")
    rebrand(bold_src, args.out_dir / "LXGWWenKaiReading-Bold.ttf", is_bold=True, ver_tag="0.825")
    print("\nDone! Quit (Cmd+Q) and reopen Codex Desktop to use 'LXGW WenKai Reading'.")


if __name__ == "__main__":
    main()
