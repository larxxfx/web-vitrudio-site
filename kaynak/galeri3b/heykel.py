"""Ortadaki altın şerit heykel: kendi üstüne üç yarım tur dönen tek yüzlü halka (Möbius)."""
import numpy as np, sys
n, m = 220, 12
t = np.linspace(0, 2 * np.pi, n, endpoint=False)
def egri(t): return np.stack([.72 * np.cos(t) * (1 + .16 * np.sin(2 * t)), .26 * np.sin(2 * t + .5), 1.46 + .90 * np.sin(t)], -1)
C = egri(t); T = np.gradient(np.concatenate([C[-2:], C, C[:2]]), axis=0)[2:-2]; T /= np.linalg.norm(T, axis=1, keepdims=True)
Z = np.array([0, 1., 0]); A = Z - T * (T @ Z)[:, None]; A /= np.linalg.norm(A, axis=1, keepdims=True); B = np.cross(T, A)
f = 1.5 * t - .5; g = .19 + .06 * np.cos(t - 1.2)
X = A * np.cos(f)[:, None] + B * np.sin(f)[:, None]; Y = -A * np.sin(f)[:, None] + B * np.cos(f)[:, None]
kes = [(1, 0), (.97, .7), (.9, 1), (0, 1), (-.9, 1), (-.97, .7)]; kes += [(-a, -b) for a, b in kes]   # yuvarlatılmış ince kesit
C = C + np.array([-.42, .34, 0])   # kaidenin arka soluna; önü örtüye kalır
P = np.array([[C[i] + X[i] * a * g[i] + Y[i] * b * .017 for a, b in kes] for i in range(n)]); k = len(kes)
F = []
for i in range(n):
    j, kay = (i + 1) % n, (k // 2 if i == n - 1 else 0)     # 1.5 tur: uç kesit yarım dönmüş olarak kapanır
    for q in range(k): F.append((i * k + q, i * k + (q + 1) % k, j * k + (q + 1 + kay) % k, j * k + (q + kay) % k))
np.savez(sys.argv[-1], p=P.reshape(-1, 3), f=np.array(F)); print(P.reshape(-1, 3).min(0), P.reshape(-1, 3).max(0))
