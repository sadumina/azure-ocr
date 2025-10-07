# generate_synthetic_plates.py
import os, random, csv
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
import cv2

OUT_DIR = "synthetic"
os.makedirs(OUT_DIR, exist_ok=True)

# fonts - use a TTF that looks like a plate (install one or use a system font)
FONT_PATH = "arial.ttf"  # change to a plate-like font available on your system
FONT_SIZE = 48

def make_plate_text(country="generic"):
    # simple formats: 3 letters + 3 digits or 2 letters + 4 digits, etc.
    patterns = [
        lambda: "".join(random.choices("ABCDEFGHIJKLMNOPQRSTUVWXYZ", k=3)) + "-" + "".join(random.choices("0123456789", k=3)),
        lambda: "".join(random.choices("ABCDEFGHIJKLMNOPQRSTUVWXYZ", k=2)) + " " + "".join(random.choices("0123456789", k=4)),
    ]
    return random.choice(patterns)()

def create_plate_image(text, width=320, height=80, bg_color=(255,255,255), text_color=(0,0,0)):
    img = Image.new("RGB", (width, height), bg_color)
    draw = ImageDraw.Draw(img)
    try:
        font = ImageFont.truetype(FONT_PATH, FONT_SIZE)
    except Exception:
        font = ImageFont.load_default()
    w, h = draw.textsize(text, font=font)
    x = (width - w)//2
    y = (height - h)//2
    draw.text((x, y), text, fill=text_color, font=font)
    # add border and a tiny noise
    draw.rectangle([0,0,width-1,height-1], outline=(0,0,0))
    return img

def distort_and_place(plate_img):
    # rotate slightly
    angle = random.uniform(-10, 10)
    plate_img = plate_img.rotate(angle, expand=1, resample=Image.BICUBIC)
    # blur slightly
    if random.random() < 0.5:
        plate_img = plate_img.filter(ImageFilter.GaussianBlur(radius=random.uniform(0,1.5)))
    # create a simple car-like background
    bg = Image.new("RGB", (640, 480), (random.randint(10,50),)*3)
    # random place plate near bottom center
    px = (bg.width - plate_img.width)//2 + random.randint(-40,40)
    py = bg.height - plate_img.height - random.randint(40, 80)
    bg.paste(plate_img, (px, py), plate_img.convert("RGBA"))
    # add brightness noise
    arr = np.array(bg).astype(np.uint8)
    if random.random() < 0.4:
        arr = cv2.add(arr, np.random.randint(0,30,(arr.shape), dtype=np.uint8))
    return Image.fromarray(arr)

# generate examples
n = 200
csv_path = os.path.join(OUT_DIR, "labels.csv")
with open(csv_path, "w", newline="") as csvf:
    writer = csv.writer(csvf)
    writer.writerow(["filename","plate_text"])
    for i in range(n):
        text = make_plate_text()
        plate = create_plate_image(text)
        final = distort_and_place(plate)
        fname = f"plate_{i:04d}.jpg"
        final.save(os.path.join(OUT_DIR, fname), quality=90)
        writer.writerow([fname, text])

print("Generated", n, "synthetic images in", OUT_DIR)
