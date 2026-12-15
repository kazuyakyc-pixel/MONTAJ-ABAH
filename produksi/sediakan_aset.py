"""Sediakan aset gambar untuk montaj SPEM.

Setiap foto dijadikan bingkai 1920x1080: gambar asal di tengah (tanpa dipotong),
latar belakang ialah salinan kabur gambar yang sama, dan rona hangat yang seragam.

Guna:  python3 -I sediakan_aset.py <folder_gambar_mentah> <folder_output>
"""
import sys, os
from PIL import Image, ImageFilter, ImageEnhance, ImageOps

SRC, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
W, H = 1920, 1080

# nama_output: (fail_sumber, kotak_potong atau None)
FOTO = {
    # Babak 1 — monumen sepi
    "b1_akhbar_kiri": ("L_storyboard.jpg", (228, 305, 585, 505)),
    "b1_akhbar_kanan": ("L_storyboard.jpg", (588, 305, 868, 505)),
    "b1_masjid": ("L_brosur.jpg", (20, 470, 625, 735)),
    # Babak 2 — usul di persidangan
    "b2_a": ("Z28.jpg", None),
    "b2_b": ("Z33.jpg", None),
    "b2_c": ("Z13.jpg", None),
    # Babak 3 — kumpulan kerja strategik
    "b3_a": ("L_mesyuarat_jaipk.jpg", None),
    "b3_b": ("Z16.jpg", None),
    "b3_c": ("Z29.jpg", None),
    "b3_d": ("Z03.jpg", None),
    # Babak 4 — fasa kajian
    "b4_a": ("L_ciast_kumpulan.jpg", None),
    "b4_b": ("L_kajian_ciast.jpg", None),
    "b4_c": ("Z34.jpg", None),
    "b4_d": ("Z46.jpg", None),
    # Sorotan Abah
    "abah_a": ("L_tvet.jpg", None),
    "abah_b": ("L_race_ilb.jpg", None),
    "abah_c": ("L_usas_salam.jpg", None),
    # Babak 5 — program rintis
    "b5_a": ("Z11.jpg", None),
    "b5_b": ("Z42.jpg", None),
    "b5_c": ("Z22.jpg", None),
    "b5_d": ("Z49.jpg", None),
    "b5_e": ("L_watikah.jpg", None),
    "b5_f": ("Z21.jpg", None),
    # Babak 6 — hari ini
    "b6_a": ("L_kumpulan_masjid.jpg", (0, 0, 1000, 425)),
    "b6_b": ("Z38.jpg", None),
    "b6_c": ("Z31.jpg", None),
    "b6_buku": ("L_buku_tmnp.jpg", None),
}

LOGO = {
    "logo_maipk": ("banner.png", (540, 60, 668, 200)),
    "logo_jaipk": ("banner.png", (752, 66, 925, 238)),
    "logo_usas": ("banner.png", (1008, 84, 1124, 186)),
    "logo_jpmrpb": ("banner.png", (1203, 48, 1418, 242)),
    "logo_tmnp": ("L_logo_tmnp.jpg", None),
}


def gred(im):
    im = ImageEnhance.Contrast(im).enhance(1.06)
    im = ImageEnhance.Color(im).enhance(1.05)
    r, g, b = im.split()
    r = r.point(lambda v: min(255, int(v * 1.04 + 3)))
    b = b.point(lambda v: int(v * 0.95))
    return Image.merge("RGB", (r, g, b))


def bingkai(im):
    latar = ImageOps.fit(im, (W, H)).filter(ImageFilter.GaussianBlur(40))
    latar = ImageEnhance.Brightness(latar).enhance(0.45)
    depan = im.copy()
    depan.thumbnail((W, H), Image.LANCZOS) if depan.width > W or depan.height > H else None
    s = min(W / depan.width, H / depan.height)
    depan = depan.resize((round(depan.width * s), round(depan.height * s)), Image.LANCZOS)
    latar.paste(depan, ((W - depan.width) // 2, (H - depan.height) // 2))
    return latar


for nama, (f, kotak) in FOTO.items():
    im = ImageOps.exif_transpose(Image.open(os.path.join(SRC, f))).convert("RGB")
    if kotak:
        im = im.crop(kotak)
    gred(bingkai(im)).save(os.path.join(OUT, nama + ".jpg"), quality=90)

for nama, (f, kotak) in LOGO.items():
    im = Image.open(os.path.join(SRC, f)).convert("RGB")
    if kotak:
        im = im.crop(kotak)
    im.save(os.path.join(OUT, nama + ".png"))

print("Siap:", len(FOTO), "foto,", len(LOGO), "logo")
