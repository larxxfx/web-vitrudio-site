"""Tarayıcısız deneme: sayfanın gölgelendiricilerini aynen alıp yazılım ekran kartında (Mesa) çizer.
dene.py SITE CIKTI.png EN BOY [-k] [-g kenarları erit] [az el uz x y z]"""
import sys, re, json, math, struct
import numpy as np, moderngl
from PIL import Image
C, ck, W, H = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); GOM = "-g" in sys.argv; ek = "-k" if "-k" in sys.argv else ""; q = [float(x) for x in sys.argv[5:] if x not in ("-k", "-g")]; az, el, uz, X, Y, Z = q if q else (.0963, .3132, 311, 1.5, 6, 11)
js = open(__file__.replace("dene.py", "kampus3b.js")).read(); HAVA = re.search(r"const HAVA = `(.*?)`", js, re.S)[1]; J = json.load(open(f"{C}/yerler.json"))
sh = [s.replace("${HAVA}", HAVA).replace("${nt}", str(len(J["tur"]))) for s in re.findall(r"(?:vertexShader|fragmentShader): `(.*?)`", js, re.S)]  # sıra: bina, zemin, ağaç, çit
ON = "#version 300 es\nprecision highp float;precision highp int;\nuniform mat4 modelViewMatrix,projectionMatrix,viewMatrix;uniform vec3 cameraPosition;\n"
c = moderngl.create_context(standalone=True, backend="egl", require=330); SS = 2; f = c.framebuffer([c.renderbuffer((W * SS, H * SS), 4, samples=4)], c.depth_renderbuffer((W * SS, H * SS), samples=4)); g = c.framebuffer([c.texture((W * SS, H * SS), 4)]); f.use(); f.clear(0x21 / 255, 8 / 255, 13 / 255, 1); c.enable(moderngl.DEPTH_TEST)
def pr(i, on="in vec3 position; in vec2 uv;"): return c.program(vertex_shader=ON + on + sh[2 * i], fragment_shader=ON.split("uniform mat4")[0] + sh[2 * i + 1])
def tex(ad, tekrar=False): im = Image.open(f"{C}/{ad}.webp").convert("RGBA").transpose(Image.FLIP_TOP_BOTTOM); t = c.texture(im.size, 4, im.tobytes()); t.build_mipmaps(); t.filter = (moderngl.LINEAR_MIPMAP_LINEAR, moderngl.LINEAR); t.repeat_x = t.repeat_y = tekrar; t.anisotropy = 8; return t
T = {"isik": tex("isik" + ek), "zemin": tex("zemin" + ek), "agac": tex("agac" + ek), "desen": tex("desen", True)}
o = W / H; yat = .2835 if o > 1.45 else .262 if o > 1 else .22 if o > .7 else .165; fy = 1 / (yat / o) if o <= 1.78 else 1 / (.2835 / 1.78); n, u_ = 20, 700
P = np.array([[fy / o, 0, 0, 0], [0, fy, 0, 0], [0, 0, -(u_ + n) / (u_ - n), -2 * u_ * n / (u_ - n)], [0, 0, -1, 0]], "f4"); k = math.cos(el) * uz; E = np.array([X + math.sin(az) * k, Y + math.sin(el) * uz, Z + math.cos(az) * k]); d = E - [X, Y, Z]; d /= np.linalg.norm(d); s = np.cross([0, 1, 0], d); s /= np.linalg.norm(s); up = np.cross(d, s); V = np.eye(4, dtype="f4"); V[:3, :3] = [s, up, d]; V[:3, 3] = -V[:3, :3] @ E
def ver(p, M=np.eye(4), **k):
    for a, b in {"modelViewMatrix": (V @ M).T.astype("f4").tobytes(), "projectionMatrix": P.T.tobytes(), "viewMatrix": V.T.tobytes(), "cameraPosition": E.astype("f4").tobytes(), "sis": struct.pack("ff", max(20, uz - 110), uz + 150), "kenar": struct.pack("4f", 1 / (W * SS), 1 / (H * SS), 0 if GOM else 1, 0), **k}.items():
        if a in p: p[a].write(b) if isinstance(b, bytes) else p[a].__setattr__("value", b)
    for i, (a, t) in enumerate(T.items()):
        if a in p: t.use(i); p[a].value = i
def ciz(p, at, ix=None, inst=None, ni=1):
    ic = [(c.buffer(np.ascontiguousarray(v).tobytes()), fm, a) for a, v, fm in at if a in p] + [(c.buffer(v.tobytes()), fm + "/i", a) for a, v, fm in (inst or []) if a in p]; va = c.vertex_array(p, ic, c.buffer(np.asarray(ix, "u4").tobytes()) if ix is not None else None); va.render(instances=ni)
pb = pr(0); tri = 0
for d_ in ["kampus"] + ([] if ek else ["ince"]):
    b = open(f"{C}/{d_}.glb", "rb").read(); L = struct.unpack("<I", b[12:16])[0]; G = json.loads(b[20:20 + L]); B = b[28 + L:]
    def al(i): a = G["accessors"][i]; v = G["bufferViews"][a["bufferView"]]; dt = {5121: "u1", 5123: "<u2", 5125: "<u4"}[a["componentType"]]; nk = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4}[a["type"]]; w = v.get("byteStride", nk * np.dtype(dt).itemsize) // np.dtype(dt).itemsize; x = np.frombuffer(B, dt, a["count"] * w, v["byteOffset"]).reshape(a["count"], w)[:, :nk]; return x.astype("f4") / (255 if dt == "u1" else 65535) if a.get("normalized") else x.ravel()
    for nd in G["nodes"]:
        m = G["meshes"][nd["mesh"]]["primitives"][0]; M = np.diag([nd["scale"][0]] * 3 + [1]); M[:3, 3] = nd["translation"]; ver(pb, M, olcek=nd["extras"]["uvOlcek"], vurgu=0.); at = m["attributes"]; ix = al(m["indices"]); tri += len(ix) // 3
        ciz(pb, [("position", al(at["POSITION"]), "3f"), ("uv", al(at["TEXCOORD_0"]), "2f"), ("uv1", al(at["TEXCOORD_1"]), "2f"), ("color", al(at["COLOR_0"]), "4f")], ix)
pz = pr(1); ver(pz); ciz(pz, [("position", np.array([[-120, 0, 120], [120, 0, 120], [120, 0, -120], [-120, 0, -120]], "f4"), "3f"), ("uv", np.array([[0, 0], [1, 0], [1, 1], [0, 1]], "f4"), "2f")], [0, 1, 2, 0, 2, 3])
pa = pr(2, "in vec3 position;"); ver(pa); pa["A"].value = [(t["w"], t["h"], t["orta"], t["n"]) for t in J["tur"]]; pa["B"].value = [(t["x"], t["y"], t["tw"], t["th"]) for t in J["tur"]]; pa["C"].value = [t["sat"] for t in J["tur"]]; a = np.array(J["agac"], "f4"); c.enable_direct(0x809E)
ciz(pa, [("position", np.array([[-.5, -.5, 0], [.5, -.5, 0], [.5, .5, 0], [-.5, .5, 0]], "f4"), "3f")], [0, 1, 2, 0, 2, 3], [("yer", a[:, [1, 5, 2]].copy(), "3f"), ("ozl", a[:, [0, 3, 4]].copy(), "3f")], len(a)); c.disable_direct(0x809E)
pc = pr(3); p, r, u, ix = [], [], [], []
for yol in J["cit"]:
    l = 0; bas = len(p)
    for i, q_ in enumerate(yol):
        a_, b_ = yol[max(0, i - 1)], yol[min(len(yol) - 1, i + 1)]; dx, dz = b_[0] - a_[0], b_[1] - a_[1]; m = math.hypot(dx, dz) or 1; nx, nz = -dz / m * .43, dx / m * .43
        if i: l += math.hypot(q_[0] - yol[i - 1][0], q_[1] - yol[i - 1][1])
        for (kk, h, v), cc in zip(((-1, 0, 0), (-1, 1, .5), (-1, 1, .5), (1, 1, .95), (1, 1, .95), (1, 0, 1.4)), ((14, 12, 4), (29, 26, 9), (58, 52, 18), (58, 52, 18), (29, 26, 9), (14, 12, 4))): p.append((q_[0] + nx * kk, h, q_[1] + nz * kk)); u.append((l, v)); r.append([x / 255 * (.3 + .7 * q_[2]) for x in cc])
        if i:
            A, B_ = bas + (i - 1) * 6, bas + i * 6
            for e in (0, 2, 4): ix += [A + e, A + e + 1, B_ + e + 1, A + e, B_ + e + 1, B_ + e]
ver(pc); ciz(pc, [("position", np.array(p, "f4"), "3f"), ("renk", np.array(r, "f4"), "3f"), ("uv", np.array(u, "f4"), "2f")], ix)
cm = c.program(vertex_shader="#version 330\nin vec3 position;uniform mat4 M;void main(){gl_Position=M*vec4(position,1.);}", fragment_shader="#version 330\nout vec4 o;void main(){o=vec4(141./255.,134./255.,140./255.,.13);}"); cm["M"].write((P @ V).T.astype("f4").tobytes())
c.enable(moderngl.BLEND); c.blend_func = moderngl.SRC_ALPHA, moderngl.ONE_MINUS_SRC_ALPHA; f.depth_mask = False; c.vertex_array(cm, [(c.buffer(np.array(J["cam"], "f4").tobytes()), "3f", "position")]).render(); f.depth_mask = True; c.disable(moderngl.BLEND)
c.copy_framebuffer(g, f); Image.frombytes("RGB", (W * SS, H * SS), g.read(components=3)).transpose(Image.FLIP_TOP_BOTTOM).resize((W, H), Image.LANCZOS).save(ck); print("ucgen", tri + len(a) * 2 + len(ix) // 3)
