import os
from PIL import Image, ImageDraw
import numpy as np

width = 1024
height = 1024
base_dir = os.path.dirname(__file__)

# Подготовка логотипа
logo_path = os.path.join(base_dir, 'logo.png')
try:
    logo = Image.open(logo_path).convert("RGBA")
    bbox = logo.getbbox()
    if bbox:
        logo = logo.crop(bbox)
    logo.thumbnail((800, 800), Image.Resampling.LANCZOS)
    logo_w, logo_h = logo.size
    logo_x = (width - logo_w) // 2
    logo_y = (height - logo_h) // 2
    print("Logo prepped successfully.")
except Exception as e:
    print("Error loading logo:", e)
    logo = None

def generate_logo(filename, bg_color, grid_color, noise_color='white'):
    img = Image.new('RGBA', (width, height), bg_color)
    
    # Сетка
    grid_overlay = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    draw_grid = ImageDraw.Draw(grid_overlay)
    for x in range(0, width, 40):
        draw_grid.line([(x, 0), (x, height)], fill=grid_color, width=1)
    for y in range(0, height, 40):
        draw_grid.line([(0, y), (width, y)], fill=grid_color, width=1)
    img = Image.alpha_composite(img, grid_overlay)
    
    # Шум
    noise = np.random.randint(0, 256, (height, width, 4), dtype=np.uint8)
    if noise_color == 'white':
        noise[:, :, 0:3] = 255
    else:
        noise[:, :, 0:3] = 0
    noise[:, :, 3] = 5
    noise_img = Image.fromarray(noise, 'RGBA')
    img = Image.alpha_composite(img, noise_img)
    
    # Вставка лого
    if logo:
        img.paste(logo, (logo_x, logo_y), logo)
    
    out_path = os.path.join(base_dir, filename)
    img.convert('RGB').save(out_path)
    print(f"Saved: {out_path}")

# 1. Логотип для Канала (темно-серый с белой сеткой)
print("Generating Channel Logo...")
# Цвет #1A1A1A
generate_logo('logo_channel.png', (26, 26, 26, 255), (255, 255, 255, 15), 'white')

# 2. Логотип для Поддержки (уникальный цвет)
print("Generating Support Logo...")
# Сделаем поддержку в стиле киберпанк/IT: очень глубокий сине-черный фон с яркой циановой (голубой) сеткой
generate_logo('logo_support.png', (5, 9, 15, 255), (0, 255, 255, 25), 'white')

print("Done!")
