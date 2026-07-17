import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np

width = 1920
height = 1080
base_dir = os.path.dirname(__file__)

print("Generating enhanced premium base background...")

# 1. Фон с радиальным градиентом (темнее по краям, светлее и сочнее в центре)
base_img = Image.new('RGBA', (width, height), (15, 8, 25, 255)) # Глубокий темный баклажан по краям

glow_bg = Image.new('RGBA', (width, height), (0, 0, 0, 0))
draw_glow = ImageDraw.Draw(glow_bg)
for i in range(150, 0, -3):
    radius = i * 7
    color = (85, 38, 125, int(i * 0.4)) # Сочное фиолетовое свечение
    bbox = [width//2 - radius, height//2 - radius, width//2 + radius, height//2 + radius]
    draw_glow.ellipse(bbox, fill=color)
base_img = Image.alpha_composite(base_img, glow_bg)

# 2. Клеточный фон (чуть ярче, чтобы не терялся)
grid_overlay = Image.new('RGBA', (width, height), (0, 0, 0, 0))
draw_grid = ImageDraw.Draw(grid_overlay)
grid_color = (255, 255, 255, 12)
for x in range(0, width, 60):
    draw_grid.line([(x, 0), (x, height)], fill=grid_color, width=1)
for y in range(0, height, 60):
    draw_grid.line([(0, y), (width, y)], fill=grid_color, width=1)
base_img = Image.alpha_composite(base_img, grid_overlay)

# 3. Технические элементы (крестики в углах для стиля)
draw_tech = ImageDraw.Draw(base_img)
tech_color = (255, 255, 255, 40)
for cx, cy in [(60, height-60), (width-60, 60), (width-60, height-60), (60, 60)]:
    draw_tech.line([(cx-12, cy), (cx+12, cy)], fill=tech_color, width=2)
    draw_tech.line([(cx, cy-12), (cx, cy+12)], fill=tech_color, width=2)

# 4. Кинематографичный шум (Grain), чтобы убрать плоскую "блеклость"
print("Adding cinematic grain...")
noise = np.random.randint(0, 256, (height, width, 4), dtype=np.uint8)
noise[:, :, 0:3] = 255
noise[:, :, 3] = 6 # Легкий, но заметный шум
noise_img = Image.fromarray(noise, 'RGBA')
base_img = Image.alpha_composite(base_img, noise_img)

# Загрузка шрифтов
try:
    main_font = ImageFont.truetype("C:\\Windows\\Fonts\\seguibl.ttf", 220) # Сделали чуть крупнее
    handle_font = ImageFont.truetype("C:\\Windows\\Fonts\\seguibl.ttf", 36)
except:
    main_font = ImageFont.load_default()
    handle_font = ImageFont.load_default()

# Загрузка логотипа
logo_path = os.path.join(base_dir, 'logo.png')
try:
    orig_logo = Image.open(logo_path).convert("RGBA")
    bbox = orig_logo.getbbox()
    if bbox:
        orig_logo = orig_logo.crop(bbox)
    orig_logo.thumbnail((60, 60), Image.Resampling.LANCZOS)
    
    white_bg = Image.new("RGBA", orig_logo.size, (255, 255, 255, 255))
    logo = Image.new("RGBA", orig_logo.size, (0, 0, 0, 0))
    logo.paste(white_bg, (0, 0), mask=orig_logo)
except Exception as e:
    logo = None
    print(f"Error loading logo: {e}")

banners = {
    'main': 'ГЛАВНАЯ',
    'support': 'ПОДДЕРЖКА',
    'catalog': 'КАТАЛОГ',
    'history': 'ИСТОРИЯ'
}

for filename, text in banners.items():
    print(f"Generating {filename}.jpg ...")
    
    img = base_img.copy()
    draw = ImageDraw.Draw(img)
    
    # --- Блок логотипа ---
    start_x = 80
    start_y = 80
    
    if logo:
        img.paste(logo, (start_x, start_y), mask=logo)
        text_x = start_x + logo.width + 20
        text_y = start_y + (logo.height // 2) - 2
    else:
        text_x = start_x
        text_y = start_y + 30
        
    draw.text((text_x, text_y), "@afloatmarket_bot", fill=(255, 255, 255, 180), font=handle_font, anchor="lm")
    
    # --- Главный текст с НЕОНОВЫМ СВЕЧЕНИЕМ ---
    # Свечение 1 (Циановое/голубое)
    glow_cyan = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    draw_cyan = ImageDraw.Draw(glow_cyan)
    draw_cyan.text((width // 2 - 4, height // 2 - 4), text, fill=(0, 255, 255, 180), font=main_font, anchor="mm")
    glow_cyan = glow_cyan.filter(ImageFilter.GaussianBlur(12))
    img = Image.alpha_composite(img, glow_cyan)
    
    # Свечение 2 (Розово-пурпурное, для объема)
    glow_pink = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    draw_pink = ImageDraw.Draw(glow_pink)
    draw_pink.text((width // 2 + 4, height // 2 + 4), text, fill=(255, 0, 150, 180), font=main_font, anchor="mm")
    glow_pink = glow_pink.filter(ImageFilter.GaussianBlur(12))
    img = Image.alpha_composite(img, glow_pink)
    
    # Сам текст кристально белый поверх свечения
    draw_final = ImageDraw.Draw(img)
    draw_final.text((width // 2, height // 2), text, fill=(255, 255, 255, 255), font=main_font, anchor="mm")
    
    out_path = os.path.join(base_dir, f'{filename}.jpg')
    img.convert('RGB').save(out_path, format='JPEG', quality=100)
    print(f"Saved: {out_path}")

print("All jpg banners generated successfully!")
