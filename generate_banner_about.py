import os
from PIL import Image, ImageDraw, ImageFont
import numpy as np

width = 1920
height = 1080
base_dir = os.path.dirname(__file__)

print("Generating base background...")
img = Image.new('RGBA', (width, height), (5, 5, 5, 255))

# Сетка
grid_overlay = Image.new('RGBA', (width, height), (0, 0, 0, 0))
draw_grid = ImageDraw.Draw(grid_overlay)
grid_color = (255, 255, 255, 5)
for x in range(0, width, 60):
    draw_grid.line([(x, 0), (x, height)], fill=grid_color, width=1)
for y in range(0, height, 60):
    draw_grid.line([(0, y), (width, y)], fill=grid_color, width=1)
img = Image.alpha_composite(img, grid_overlay)

# Фоновый текст
text_overlay = Image.new('RGBA', (width, height), (0, 0, 0, 0))
draw_text = ImageDraw.Draw(text_overlay)
text_color = (255, 255, 255, 2)
try:
    bg_font = ImageFont.truetype("C:\\Windows\\Fonts\\seguibl.ttf", 200)
except:
    bg_font = ImageFont.load_default()

text_line = "AFLOAT MARKET   " * 5
for y in range(-150, height + 200, 180):
    offset = -300 if (y // 180) % 2 == 0 else -100
    draw_text.text((offset, y), text_line, font=bg_font, fill=text_color)
img = Image.alpha_composite(img, text_overlay)

# Шум
noise = np.random.randint(0, 256, (height, width, 4), dtype=np.uint8)
noise[:, :, 0:3] = 255
noise[:, :, 3] = 3
noise_img = Image.fromarray(noise, 'RGBA')
base_bg = Image.alpha_composite(img, noise_img)

# Загрузка лого
logo_path = os.path.join(base_dir, 'logo.png')
try:
    logo = Image.open(logo_path).convert("RGBA")
    logo.thumbnail((120, 120), Image.Resampling.LANCZOS)
except Exception:
    logo = None

# Шрифт
try:
    main_font = ImageFont.truetype("C:\\Windows\\Fonts\\seguibl.ttf", 200) 
except:
    main_font = ImageFont.load_default()

text = "О НАС:3"
print(f"Generating banner for {text}...")
banner = base_bg.copy()

if logo:
    banner.paste(logo, (45, 45), logo)

text_layer = Image.new('RGBA', (width, height), (0,0,0,0))
draw = ImageDraw.Draw(text_layer)

bbox = draw.textbbox((0, 0), text, font=main_font)
text_w = bbox[2] - bbox[0]
text_h = bbox[3] - bbox[1]

x = (width - text_w) / 2
y = (height - text_h) / 2 - 40

shadow_offset = 6
draw.text((x+shadow_offset, y+shadow_offset), text, fill=(0, 0, 0, 120), font=main_font)
draw.text((x, y), text, fill=(255, 255, 255, 255), font=main_font)

banner = Image.alpha_composite(banner, text_layer)

out_path = os.path.join(base_dir, 'banner_about.png')
banner.convert('RGB').save(out_path)
print(f"Saved: {out_path}")
