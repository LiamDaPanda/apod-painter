import math
import random
import sys
from PIL import Image, ImageDraw, ImageOps, ImageFilter
from datetime import date
import json
import os
import urllib.request

WIDTH, HEIGHT = 2560, 1440
def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "wallpaper-maker"})
    return urllib.request.urlopen(req).read()

def fetch_sky(day):
    folder = os.path.join(os.path.expanduser("~"), "APOD Painter")
    os.makedirs(folder, exist_ok=True)
    cache = os.path.join(folder, f"apod-{day}.jpg")
    if not os.path.exists(cache):
        slug = day[2:].replace("-", "")   
        meta = json.loads(get(f"https://science.nasa.gov/wp-json/wp/v2/apod-basic/{slug}"))
        if meta.get("media_type") != "image" or not meta.get("hdurl"):
            raise ValueError(f"No picture for {day}. Try another date.")
        with open(cache, "wb") as f:
            f.write(get(meta["hdurl"]))
    return Image.open(cache).convert("RGB")

def make_wallpaper(day, width, height):             
    rng = random.Random(day)                                   
    photo = fetch_sky(day)
    sw = 320                                               
    sh = sw * height // width                                 
    sky = ImageOps.fit(photo, (sw, sh))
    rgb = sky.load()
    grey = sky.convert("L").load()

    def lum(x, y):
        return grey[min(sw - 1, max(0, int(x))), min(sh - 1, max(0, int(y)))]

    scale = sw / width
    image = Image.new("RGB", (width, height), (5, 6, 10))
    draw = ImageDraw.Draw(image, "RGBA")

    for n in range(15000):
        x, y = rng.uniform(0, width), rng.uniform(0, height)
        r, g, b = rgb[min(sw - 1, int(x * scale)), min(sh - 1, int(y * scale))]
        points = [(x, y)]
        for step in range(20):
            sx, sy = x * scale, y * scale
            gx = lum(sx + 1, sy) - lum(sx - 1, sy)
            gy = lum(sx, sy + 1) - lum(sx, sy - 1)
            angle = math.atan2(gy, gx) + math.pi / 2
            x += math.cos(angle) * 6
            y += math.sin(angle) * 6
            points.append((x, y))
        draw.line(points, fill=(r, g, b, 90), width=2)
    return image                                          
if __name__ == "__main__":
    day = sys.argv[1] if len(sys.argv) > 1 else date.today().isoformat()
    print("date:", day)
    make_wallpaper(day, WIDTH, HEIGHT).save(f"wallpaper-{day}.png")