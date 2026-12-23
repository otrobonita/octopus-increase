"""Turn the raw images into the finished set.

For every raw image in images/raw/, this script:
  1. crops away a cream paper margin if the image model drew one
  2. centre-crops to square and scales to 1080 x 1080 (Lanczos)
  3. snaps the levels so the ground is exactly #15110d and the paper exactly #fff4df
     (a per-channel linear map from the measured dark and light to the palette;
     anti-aliasing and the accent come along with it)
  4. applies the shot's "repair" from shots.json, if it has one:
     crop [left, top, right, bottom] as shares of the image, or flatten_dark
  5. reports how much of the image is still off-palette (acceptance check 3)
  6. saves images/<slug>.png and builds images/contact-sheet.png in date order

Shots with "source": "blender" already have exact colours and size, so steps 1-4 are skipped.

    python finish.py
"""
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
RAW = HERE / "images" / "raw"
OUT = HERE / "images"
DATA = json.loads((HERE / "shots.json").read_text(encoding="utf-8"))
SIZE = tuple(DATA["size"])


def hex_rgb(h: str) -> tuple[int, int, int]:
    h = h.lstrip("#")
    return tuple(int(h[i : i + 2], 16) for i in (0, 2, 4))


GROUND = np.array(hex_rgb(DATA["palette"]["ground"]), float)
PAPER = np.array(hex_rgb(DATA["palette"]["paper"]), float)
PALETTE = np.array([hex_rgb(v) for v in DATA["palette"].values()], float)


def strip_paper_border(img: Image.Image) -> tuple[Image.Image, bool]:
    """Some outputs come back as 'a print on a sheet' with a cream margin on all four sides.
    If every edge is light, crop to the dark ground inside, plus a small inset to clear
    any thin frame line drawn around it."""
    g = np.asarray(img.convert("L"), float)
    k = 6
    edges = [g[:k].mean(), g[-k:].mean(), g[:, :k].mean(), g[:, -k:].mean()]
    if min(edges) < 180:
        return img, False
    dark = g < 80
    rows = np.nonzero(dark.mean(axis=1) > 0.5)[0]
    cols = np.nonzero(dark.mean(axis=0) > 0.5)[0]
    if len(rows) == 0 or len(cols) == 0:
        return img, False
    inset = round(0.015 * min(g.shape))
    box = (cols[0] + inset, rows[0] + inset, cols[-1] - inset, rows[-1] - inset)
    return img.crop(tuple(int(v) for v in box)), True


def square(img: Image.Image) -> Image.Image:
    w, h = img.size
    side = min(w, h)
    left, top = (w - side) // 2, (h - side) // 2
    return img.crop((left, top, left + side, top + side)).resize(SIZE, Image.LANCZOS)


def snap_levels(img: Image.Image) -> Image.Image:
    a = np.asarray(img, float)
    flat = a.reshape(-1, 3)
    lum = flat.sum(axis=1)
    dark, light = flat[lum < 150], flat[lum > 650]
    if len(dark) < 100 or len(light) < 100:
        return img
    d, l = dark.mean(axis=0), light.mean(axis=0)
    scale = (PAPER - GROUND) / np.maximum(l - d, 1)
    out = (a - d) * scale + GROUND
    return Image.fromarray(np.clip(out, 0, 255).round().astype(np.uint8))


def off_palette(img: Image.Image, limit: float = 70) -> float:
    """Share of pixels further than `limit` (RGB distance) from every palette colour.
    Anti-aliased edges alone give 1-4 %; much more means a stray colour or a gradient."""
    a = np.asarray(img, float).reshape(-1, 3)
    d = np.sqrt(((a[:, None, :] - PALETTE[None]) ** 2).sum(-1)).min(axis=1)
    return float((d > limit).mean())


def repair(img: Image.Image, how: dict) -> Image.Image:
    if "crop" in how:
        w, h = img.size
        l, t, r, b = how["crop"]
        img = img.crop((round(l * w), round(t * h), round(r * w), round(b * h))).resize(SIZE, Image.LANCZOS)
    if how.get("flatten_dark"):
        a = np.asarray(img).copy()
        a[a.max(axis=2) < 75] = GROUND
        img = Image.fromarray(a)
    return img


def stray_colour(img: Image.Image, limit: float = 20) -> float:
    """Share of the image that is a flat area in a colour outside the palette. off_palette
    misses a dark fourth colour because it sits close to the ground; this one does not.
    Edges are left out: they are mixes of two palette colours."""
    spread = np.asarray(img.filter(ImageFilter.MaxFilter(7)), int) - np.asarray(img.filter(ImageFilter.MinFilter(7)), int)
    flat = np.asarray(img, float)[spread.max(axis=2) < 16]
    d = np.sqrt(((flat[:, None, :] - PALETTE[None]) ** 2).sum(-1)).min(axis=1)
    return float((d > limit).sum() / (img.size[0] * img.size[1]))


def find_raw(slug: str) -> Path | None:
    for ext in (".png", ".jpg", ".jpeg", ".webp"):
        p = RAW / f"{slug}{ext}"
        if p.exists():
            return p
    return None


def contact_sheet(done: list[tuple[dict, Path]]) -> None:
    cols, tile, pad, label = 10, 216, 8, 22
    rows = (len(done) + cols - 1) // cols
    size = (cols * (tile + pad) + pad, rows * (tile + label + pad) + pad)
    sheet = Image.new("RGB", size, tuple(int(v) for v in GROUND))
    draw = ImageDraw.Draw(sheet)
    font = ImageFont.load_default()
    for i, (shot, p) in enumerate(done):
        x = pad + (i % cols) * (tile + pad)
        y = pad + (i // cols) * (tile + label + pad)
        sheet.paste(Image.open(p).convert("RGB").resize((tile, tile), Image.LANCZOS), (x, y))
        caption = f"{shot['date']} {shot['occasion']}"[:34]
        draw.text((x, y + tile + 4), caption, fill=tuple(int(v) for v in PAPER), font=font)
    sheet.save(OUT / "contact-sheet.png")


def main() -> None:
    done, missing = [], []
    for shot in DATA["shots"]:
        raw = find_raw(shot["slug"])
        if raw is None:
            missing.append(shot["slug"])
            continue
        img, cropped = Image.open(raw).convert("RGB"), False
        if shot["source"] == "blender":
            assert img.size == SIZE, f"{shot['slug']} is {img.size}"
        else:
            img, cropped = strip_paper_border(img)
            img = repair(snap_levels(square(img)), shot.get("repair", {}))
        out = OUT / f"{shot['slug']}.png"
        img.save(out, optimize=True)
        share, stray = off_palette(img), stray_colour(img)
        notes = ["paper border cropped"] if cropped else []
        notes += ["repaired"] if "repair" in shot else []
        notes += ["check colours"] if share > 0.05 or stray > 0.002 else []
        print(f"{shot['slug']:32s} off-palette {share:5.1%}  stray {stray:5.2%}  {', '.join(notes)}")
        done.append((shot, out))
    if done:
        contact_sheet(done)
    print(f"\n{len(done)} finished, {len(missing)} missing")
    for m in missing:
        print(f"  missing: {m}")


if __name__ == "__main__":
    main()
