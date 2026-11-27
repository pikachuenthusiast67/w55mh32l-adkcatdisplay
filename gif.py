import os
import struct
from PIL import Image

SHEET_PATH = "Cats_32x32.png"
OUT_DIR = "sprites"
TILE_SIZE = 32
SCALE = 3
BG_COLOR = (255, 255, 255)  # Match your screen/scene background color

FRAMES_TO_EXPORT = {
    "grey_cat_0": 0,
    "grey_cat_1": 1,
    "grey_cat_2": 2,
    "grey_cat_3": 3,
}

os.makedirs(OUT_DIR, exist_ok=True)
sheet = Image.open(SHEET_PATH).convert("RGBA")
sheet_w, sheet_h = sheet.size
total_frames = sheet_w // TILE_SIZE
print(f"Loaded {SHEET_PATH}: {sheet_w}x{sheet_h} ({total_frames} frames total)")

for name, idx in FRAMES_TO_EXPORT.items():
    x0 = idx * TILE_SIZE
    tile = sheet.crop((x0, 0, x0 + TILE_SIZE, TILE_SIZE))

    # Composite onto BG_COLOR using alpha channel so transparent areas match the background
    bg = Image.new("RGBA", (TILE_SIZE, TILE_SIZE), (*BG_COLOR, 255))
    composited = Image.alpha_composite(bg, tile).convert("RGB")

    # Scale up with NEAREST so pixel art stays sharp
    out_size = TILE_SIZE * SCALE
    resized = composited.resize((out_size, out_size), Image.Resampling.NEAREST)

    buf = bytearray()
    for r, g, b in resized.getdata():
        rgb565 = ((r & 0xF8) << 8) | ((g & 0xFC) << 3) | (b >> 3)
        buf.extend(struct.pack(">H", rgb565))

    out_path = os.path.join(OUT_DIR, f"{name}.bin")
    with open(out_path, "wb") as f:
        f.write(buf)
    print(f"Exported {out_path} ({out_size}x{out_size}, {len(buf)} bytes)")
