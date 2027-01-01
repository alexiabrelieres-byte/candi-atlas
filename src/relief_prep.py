"""Crop and resize downloaded photodharma.net photos for the relief stories.
Usage: python3 src/relief_prep.py <folder with the downloads>   (original file names, e.g. 033-Asking-Forgiveness-Original.jpg)
Crops are fractions of the original photo (left, top, right, bottom); the tap points in reliefs_data.py are measured on the cropped photo."""
import os, sys, re
from PIL import Image, ImageOps
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'relief_img')
FULL = (0, 0, 1, 1)
PHOTOS = [  # start of the original file name, name in relief_img, crop
 ('033-Asking-Forgiveness', 'sukuh-1-kneeling', FULL),
 ('032-Characters-at-Farm-House', 'sukuh-2-graveyard', FULL),
 ('031-Farm-Scene', 'sukuh-3-uma', FULL),
 ('030-Males-and-Female', 'sukuh-4-hermit', FULL),
 ('029-Three-Characters', 'sukuh-5-bima', FULL),
 ('038-Ganesh-and-the-Smith', 'sukuh-6-smithy', (.0253, .1616, .5303, .7071)),
 ('062-Kunjarakarna', 'jago-1-wish', (.2149, .2095, 1, .7482)),
 ('065-Kunjarakarna', 'jago-2-pot', (.1433, .2272, .7199, .7595)),
 ('066-Kunjarakarna', 'jago-3-carry', (.0702, .1001, .6805, .7195)),
 ('067-Kunjarakarna', 'jago-4-beasts', (.1999, .1132, .9499, .6938)),
 ('068-Kunjarakarna', 'jago-5-palace', (.1719, .0965, 1, .683)),
 ('071-Kunjarakarna', 'jago-6-teacher', (0, .2375, .8596, .755)),
 ('001-Killing-Living-Beings', 'karma-1-fishing', (.043, .0731, .9563, .8778)),
 ('019-Giving-Effective-Medicine', 'karma-2-massage', FULL),
 ('021-Anger', 'karma-3-grumpy', FULL),
 ('089-Killing-Animals', 'karma-4-soup', (.4993, .0771, 1, .9301)),
 ('150-By-Giving-Sandals', 'karma-5-sandals', FULL),
 ('126-One-has-Wealth', 'karma-6-heaven', FULL)]

def save(img, name, box, maxw=2576):
    W, H = img.size; img = img.crop((round(box[0] * W), round(box[1] * H), round(box[2] * W), round(box[3] * H)))
    if img.width > maxw: img = img.resize((maxw, round(img.height * maxw / img.width)), Image.LANCZOS)
    img.save(os.path.join(OUT, name + '.jpg'), 'JPEG', quality=88, optimize=True, progressive=True); return img.size

if __name__ == '__main__':
    d = sys.argv[1]; files = [f for f in os.listdir(d) if re.search(r'\.jpe?g$', f, re.I)]; missing = []
    for start, name, box in PHOTOS:
        f = [x for x in files if re.sub(r'[\s_]+', '-', x).lower().find(start.lower()) >= 0]
        if not f: missing.append(start); continue
        print(name, save(ImageOps.exif_transpose(Image.open(os.path.join(d, f[0]))).convert('RGB'), name, box))
    if missing: print('STILL MISSING:', *missing, sep='\n  ')
