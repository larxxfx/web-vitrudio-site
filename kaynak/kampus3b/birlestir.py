"""Saydam render'ı sayfa zeminine (bordo) oturtur; derinlik verilirse uzaklıkla artan ince hava ekler.
birlestir.py GIRDI CIKTI [DERINLIK]"""
import sys
import numpy as np
from PIL import Image, ImageFilter
Z = np.array([0x21, 0x08, 0x0D]) / 255; HAVA = np.array([0x4A, 0x26, 0x2C]) / 255
g = Image.open(sys.argv[1]).convert("RGBA"); a = np.asarray(g).astype(float) / 255; c, al = a[..., :3], a[..., 3:]
if len(sys.argv) > 3:
    d = np.asarray(Image.open(sys.argv[3]).convert("RGB").resize(g.size)).astype(float)[..., :1] / 255; f = .30 * np.clip(d, 0, 1) ** 1.5; c = c * (1 - f) + HAVA * f
c = c * al + Z * (1 - al); im = Image.fromarray((np.clip(c, 0, 1) * 255 + .5).astype("uint8"))
b = np.asarray(im.filter(ImageFilter.GaussianBlur(g.size[0] / 160))).astype(float) / 255; c = np.asarray(im).astype(float) / 255
c = c + .10 * np.clip(b - .35, 0, 1) * (1 - c)                                   # mercekte çok hafif yayılma
Image.fromarray((np.clip(c, 0, 1) * 255 + .5).astype("uint8")).save(sys.argv[2])
