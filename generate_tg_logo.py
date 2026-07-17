import sys
import os
from PIL import Image, ImageDraw
import numpy as np

width = 1024
height = 1024
base_dir = os.path.dirname(__file__)

print("Generating LIGHT Telegram logo...")

# 1. Основной фон - чуть серенький (off-white)
img = Image.new('RGBA', (width, height), (245, 245, 247, 255))

# 2. Техническая сетка (теперь темно-серая/черная)
grid_overlay = Image.new('RGBA', (width, height), (0, 0, 0, 0))
draw_grid = ImageDraw.Draw(grid_overlay)
grid_color = (0, 0, 0, 15) # ~6% прозрачности черного
for x in range(0, width, 40):
    draw_grid.line([(x, 0), (x, height)], fill=grid_color, width=1)
for y in range(0, height, 40):
    draw_grid.line([(0, y), (width, y)], fill=grid_color, width=1)
img = Image.alpha_composite(img, grid_overlay)

# 3. Эффект шума (Grain) - темный шум для светлого фона
print("Adding noise...")
noise = np.random.randint(0, 256, (height, width, 4), dtype=np.uint8)
noise[:, :, 0:3] = 0   # Делаем шум черным
noise[:, :, 3] = 6     # Очень слабая непрозрачность
noise_img = Image.fromarray(noise, 'RGBA')
img = Image.alpha_composite(img, noise_img)

# 4. Центрируем логотип с обрезкой пустых краев
logo_path = os.path.join(base_dir, 'logo.png')
try:
    logo = Image.open(logo_path).convert("RGBA")
    
    # КРИТИЧНОЕ ИСПРАВЛЕНИЕ: Обрезаем все пустые прозрачные пиксели по краям картинки логотипа.
    # Это гарантирует, что визуальный центр совпадет с математическим!
    bbox = logo.getbbox()
    if bbox:
        logo = logo.crop(bbox)
        
    # Увеличиваем размер логотипа по вашей просьбе (с 600 до 800)
    logo.thumbnail((800, 800), Image.Resampling.LANCZOS)
    logo_w, logo_h = logo.size
    
    # Идеальная центровка
    x = (width - logo_w) // 2
    y = (height - logo_h) // 2
    
    img.paste(logo, (x, y), logo)
    print("Logo cropped, resized and strictly centered.")
except Exception as e:
    print(f"Warning: Could not load logo.png: {e}")

final_img = img.convert('RGB') 

output_path = os.path.join(base_dir, 'logo_telegram.png')
final_img.save(output_path)
print(f"Light Telegram logo saved to: {output_path}")
