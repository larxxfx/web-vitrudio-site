"""Pişen veriyi siteye konacak küçük dosyalara çevirir. paketle.py KAYNAK BINA_KLASORU CIKTI
kampus.glb + ince.glb (yalnız büyük ekran), isik/zemin/agac webp (-k: telefon), desen.webp, yerler.json"""
import sys, os, json, struct, gzip, math
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as nd
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
K, B, C = sys.argv[1:4]; os.makedirs(C, exist_ok=True); D = np.load(f"{B}/bina.npz"); J = json.load(open(f"{B}/bina.json")); AG = json.load(open(f"{K}/agac/agac.json"))
def yup(v): return np.stack([v[:, 0], v[:, 2], -v[:, 1]], 1)                      # Blender Z yukarı -> glTF Y yukarı

def ucgenler(k):
    ls, li = D[f"{k}_ls"], D[f"{k}_li"]; bas = np.r_[0, np.cumsum(ls)[:-1]]; T, Y = [], []
    for n in np.unique(ls):
        i = np.where(ls == n)[0]; b = bas[i]
        for j in range(1, n - 1): T.append(np.stack([b, b + j, b + j + 1], 1)); Y.append(i)
    return np.vstack(T), np.concatenate(Y)                                        # köşe (loop) numaraları, yüz numarası

parca = []                                                                        # (konum, uv0, uv1, renk, bina, bilesen boyu)
for k in ("lm", "vc"):
    T, Y = ucgenler(k); li = D[f"{k}_li"]; v = D[f"{k}_v"]; g = coo_matrix((np.ones(len(T) * 2), (np.r_[li[T[:, 0]], li[T[:, 1]]], np.r_[li[T[:, 1]], li[T[:, 2]]])), shape=(len(v),) * 2); _, et = connected_components(g, directed=False)
    n = et.max() + 1; lo, hi = np.full((n, 3), 1e9), np.full((n, 3), -1e9); np.minimum.at(lo, et, v); np.maximum.at(hi, et, v); boy = np.linalg.norm(hi - lo, axis=1)[et]
    P = v[li[T]].reshape(-1, 3); uv = D[f"{k}_uv"][T].reshape(-1, 2); kn = np.repeat(D[f"{k}_kn"][Y], 3)
    u1 = D["lm_uv1"][T].reshape(-1, 2) if k == "lm" else np.zeros((len(P), 2)); r = np.ones((len(P), 3)) if k == "lm" else D["vc_renk"][T].reshape(-1, 3)
    parca.append((P, uv, u1, r, kn + (4 if k == "lm" else 0), np.repeat(D[f"{k}_bid"][Y], 3), np.repeat(boy[li[T[:, 0]]], 3)))
P, U0, U1, R, KN, BI, BO = (np.concatenate(x) for x in zip(*parca))
f = P.reshape(-1, 3, 3); alan = np.linalg.norm(np.cross(f[:, 1] - f[:, 0], f[:, 2] - f[:, 0]), axis=1); sag = np.repeat(alan > 1e-5, 3)
ince = BO < 1.25

def glb(yol, secim):
    """KHR_mesh_quantization ile standart GLB: konum u16, uv u16, renk u8 (alfa = desen kanalı)."""
    ik, bv, ac, ms, nd_ = [], [], [], [], []; of = 0
    def ekle(a, hedef):
        nonlocal of; b = a.tobytes(); b += b"\0" * (-len(b) % 4); bv.append({"buffer": 0, "byteOffset": of, "byteLength": len(b), "target": hedef}); ik.append(b); of += len(b); return len(bv) - 1
    tri = 0
    for b, ad in enumerate(J["adlar"]):
        s = secim & sag & (BI == b)
        if not s.any(): continue
        p = yup(P[s]); lo, hi = p.min(0), p.max(0); sc = float((hi - lo).max()); q = np.round((p - lo) / sc * 65535).astype("<u2"); u = U0[s]
        u = u - np.floor(u.min(0)); um = float(max(u.max(), 1)); q0 = np.round(np.clip(u / um, 0, 1) * 65535).astype("<u2"); q1 = np.round(np.clip(U1[s], 0, 1) * 65535).astype("<u2"); c = np.round(np.clip(np.c_[R[s], KN[s] * 32 / 255.], 0, 1) * 255).astype("u1"); c[:, :3] = (c[:, :3] + 2) // 4 * 4 - (c[:, :3] > 253)
        q0[KN[s] % 4 == 0] = 0
        ham = np.concatenate([q, np.zeros((len(q), 1), "<u2"), q0, q1, c.view("<u2")], 1); tek, ix = np.unique(ham, axis=0, return_inverse=True); ix = ix.ravel()
        ilk = np.full(len(tek), 1 << 30); np.minimum.at(ilk, ix, np.arange(len(ix))); sira = np.argsort(ilk); ters = np.empty_like(sira); ters[sira] = np.arange(len(sira)); tek = tek[sira]; ix = ters[ix]; tri += len(ix) // 3; n = len(tek)
        a = []
        for d, tip, ct, nr, x in ((tek[:, :4].copy(), "VEC3", 5123, True, 1), (tek[:, 4:6].copy(), "VEC2", 5123, True, 0), (tek[:, 6:8].copy(), "VEC2", 5123, True, 0), (tek[:, 8:10].copy().view("u1"), "VEC4", 5121, True, 0)):
            i = ekle(d, 34962); e = {"bufferView": i, "componentType": ct, "normalized": nr, "count": n, "type": tip}
            if x: bv[i]["byteStride"] = 8; e["min"], e["max"] = d[:, :3].min(0).tolist(), d[:, :3].max(0).tolist()
            ac.append(e); a.append(len(ac) - 1)
        buyuk = n > 65535; i = ekle(ix.astype("<u4" if buyuk else "<u2"), 34963); ac.append({"bufferView": i, "componentType": 5125 if buyuk else 5123, "count": len(ix), "type": "SCALAR"})
        ms.append({"name": ad, "primitives": [{"attributes": {"POSITION": a[0], "TEXCOORD_0": a[1], "TEXCOORD_1": a[2], "COLOR_0": a[3]}, "indices": len(ac) - 1, "material": 0}]}); nd_.append({"name": ad, "mesh": len(ms) - 1, "translation": lo.tolist(), "scale": [sc] * 3, "extras": {"uvOlcek": um}})
    j = {"asset": {"version": "2.0", "generator": "VITRUDIO kampus paketle.py"}, "extensionsUsed": ["KHR_mesh_quantization", "KHR_materials_unlit"], "extensionsRequired": ["KHR_mesh_quantization"], "scene": 0, "scenes": [{"nodes": list(range(len(nd_)))}], "nodes": nd_, "meshes": ms, "materials": [{"name": "kampus", "extensions": {"KHR_materials_unlit": {}}}], "accessors": ac, "bufferViews": bv, "buffers": [{"byteLength": of}]}
    js = json.dumps(j, separators=(",", ":")).encode(); js += b" " * (-len(js) % 4); g = b"".join(ik); o = struct.pack("<III", 0x46546C67, 2, 28 + len(js) + len(g)) + struct.pack("<II", len(js), 0x4E4F534A) + js + struct.pack("<II", len(g), 0x004E4942) + g
    open(yol, "wb").write(o)
    # .bin: aynı GLB, gzip daha iyi sıkıştırsın diye fark alınıp bayt düzlemlerine ayrılmış (kampus3b.js geri çevirir)
    fg = bytearray(g); tipn = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4}
    for e in ac:
        v = bv[e["bufferView"]]; bt = {5121: 1, 5123: 2, 5125: 4}[e["componentType"]]; st = v.get("byteStride", tipn[e["type"]] * bt); k = st // bt; m = e["count"]; d = np.frombuffer(g, f"<u{bt}", m * k, v["byteOffset"]).reshape(m, k); f = d.copy(); f[1:] = d[1:] - d[:-1]
        if bt > 1: h = f.astype(f"<i{bt}"); f = ((h << 1) ^ (h >> (bt * 8 - 1))).astype(f"<u{bt}")
        fg[v["byteOffset"]:v["byteOffset"] + m * st] = np.ascontiguousarray(f).view("u1").reshape(m, st).T.tobytes()
    z = gzip.compress(o[:len(o) - len(g)] + bytes(fg), 9); open(yol[:-4] + ".bin", "wb").write(z); print(os.path.basename(yol), "ucgen", tri, "ham KB", len(o) // 1024, "gz KB", len(z) // 1024); return tri

tr = {"ana": glb(f"{C}/kampus.glb", ~ince), "ince": glb(f"{C}/ince.glb", ince)}
# --- ışık, zemin (lut.npy varsa eski pozlamayla çekilmiş dokular ana görüntünün görünümüne çevrilir)
LUT = np.load(f"{K}/lut.npy") if os.path.exists(f"{K}/lut.npy") else None
def cevir(im):
    if LUT is None: return im
    m = im.mode; a = np.asarray(im.convert("RGBA")).astype("f4") / 255; q = (a[..., :3] ** (1 / 1.6) * (len(LUT) - 1)).reshape(-1, 3).T; o = np.stack([nd.map_coordinates(LUT[..., i], q, order=1) for i in range(3)], 1).reshape(a.shape[:2] + (3,)); return Image.fromarray((np.dstack([np.clip(o, 0, 1), a[..., 3]]) * 255).round().astype("u1")).convert(m)
im = cevir(Image.open(f"{B}/isik.png").convert("RGB")); im.save(f"{C}/isik.webp", quality=86, method=6); im.resize((1024, 1024), Image.LANCZOS).save(f"{C}/isik-k.webp", quality=82, method=6)
z = cevir(Image.open(f"{K}/zemin.png").convert("RGBA")); a = np.asarray(z).astype(float); a[..., :3] = a[..., :3]; Z = np.array([0x21, 8, 13]); w = a[..., 3:] / 255; a = a[..., :3] * w + Z * (1 - w)
yy, xx = np.mgrid[-1:1:a.shape[0] * 1j, -1:1:a.shape[1] * 1j]; e = np.clip((1 - np.hypot(xx, yy)) / .16, 0, 1)[..., None]; e = e * e * (3 - 2 * e); a = a * e + Z * (1 - e); z = Image.fromarray(a.round().astype("u1")); z.save(f"{C}/zemin.webp", quality=84, method=6); z.resize((1024, 1024), Image.LANCZOS).save(f"{C}/zemin-k.webp", quality=80, method=6)
# --- ağaç kartları tek levhada
W, y = 1664, 0; TUR = [("agac_bordo_0", 208, 208), ("agac_bordo_2", 208, 208), ("agac_bordo_4", 208, 208), ("agac_sonbahar", 208, 208), ("selvi_0", 104, 208), ("cali_koyu", 104, 104), ("cali_bordo", 104, 104)]; H = 208 * 9 + 104; L = Image.new("RGBA", (W, H)); tur = {}; x = 0
for ad, w, h in TUR:
    n = AG[ad]["n"]
    if x and (x >= W or h != son): y += son; x = 0
    tur[ad] = {**{k: round(AG[ad][k], 3) for k in ("w", "h", "orta", "r", "yuk")}, "n": n, "x": x / W, "y": y / H, "tw": w / W, "th": h / H, "sat": W // w}
    for i in range(n):
        if x + w > W: x = 0; y += h
        L.paste(cevir(Image.open(f"{K}/agac/{ad}-{i:02d}.png").convert("RGBA")), (x, y)); x += w
    son = h
a = np.asarray(L).astype(float); al = a[..., 3:] / 255; dol = a[..., :3] * al; s = al.copy()                    # saydam yerlere komşu yaprak rengi: kenarda koyu çizgi kalmasın
for sg in (2, 6, 20): q = nd.gaussian_filter(dol, (sg, sg, 0)); t = nd.gaussian_filter(al, (sg, sg, 0)); d = np.where(s < .02, q / np.maximum(t, 1e-4), a[..., :3]); a[..., :3] = np.where(s < .02, d, a[..., :3]); s = np.maximum(s, np.where(t > .01, 1, 0))
L = Image.fromarray(np.dstack([np.clip(a[..., :3], 0, 255), a[..., 3]]).round().astype("u1")); L.save(f"{C}/agac.webp", quality=80, alpha_quality=80, method=6, exact=True); L.resize((W // 2, H // 2), Image.LANCZOS).save(f"{C}/agac-k.webp", quality=78, alpha_quality=80, method=6, exact=True)
# --- desen: R kesme taş (3,8×3,36 m), G arduvaz (2,88×1,92 m), B grenli yüzey (2 m); orta gri = değişiklik yok
N = 512; rg = np.random.default_rng(4)
def gur(us):
    f = np.fft.fftfreq(N)[:, None] ** 2 + np.fft.fftfreq(N)[None] ** 2; f[0, 0] = 1; g = np.fft.ifft2(np.fft.fft2(rg.normal(size=(N, N))) * f ** (-us / 2)).real; return (g - g.mean()) / g.std()
def tugla(nx, ny, der, ton):
    yy, xx = np.mgrid[0:N, 0:N] / N; r = np.floor(yy * ny).astype(int); xs = xx * nx + .5 * (r % 2); c = np.floor(xs).astype(int) % nx; t = rg.normal(0, ton, (ny, nx))[r % ny, c]; dx = np.minimum(xs % 1, 1 - xs % 1) / nx; dy = np.minimum((yy * ny) % 1, 1 - (yy * ny) % 1) / ny; return t, np.minimum(dx, dy * ny / nx * nx / ny)
t, d = tugla(4, 8, 0, .075); tas = 1 + t + .05 * gur(1.6) + .035 * gur(.6); tas *= 1 - .5 * np.exp(-(d * N / 1.5) ** 2); tas += .10 * np.exp(-((d * N - 3.4) / 1.6) ** 2)
t, d = tugla(8, 8, 0, .13); cat = 1 + t + .05 * gur(1); yy = (np.mgrid[0:N, 0:N][0] / N * 8) % 1; cat *= 1 - .55 * np.exp(-(d * N / 1.2) ** 2); cat *= .9 + .2 * yy
gr = 1 + .075 * gur(1.2) + .05 * gur(.3)
Image.fromarray(np.dstack([np.clip(x / x.mean() * .5, 0, 1) * 255 for x in (tas, cat, gr)]).round().astype("u1")).save(f"{C}/desen.webp", quality=82, method=6)
# --- cam ve arma
T, Y = ucgenler("cam"); CAM = yup(D["cam_v"][D["cam_li"][T]].reshape(-1, 3)).round(2).ravel().tolist(); T, Y = ucgenler("logo"); LOGO = {"p": yup(D["logo_v"][D["logo_li"][T]].reshape(-1, 3)).round(3).ravel().tolist(), "u": D["logo_uv"][T].reshape(-1).round(3).tolist()}
g = Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "logo-altin.png")).convert("RGBA").resize((128, 122), Image.LANCZOS); g.save(f"{C}/logo.webp", quality=85)
# --- yerleşim
ESLE = {"agac_bordo_1": ("agac_bordo_0", .84), "agac_bordo_3": ("agac_bordo_4", .88), "selvi_1": ("selvi_0", .82), "selvi_2": ("selvi_0", .93)}; sr = {k: i for i, k in enumerate(tur)}; ek = []
for ad, x, yb, o, g in J["agac"]:
    if ad.startswith("agac") and math.hypot(x, yb) > 117: continue
    m, f_ = ESLE.get(ad, (ad, 1))
    if ad.startswith("cali"):                                                    # cam galerinin içindekiler taş kaidenin üstünde
        bx, by, ba, bL, bD = J["bina"]["cam_galeri"]; t = math.radians(-ba); dx, dy = x - bx, yb - by; ic = abs(dx * math.cos(t) - dy * math.sin(t)) < bL / 2 and abs(dx * math.sin(t) + dy * math.cos(t)) < bD / 2
    else: ic = False
    ek.append([sr[m], round(x, 1), round(-yb, 1), round(o * f_, 2), round(g, 2), 1.3 if ic else 0])
json.dump({"tur": list(tur.values()), "agac": ek, "cit": [[[round(p[0], 1), round(-p[1], 1), round(p[2], 1)] for p in q] for q in J["cit"]], "bina": {k: [round(v[0], 1), round(-v[1], 1), v[2], round(v[3], 1), round(v[4], 1)] for k, v in J["bina"].items()}, "cam": CAM, "logo": LOGO, "ucgen": tr}, open(f"{C}/yerler.json", "w"), separators=(",", ":"))
for x in sorted(os.listdir(C)): print(x, os.path.getsize(f"{C}/{x}") // 1024, "KB")
