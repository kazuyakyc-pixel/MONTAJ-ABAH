"""Aset gambar untuk montaj v2.

Dua mod:
  cover  -> gambar landskap dipotong memenuhi 1920x1080 (titik fokus cx, cy dalam 0..1)
  kad    -> gambar potret/poster: <nama>.jpg (gambar penuh, muat dalam 1700x980)
            + <nama>_bg.jpg (latar kabur gelap 1920x1080)
Guna:  python3 -I sediakan_aset_v2.py <folder_gambar_mentah> <folder_output>
"""
import os, sys
from PIL import Image, ImageEnhance, ImageFilter, ImageOps

SRC, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
W, H = 1920, 1080

# nama: (fail, mod, kotak_potong|None, (cx, cy))
F = {
    # hook & tajuk
    "h_masjid":   ("N_poster.jpg", "cover", (0, 500, 640, 772), (.5, .6)),
    "h_kumpulan": ("L_kumpulan_masjid.jpg", "cover", (0, 0, 1000, 425), (.5, .5)),
    "h_z21":      ("Z21.jpg", "cover", None, (.5, .45)),
    "h_z17":      ("Z17.jpg", "cover", None, (.5, .4)),
    "h_z39":      ("Z39.jpg", "cover", None, (.5, .55)),
    "h_watikah":  ("L_watikah.jpg", "cover", None, (.5, .4)),
    "h_kelantan": ("L_masjid_kelantan.jpg", "cover", None, (.5, .5)),
    # usul & kumpulan kerja
    "u_z28":      ("Z28.jpg", "cover", None, (.5, .4)),
    "u_z33":      ("Z33.jpg", "cover", None, (.5, .5)),
    "u_z13":      ("Z13.jpg", "cover", None, (.5, .5)),
    "k_jaipk":    ("L_mesyuarat_jaipk.jpg", "cover", None, (.5, .5)),
    "k_z16":      ("Z16.jpg", "cover", None, (.5, .5)),
    "k_z29":      ("Z29.jpg", "cover", None, (.5, .55)),
    # kajian 16 bulan
    "j_ciast":    ("L_ciast_kumpulan.jpg", "cover", None, (.5, .45)),
    "j_kajian":   ("L_kajian_ciast.jpg", "cover", None, (.5, .5)),
    "j_ilp":      ("Z46.jpg", "cover", None, (.5, .5)),
    "j_z34":      ("Z34.jpg", "cover", None, (.5, .5)),
    "j_z40":      ("Z40.jpg", "cover", None, (.5, .55)),
    "j_z22":      ("Z22.jpg", "cover", None, (.5, .5)),
    "j_jakim":    ("Z12.jpg", "cover", None, (.5, .5)),
    "j_z37":      ("Z37.jpg", "cover", None, (.5, .5)),
    "j_z47":      ("Z47.jpg", "cover", None, (.5, .5)),
    "j_z41":      ("Z41.jpg", "cover", None, (.5, .5)),
    # FGD
    "fgd":        ("N_fgd.jpg", "cover", None, (.5, .45)),
    # Abah
    "a_tvet":     ("L_tvet.jpg", "cover", None, (.5, .45)),
    "a_race":     ("L_race_ilb.jpg", "cover", None, (.5, .5)),
    "a_salam":    ("L_usas_salam.jpg", "kad", None, None),
    # laporan & kelulusan
    "l_z03":      ("Z03.jpg", "cover", None, (.5, .5)),
    "l_z45":      ("Z45.jpg", "cover", None, (.5, .5)),
    "l_rintis":   ("Z11.jpg", "cover", None, (.5, .35)),
    "l_z14":      ("Z14.jpg", "cover", None, (.5, .5)),
    # pentas ke pentas 2026
    "p_wcit":     ("Z27.jpg", "cover", None, (.5, .4)),
    "p_wcit2":    ("Z26.jpg", "kad", None, None),
    "p_ubudiah":  ("L_taklimat_ubudiah.jpg", "cover", None, (.5, .5)),
    "p_konv":     ("N_konvensyen.jpg", "kad", None, None),
    "p_skm":      ("Z49.jpg", "cover", None, (.5, .45)),
    "p_z31":      ("Z31.jpg", "cover", None, (.5, .5)),
    # hari ini
    "t_z42":      ("Z42.jpg", "cover", None, (.5, .5)),
    "t_z38":      ("Z38.jpg", "cover", None, (.5, .5)),
    "t_z48":      ("Z48.jpg", "cover", None, (.5, .45)),
    "t_z36":      ("Z36.jpg", "kad", None, None),
    # 2027 & penutup
    "z_poster":   ("N_poster.jpg", "kad", (0, 0, 640, 885), None),
    "z_buku":     ("L_buku_tmnp.jpg", "cover", None, (.5, .5)),
    "z_carta":    ("L_carta_alir.jpg", "cover", None, (.5, .5)),
    "z_akhbar":   ("L_storyboard.jpg", "cover", (228, 305, 868, 505), (.5, .5)),
}


def gred(im):
    im = ImageEnhance.Contrast(im).enhance(1.08)
    im = ImageEnhance.Color(im).enhance(1.06)
    r, g, b = im.split()
    r = r.point(lambda v: min(255, int(v * 1.03 + 2)))
    b = b.point(lambda v: int(v * 0.96))
    return Image.merge("RGB", (r, g, b))


def tajam(im):
    return im.filter(ImageFilter.UnsharpMask(radius=1.6, percent=60, threshold=2))


for nama, (f, mod, kotak, fokus) in F.items():
    im = ImageOps.exif_transpose(Image.open(os.path.join(SRC, f))).convert("RGB")
    if kotak:
        im = im.crop(kotak)
    if mod == "cover":
        out = ImageOps.fit(im, (W, H), Image.LANCZOS, centering=fokus)
        tajam(gred(out)).save(os.path.join(OUT, nama + ".jpg"), quality=90)
    else:
        bg = ImageOps.fit(im, (W, H)).filter(ImageFilter.GaussianBlur(36))
        ImageEnhance.Brightness(bg).enhance(0.40).save(os.path.join(OUT, nama + "_bg.jpg"), quality=85)
        s = min(1700 / im.width, 980 / im.height)
        fg = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
        tajam(gred(fg)).save(os.path.join(OUT, nama + ".jpg"), quality=92)
print("Siap:", len(F), "aset")
