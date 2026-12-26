"""Bilgi Atlası'nın haritasını hesaplar: kabartma görseli, eş yükselti çizgileri, bölge sınırları, tepeler ve okuma rotaları.

  python3 kaynak/atlas/kabartma.py        numpy ve Pillow ister (pip install numpy pillow); --veri görselleri yeniden çizmez, --ad yalnız adları yeniden yerleştirir

Ne zaman: yeni rehber, deney, araç ya da yazı eklenince; veri/atlas.json içinde bölge yeri değişince. Ardından kaynak/evren/uret.py.
Her tepe gerçek bir içeriktir, yüksekliği sayfadaki kelime sayısından gelir. Kabartma bu yükseklik alanının kuzeybatıdan
aydınlatılmış halidir (hillshade); fotoğraf ya da yapay zekâ üretimi görsel değildir. Aynı içerik hep aynı haritayı verir.
Fotoğrafı olmayan araç ve deneylerin kapağı da haritanın o tepedeki yakın çekimidir (pafta-*.webp).
Çıktı: academy/img/atlas/*.webp ve kaynak/evren/veri/atlas-harita.json (elle değiştirmeyin)."""
import json, math, os, random, sys
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw
BURASI = os.path.dirname(os.path.abspath(__file__)); EVREN = os.path.join(os.path.dirname(BURASI), "evren")
sys.path.insert(0, EVREN)
import atlas_veri as V

W, H = 3200, 1800                 # harita birimi
G, Y = (1200, 675) if "--taslak" in sys.argv else (2400, 1350)  # kabartma görselinin boyu; taslak hızlı deneme içindir
O = W / G                         # görsel pikseli kaç birim
KARE = 200                        # koordinat karesi: A-P sütun, 1-9 satır
ARA = .052                        # eş yükselti aralığı
SES = np.random.default_rng(1907)

# ---------------------------------------------------------------- Gürültü (türeviyle birlikte)
_P = np.concatenate([SES.permutation(256)] * 3); _A = SES.uniform(0, math.tau, 256)
def gurultu(x, y):
    xi, yi = np.floor(x).astype(int), np.floor(y).astype(int); xf, yf = x - xi, y - yi; xi &= 255; yi &= 255
    u, v = xf ** 3 * (xf * (xf * 6 - 15) + 10), yf ** 3 * (yf * (yf * 6 - 15) + 10)
    def g(i, j):
        a = _A[_P[_P[xi + i] + yi + j]]; return np.cos(a) * (xf - i) + np.sin(a) * (yf - j)
    a, b, c, d = g(0, 0), g(1, 0), g(0, 1), g(1, 1)
    return (a + u * (b - a)) * (1 - v) + (c + u * (d - c)) * v
def kat(x, y, n):
    s, g = 0, 1
    for _ in range(n): s = s + g * gurultu(x, y); x, y, g = x * 2.03 + 11.3, y * 2.03 + 7.1, g * .5
    return s
def sirt(x, y, n):
    """Aşınmış dağ sırtları: eğimin büyüdüğü yerde ince ayrıntı azalır."""
    s = np.zeros_like(x); g = 1; dx = np.zeros_like(x); dy = np.zeros_like(x); e = .02; onceki = 1
    for _ in range(n):
        f = lambda p, q: (1 - np.abs(gurultu(p, q)) * 1.75)
        h = f(x, y); dx = dx + (f(x + e, y) - h) / e * g; dy = dy + (f(x, y + e) - h) / e * g
        h = h * h
        s = s + g * h * onceki / (1 + .16 * (dx * dx + dy * dy)); onceki = np.clip(h, .25, 1)
        x, y = .8 * x * 2.06 - .6 * y * 2.06 + 3.1, .6 * x * 2.06 + .8 * y * 2.06 + 5.7; g *= .5
    return s

# ---------------------------------------------------------------- Tepelerin yeri
def yerlestir(b, L):
    """Uzun içerik içeride, kısa içerik kıyıda; bölge adının altı boş kalır."""
    r = random.Random(b["id"]); (mx, my), (rx, ry), (ex, ey) = b["merkez"], b["yaricap"], b["etiket"]
    n = len(L); P = [None] * n
    for s, i in enumerate(sorted(range(n), key=lambda i: -L[i]["kelime"])):
        a = s * 2.39996 + r.random() * .6; q = .5 + .36 * math.sqrt((s + .5) / n); P[i] = [mx + math.cos(a) * rx * q, my + math.sin(a) * ry * q]
    ara = 1.22 * math.sqrt(rx * ry * 3.14 / max(n, 7))
    for _ in range(300):
        for i, p in enumerate(P):
            dx = dy = 0
            for j, o in enumerate(P):
                if i != j:
                    ux, uy = p[0] - o[0], (p[1] - o[1]) * 1.2; d = math.hypot(ux, uy) or 1
                    if d < ara: f = (ara - d) / ara * 9; dx += ux / d * f; dy += uy / d * f
            ux, uy = (p[0] - ex) / 262, (p[1] - ey) / 128; d = math.hypot(ux, uy) or .01
            if d < 1: dx += ux / d * (1 - d) * 40; dy += uy / d * (1 - d) * 40
            ux, uy = (p[0] - mx) / rx, (p[1] - my) / ry; d = math.hypot(ux, uy)
            if d > .84: dx -= ux / d * (d - .84) * 120; dy -= uy / d * (d - .84) * 120
            p[0] += dx; p[1] += dy
    return [(round(x), round(y)) for x, y in P]

# ---------------------------------------------------------------- Çizgi çıkarma
def cizgiler(Z, d, adim):
    ny, nx = Z.shape; K = (Z > d); k4 = K[:-1, :-1] * 1 + K[:-1, 1:] * 2 + K[1:, 1:] * 4 + K[1:, :-1] * 8; son = {}
    def ara(i0, j0, i1, j1):
        a, b = Z[j0, i0], Z[j1, i1]; t = (d - a) / (b - a); return (round(float(i0 + (i1 - i0) * t) * adim, 2), round(float(j0 + (j1 - j0) * t) * adim, 2))
    T = {1: "uo", 2: "su", 3: "so", 4: "as", 5: "uoas", 6: "au", 7: "ao", 8: "oa", 9: "ua", 10: "suoa", 11: "sa", 12: "os", 13: "us", 14: "ou"}
    for j, i in zip(*np.nonzero((k4 > 0) & (k4 < 15))):
        N = {"u": (i, j, i + 1, j), "s": (i + 1, j, i + 1, j + 1), "a": (i, j + 1, i + 1, j + 1), "o": (i, j, i, j + 1)}; t = T[int(k4[j, i])]
        for q in range(0, len(t), 2): son[ara(*N[t[q]])] = ara(*N[t[q + 1]])
    L = []; gelen = set(son.values())
    for bas in [p for p in son if p not in gelen] + list(son):
        if bas not in son: continue
        c = [bas]
        while c[-1] in son: c.append(son.pop(c[-1]))
        L.append(c)
    return L

def seyrelt(c, tol):
    if len(c) < 3: return c
    kal = {0, len(c) - 1}; y = [(0, len(c) - 1)]
    if c[0] == c[-1]: m = max(range(len(c)), key=lambda i: math.dist(c[i], c[0])); kal.add(m); y = [(0, m), (m, len(c) - 1)]
    while y:
        a, b = y.pop(); (x0, y0), (x1, y1) = c[a], c[b]; L = math.hypot(x1 - x0, y1 - y0) or 1e-9; em, im = 0, -1
        for i in range(a + 1, b):
            e = abs((x1 - x0) * (y0 - c[i][1]) - (x0 - c[i][0]) * (y1 - y0)) / L
            if e > em: em, im = e, i
        if em > tol: kal.add(im); y += [(a, im), (im, b)]
    return [c[i] for i in sorted(kal)]

def yol(c, tol, kapali=False):
    q = [(round(x), round(y)) for x, y in seyrelt(c, tol)]; s = f"M{q[0][0]} {q[0][1]}l"; o = q[0]; ilk = True
    for p in q[1:]:
        dx, dy = p[0] - o[0], p[1] - o[1]
        if dx == dy == 0: continue
        s += ("" if ilk or dx < 0 else " ") + str(dx) + ("" if dy < 0 else " ") + str(dy); o = p; ilk = False
    return "" if ilk else s + ("z" if kapali else "")

def boya(t, renk):
    x = [r[0] for r in renk]; return np.stack([np.interp(t, x, [int(r[1][i:i + 2], 16) for r in renk]) for i in (1, 3, 5)], -1)
def bulanik(a, r):
    """Üç kutu ortalaması, Gauss bulanıklığına yakındır."""
    n = max(1, round(r))
    for e in (0, 1) * 3:
        p = np.pad(a, [(n + 1, n) if e == k else (0, 0) for k in (0, 1)], mode="edge").cumsum(e)
        a = (p[2 * n + 1:] - p[:-2 * n - 1] if e == 0 else p[:, 2 * n + 1:] - p[:, :-2 * n - 1]) / (2 * n + 1)
    return a

def engel(B): return [(b["etiket"][0] - len(b["tr"]) * 24, b["etiket"][1] - 110, b["etiket"][0] + len(b["tr"]) * 24, b["etiket"][1] + 108) for b in B]   # bölge adının kapladığı yer

def yalniz_ad():
    """--ad: araziye dokunmadan tepe adlarını yeniden yerleştirir."""
    d = os.path.join(EVREN, "veri", "atlas-harita.json"); H = json.load(open(d, encoding="utf-8")); T = []
    for i in V.icerikler(hepsi=True):
        if i["yol"] in H["tepeler"]: T.append({**i, "x": H["tepeler"][i["yol"]]["x"], "y": H["tepeler"][i["yol"]]["y"]})
    adlandir(T, engel(V.bolgeler()), 32)
    for t in T:
        h = H["tepeler"][t["yol"]]; h.pop("yazi", None)
        if "yazi" in t: h["yazi"] = t["yazi"]
    json.dump(H, open(d, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    print("adı yazılamayan:", [t["harita"] for t in T if "yazi" not in t])

def adlandir(tepeler, engeller, punto):
    dolu = list(engeller) + [(t["x"] - 14, t["y"] - 18, t["x"] + 14, t["y"] + 12) for t in tepeler]
    rota = {a for y in V.rotalar() for a in y}   # rotadaki içerik adını önce alır
    for t in sorted(tepeler, key=lambda t: (t["yol"] not in rota, -t["kelime"])):
        g = len(t["harita"]) * punto * .44 + 6; x, y = t["x"], t["y"]
        for ax, ay, h in ((x + 21, y + 9, "start"), (x - 21, y + 9, "end"), (x, y - 27, "middle"), (x, y + 40, "middle"), (x + 18, y - 15, "start"), (x + 18, y + 33, "start"), (x - 18, y - 15, "end"), (x - 18, y + 33, "end"), (x - 30, y - 34, "middle"), (x + 30, y - 34, "middle"), (x - 34, y + 46, "middle")):
            x0 = ax if h == "start" else ax - g if h == "end" else ax - g / 2; k = (x0 - 3, ay - punto * .74, x0 + g + 3, ay + punto * .26)
            if any(k[0] < d[2] and k[2] > d[0] and k[1] < d[3] and k[3] > d[1] for d in dolu): continue
            dolu.append(k); t["yazi"] = [ax, ay, h]; break

def arazi(X, YY, B, T, o):
    """Verilen noktalarda yükseklik alanı. o: bir pikselin kaç birim olduğu."""
    wx = X + 95 * kat(X / 430, YY / 430, 4); wy = YY + 95 * kat(X / 430 + 40, YY / 430 + 40, 4)
    # Bölgeler: kıvrılmış uzaklığa göre en yakın merkez
    D = np.stack([np.hypot((wx - b["merkez"][0]) / b["yaricap"][0], (wy - b["merkez"][1]) / b["yaricap"][1]) for b in B])
    S = np.sort(D, 0); sinir = S[1] - S[0]
    kara = 1.24 - S[0] + .3 * np.exp(-sinir * 3) + .1 * kat(X / 120, YY / 120, 4)      # 0'ın üstü kara
    m = np.clip(kara / .42, 0, 1); m = m * m * (3 - 2 * m)
    # Bölge adının altında alçak bir ova
    ova = np.ones_like(X); ox, oy = X + 70 * kat(X / 170 + 5, YY / 170, 3), YY + 70 * kat(X / 170, YY / 170 + 9, 3)
    for b in B: ova *= 1 - .84 * np.exp(-(((ox - b["etiket"][0]) / 235) ** 2 + ((oy - b["etiket"][1]) / 150) ** 2) ** 1.5)
    tepe = np.zeros_like(X)
    for t in T: s = 62 + 26 * t["agirlik"]; tepe += (.34 + .5 * t["agirlik"]) * np.exp(-((X - t["x"]) ** 2 + (YY - t["y"]) ** 2) / (s * s * 1.6))
    dag = sirt(wx / 330 + 2, wy / 330 + 2, 8)
    Z = m * (.1 + (.42 * dag * (.35 + .65 * np.clip(tepe * 1.6, 0, 1)) + .3 * tepe) * ova * np.clip(sinir * 2.6 + .4, 0, 1)) + np.minimum(kara, 0) * .25
    ao = np.clip((Z - bulanik(Z, 21 / o)) * 5.5, -1, 1); gy, gx = np.gradient((Z - .55 * bulanik(Z, 60 / o)) * 190 / o)
    return D, S, kara, ova, Z, ao, gx, gy

def renk(A, isik):
    _, _, kara, ova, Z, ao, gx, gy = A; lx, ly, lz = isik
    i = np.clip((-gx * lx - gy * ly + lz) / np.sqrt(gx * gx + gy * gy + 1), 0, 1); kiyi = np.clip(kara * 26, 0, 1)[..., None]
    t = np.clip(.04 + .74 * i ** 1.45 * (.36 + .64 * ova) + .17 * ao * ova + .15 * Z, 0, 1)
    kr = boya(t, [(0, "#14040A"), (.26, "#2C0C14"), (.46, "#4C2126"), (.66, "#82513F"), (.84, "#B98F62"), (1, "#EDD9B6")])
    # Deniz saydamdır: sayfanın kendi bordosu görünür. Kıyının dibinde yalnızca koyuluk var.
    golge = np.clip(1 + kara * 2.6, 0, 1)[..., None] ** 1.6 * .5; al = kiyi + (1 - kiyi) * golge; kr = kr * kiyi + np.array([14, 3, 7]) * (1 - kiyi)
    return Image.fromarray(np.concatenate([np.clip(kr, 0, 255), al * 255], -1).astype("uint8"), "RGBA")
KUZEYBATI, KUZEYDOGU = (-.62, -.56, .55), (.66, -.5, .55)

def pafta(a):
    """Fotoğrafı olmayan içeriğin kapağı: haritanın o tepedeki yakın çekimi."""
    B, T, t = a; w, h, o = 720, 480, .62; x0 = min(W - w * o - 20, max(1100, t["x"] - w * o * .5)); y0 = min(H - h * o, max(0, t["y"] - h * o * .52))
    X, YY = np.meshgrid(x0 + np.arange(w) * o, y0 + np.arange(h) * o); A = arazi(X, YY, B, T, o); im = Image.new("RGBA", (w, h), "#21080D"); im.alpha_composite(renk(A, KUZEYBATI))
    c = Image.new("RGBA", (w * 2, h * 2)); k = ImageDraw.Draw(c); z = bulanik(A[4], 4 / o)
    for n in range(1, int(z.max() / ARA * 2) + 1):
        for l in cizgiler(z, n * ARA / 2 + .03, 2):
            if len(l) > 20: k.line(l, fill=(241, 229, 216, 120) if n % 4 == 0 else (226, 192, 138, 74), width=3 if n % 4 == 0 else 2, joint="curve")
    for l in cizgiler(A[2], 0, 2): k.line(l, fill=(217, 183, 126, 255), width=5, joint="curve")
    im.alpha_composite(c.resize((w, h), Image.LANCZOS)); im.convert("RGB").save(os.path.join(V.AKOK, "img/atlas", "pafta-" + t["yol"].split("/")[-1] + ".webp"), quality=76, method=6)
    return t["yol"], round((t["x"] - x0) / (w * o) * 100, 1), round((t["y"] - y0) / (h * o) * 100, 1)

def main():
    B, L = V.bolgeler(), V.icerikler(hepsi=True); T = []
    for n, b in enumerate(B):
        U = [i for i in L if i["bolge"] == b["id"]]
        for i, (x, y) in zip(U, yerlestir(b, U)): T.append({**i, "x": x, "y": y, "r": n})
    X, YY = np.meshgrid(np.arange(G) * O, np.arange(Y) * O); A = arazi(X, YY, B, T, O); D, S, kara, _, Z = A[:5]; R = D.argmin(0)
    os.makedirs(os.path.join(V.AKOK, "img/atlas"), exist_ok=True)
    for ad, isik in {} if "--veri" in sys.argv else {"kabartma": KUZEYBATI, "kabartma-dogu": KUZEYDOGU}.items():   # ikinci ışık, imleç hareket edince araya girer
        im = renk(A, isik)
        im.save(os.path.join(V.AKOK, f"img/atlas/{ad}.webp"), quality=80, method=6)
        im.resize((1200, 675), Image.LANCZOS).save(os.path.join(V.AKOK, f"img/atlas/{ad}-k.webp"), quality=78, method=6)
    if not {"--taslak", "--veri"} & set(sys.argv):
        with Pool() as h: h.map(pafta, [(B, T, t) for t in T if t["bolge"] in ("deney", "arac")])
    # ---- Çizgiler
    q = round(5 / O); z = bulanik(Z, 4 / O)[::q, ::q]; r = R[::q, ::q]; a = O * q; C = {b["id"]: {"i": "", "a": ""} for b in B}; ids = [b["id"] for b in B]
    for n in range(1, int(z.max() / ARA) + 1):
        for c in cizgiler(z, n * ARA + .03, a):
            if len(c) < 12: continue
            e = [r[min(r.shape[0] - 1, round(y / a)), min(r.shape[1] - 1, round(x / a))] for x, y in c]; b0 = 0
            for i in range(1, len(c) + 1):
                if i == len(c) or e[i] != e[b0]:
                    if i - b0 > 3: C[ids[e[b0]]]["a" if n % 4 == 0 else "i"] += yol(c[b0:i + 1], 1.5)
                    b0 = i
    kk = kara[::q, ::q]; kiyi_ = [c for c in cizgiler(kk, 0, a) if len(c) > 60]
    derin = ["".join(yol(c, 3) for c in cizgiler(bulanik(kara, (9 + 8 * n) / O)[::q, ::q], -d, a) if len(c) > 60) for n, d in enumerate((.09, .2, .34))]
    yuzey, sin = {}, ""
    for n, b in enumerate(ids):
        alt = np.min(np.delete(D, n, 0), 0) - D[n]; alan = np.minimum(alt, kara)[::q, ::q]; hal = [c for c in cizgiler(alan, 0, a) if len(c) > 60]
        yuzey[b] = "".join(yol(c, 2.4, True) for c in hal)
        for k in range(n):   # iki bölgenin ortak sınırı bir kez çizilir
            for c in cizgiler((D[k] - D[n])[::q, ::q], 0, a):
                p = []
                for x, y in c + [(-99, -99)]:
                    i, j = min(r.shape[1] - 1, max(0, round(x / a))), min(r.shape[0] - 1, max(0, round(y / a)))
                    if x > -99 and kk[j, i] > 0 and S[0][::q, ::q][j, i] >= min(D[k][::q, ::q][j, i], D[n][::q, ::q][j, i]) - .012: p.append((x, y))
                    else:
                        if len(p) > 6: sin += yol(p, 1.4)
                        p = []
    # ---- Adlar, rotalar, koordinatlar
    adlandir(T, engel(B), 32)
    nokta = {t["yol"]: t for t in T}; rota = []
    for y in V.rotalar():
        P = [(nokta[a]["x"], nokta[a]["y"]) for a in y if a in nokta]; s = f"M{P[0][0]} {P[0][1]}"
        for (x0, y0), (x1, y1) in zip(P, P[1:]):
            def uzak(k):   # rota bölge adının üstünden geçmesin
                qx, qy = (x0 + x1) / 2 - (y1 - y0) * k, (y0 + y1) / 2 + (x1 - x0) * k
                return min(math.hypot(((1 - u) ** 2 * x0 + 2 * u * (1 - u) * qx + u * u * x1 - b["etiket"][0]) / 230, ((1 - u) ** 2 * y0 + 2 * u * (1 - u) * qy + u * u * y1 - b["etiket"][1]) / 105) for b in B for u in (i / 16 for i in range(17))) - abs(k) * 1.1
            k = max((i / 20 for i in range(-10, 11) if abs(i) > 1), key=uzak)
            s += f"Q{round((x0 + x1) / 2 - (y1 - y0) * k)} {round((y0 + y1) / 2 + (x1 - x0) * k)} {x1} {y1}"
        rota.append(s)
    cikti = {"aciklama": "kaynak/atlas/kabartma.py üretir, elle değiştirmeyin.", "tepeler": {t["yol"]: {"x": t["x"], "y": t["y"], "kare": "ABCDEFGHIJKLMNOP"[int(t["x"] // KARE)] + str(int(t["y"] // KARE) + 1), **({"yazi": t["yazi"]} if "yazi" in t else {})} for t in T},
             "yukselti": C, "kiyi": "".join(yol(c, 1.8, True) for c in kiyi_), "derin": derin, "sinir": sin, "yuzey": yuzey, "rota": rota}
    json.dump(cikti, open(os.path.join(EVREN, "veri", "atlas-harita.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    print(len(T), "tepe;", {k: len(json.dumps(v)) // 1024 for k, v in cikti.items()}, "KB; adı yazılamayan:", [t["harita"] for t in T if "yazi" not in t])

if __name__ == "__main__": yalniz_ad() if "--ad" in sys.argv else main()
