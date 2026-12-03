"""Official B4++ Documentary Thumbnail Compositor (EP01-EP03 Locked Brand Formula).

Generates BOTH:
1. <prefix>_B_CLEAN_NOTEXT.png  (1920x1080, clean graded 2K art with ZERO text for YouTube A/B test)
2. <prefix>_FINAL.png           (1920x1080, exact EP01-EP03 upper-left bold Anton editorial stamp)

NEVER let an AI image generator bake text into the thumbnail!
Always generate a clean 2K Google Flow base image with dark negative space in the upper-left 40%
and hero B4++ Zero-Skin-Tone Stickman on the right 55-60%, then stamp text with THIS exact script.

Examples:
  # EP03 style (2 lines + gold hairline + metadata):
  python make_thumbnail_b4pp_template.py --input T1_EP04_RAW_2K.jpg --out-dir thumbs --prefix T1_EP04 \
    --line1 "ONE TYPO" --line2 "$81 MILLION" --accent gold --meta "BANGLADESH · 2016"

  # EP01 style (3 stacked lines: white / giant crimson / white):
  python make_thumbnail_b4pp_template.py --input T1_EP04_RAW_2K.jpg --out-dir thumbs --prefix T1_EP04 \
    --line1 "GONE IN" --line2 "60" --line3 "SECONDS" --accent crimson
"""
import argparse
import os
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1920, 1080
REPO_DIR = Path(__file__).resolve().parent


def find_font(kind: str, size: int) -> ImageFont.FreeTypeFont:
    if kind == "anton":
        cands = [
            REPO_DIR / "fonts" / "Anton.ttf",
            Path.home() / ".gemini" / "config" / "skills" / "directing-stickman-videos" / "assets" / "fonts" / "Anton.ttf",
            Path(r"C:\Windows\Fonts\impact.ttf"),
            Path(r"C:\Windows\Fonts\ariblk.ttf"),
        ]
    else:
        cands = [
            Path(r"C:\Windows\Fonts\seguisb.ttf"),
            Path(r"C:\Windows\Fonts\segoeui.ttf"),
            REPO_DIR / "fonts" / "ArchivoBlack.ttf",
            Path(r"C:\Windows\Fonts\arialbd.ttf"),
        ]
    for p in cands:
        if p.exists():
            return ImageFont.truetype(str(p), size)
    return ImageFont.load_default()


def prepare_base_1080p(raw_path: Path) -> Image.Image:
    bgr = cv2.imread(str(raw_path))
    if bgr is None:
        raise FileNotFoundError(f"Cannot read input plate: {raw_path}")
    # Cover-fit 16:9 cleanly at 1920x1080 with INTER_AREA (sharp 2K downscale)
    ih, iw = bgr.shape[:2]
    scale = max(W / float(iw), H / float(ih))
    nw, nh = int(round(iw * scale)), int(round(ih * scale))
    interp = cv2.INTER_AREA if scale < 1.0 else cv2.INTER_CUBIC
    res = cv2.resize(bgr, (nw, nh), interpolation=interp)
    x0, y0 = (nw - W) // 2, (nh - H) // 2
    crop = res[y0:y0 + H, x0:x0 + W]
    # Crisp graphic-novel ink edge enhancement (matches EP01-EP03 sharpness)
    sharp = cv2.addWeighted(crop, 1.24, cv2.GaussianBlur(crop, (0, 0), 0.9), -0.24, 0)
    return Image.fromarray(cv2.cvtColor(sharp, cv2.COLOR_BGR2RGB))


def draw_text_2x(
    base_rgb: Image.Image,
    line1: str,
    line2: str,
    line3: str = "",
    meta: str = "",
    accent: str = "gold",
    left_x: int = 92,
    top_y: int = 110,
    max_text_w: int = 860,
    darken_left: float = 0.32,
) -> Image.Image:
    """2x supersampled editorial typography identical to EP01/EP02/EP03 thumbnails."""
    im = base_rgb.convert("RGBA")

    # Subtle dark vignette behind upper-left text zone (guarantees crisp legibility, zero ugly boxes!)
    if darken_left > 0.0:
        grad = np.zeros((H, W, 4), dtype=np.uint8)
        xs = np.linspace(0.0, 1.0, W, dtype=np.float32)[None, :]
        ys = np.linspace(0.0, 1.0, H, dtype=np.float32)[:, None]
        mask = np.clip(1.0 - xs / 0.56, 0.0, 1.0) * np.clip(1.0 - ys / 0.78, 0.0, 1.0)
        grad[:, :, 3] = np.clip(mask * 255.0 * darken_left, 0, 255).astype(np.uint8)
        im.alpha_composite(Image.fromarray(grad, mode="RGBA"))

    # Draw text at 2x resolution then downsample LANCZOS for razor-sharp anti-aliased edges
    ov = Image.new("RGBA", (W * 2, H * 2), (0, 0, 0, 0))
    sh = Image.new("RGBA", (W * 2, H * 2), (0, 0, 0, 0))
    dr, sdr = ImageDraw.Draw(ov), ImageDraw.Draw(sh)

    accent_col = (247, 190, 44, 255) if accent == "gold" else (228, 44, 38, 255)
    white_col = (248, 247, 242, 255)
    stroke_col = (10, 12, 16, 255)

    # Auto-fit sizes to stay strictly inside left negative space (max_text_w * 2)
    def fit_anton(txt: str, start_sz: int, min_sz: int) -> ImageFont.FreeTypeFont:
        sz = start_sz
        while sz > min_sz:
            f = find_font("anton", sz)
            if dr.textlength(txt, font=f) <= max_text_w * 2:
                return f
            sz -= 8
        return find_font("anton", min_sz)

    l1 = line1.strip().upper()
    l2 = line2.strip().upper()
    l3 = line3.strip().upper()
    mt = meta.strip().upper()

    f1 = fit_anton(l1, 272, 160)
    f2_start = 470 if len(l2) <= 4 else (370 if len(l2) <= 9 else 310)
    f2 = fit_anton(l2, f2_start, 180)
    f3 = fit_anton(l3, 256, 150) if l3 else None
    fm = find_font("meta", 84)

    x2 = left_x * 2
    y = top_y * 2

    def stamp(text: str, font: ImageFont.FreeTypeFont, fill: tuple, sw: int):
        nonlocal y
        bb = dr.textbbox((0, 0), text, font=font, stroke_width=sw)
        h_box = bb[3] - bb[1]
        y_draw = y - bb[1]
        sdr.text((x2 + 12, y_draw + 16), text, font=font, fill=(0, 0, 0, 215), stroke_width=sw + 4, stroke_fill=(0, 0, 0, 215))
        dr.text((x2, y_draw), text, font=font, fill=fill, stroke_width=sw, stroke_fill=stroke_col)
        y += h_box + 42

    if l1:
        stamp(l1, f1, white_col, 16)
    if l2:
        stamp(l2, f2, accent_col, 18)
    if l3 and f3 is not None:
        stamp(l3, f3, white_col, 16)
    if mt:
        y += 28
        line_w = max(460, int(dr.textlength(mt, font=fm) * 1.15))
        dr.rectangle([x2, y, x2 + line_w, y + 6], fill=(245, 193, 59, 240))
        y += 38
        sdr.text((x2 + 4, y + 6), mt, font=fm, fill=(0, 0, 0, 210))
        dr.text((x2, y), mt, font=fm, fill=(238, 236, 228, 255))

    sh_blur = sh.filter(ImageFilter.GaussianBlur(radius=18))
    ov_final = Image.alpha_composite(sh_blur, ov).resize((W, H), resample=Image.LANCZOS)
    im.alpha_composite(ov_final)
    return im.convert("RGB")


def main():
    ap = argparse.ArgumentParser(description="Official B4++ Thumbnail Compositor (EP01-EP03 Standard)")
    ap.add_argument("--input", required=True, help="Clean 2K Google Flow raw thumbnail image (ZERO baked-in text!)")
    ap.add_argument("--out-dir", required=True, help="Output directory (e.g. RESEARCH/EP04/thumbs)")
    ap.add_argument("--prefix", required=True, help="Filename prefix (e.g. T1_EP04)")
    ap.add_argument("--line1", required=True, help="Top white hook line (1-3 short words, e.g. 'NO BULLETS')")
    ap.add_argument("--line2", required=True, help="Giant accent hero line (e.g. '3 MINUTES' or '$81M')")
    ap.add_argument("--line3", default="", help="Optional 3rd white line (e.g. 'SECONDS')")
    ap.add_argument("--meta", default="", help="Optional metadata line below gold hairline (e.g. 'TOKYO · 1968')")
    ap.add_argument("--accent", choices=["gold", "crimson"], default="gold")
    ap.add_argument("--left-x", type=int, default=92)
    ap.add_argument("--top-y", type=int, default=110)
    ap.add_argument("--max-w", type=int, default=860)
    ap.add_argument("--darken-left", type=float, default=0.28)
    args = ap.parse_args()

    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    clean_im = prepare_base_1080p(Path(args.input))
    clean_p = out_dir / f"{args.prefix}_B_CLEAN_NOTEXT.png"
    clean_im.save(str(clean_p), optimize=True)

    final_im = draw_text_2x(
        clean_im,
        line1=args.line1,
        line2=args.line2,
        line3=args.line3,
        meta=args.meta,
        accent=args.accent,
        left_x=args.left_x,
        top_y=args.top_y,
        max_text_w=args.max_w,
        darken_left=args.darken_left,
    )
    final_p = out_dir / f"{args.prefix}_FINAL.png"
    final_im.save(str(final_p), optimize=True)
    print(f"[OK] Clean A/B : {clean_p}")
    print(f"[OK] Final Lock: {final_p}")


if __name__ == "__main__":
    main()
