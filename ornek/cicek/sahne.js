/* ---------- IZGARAYA YANSITMA ----------
   Noktaları kamera ile döndürür, perspektifle karakter hücrelerine düşürür, en öndeki noktayı tutar. */
const Sahne = (() => {
  const { ez, cl, mix } = Buket;
  // Zaman çizelgesi (saniye)
  const T = { macroIn: 10.6, macroHold: 12.8, macroOut: 15.2, done: 15.8 };
  const RAMP = {
    0: '.:-=+*#', 1: '.-=+*#', 2: '.:-=', 3: '-~=*', 4: '%@', 5: ':-+*#%', 6: '*o', 7: '|!', 8: '&%', 9: '*o', 10: '#@',
  };
  const FLY = '.*+\'`';

  function create(scene, bpts, opt = { macro: true }) {
    const n = scene.n;
    // en yukarıdaki sol zambak: makro çekim hedefi
    // öndeki zambak: makro çekim hedefi
    const target = scene.heads.find((h) => h.lily && h.front && h.el < 60) || scene.heads[0];
    const land = [target.pos[0] - 0.55, target.pos[1] + 0.25, target.pos[2] + 0.15];
    const bloomOf = new Float32Array(scene.heads.length);
    scene.heads.forEach((h, i) => (bloomOf[i] = h.bloom));

    let zb = new Float32Array(0), ci = new Int32Array(0), ch = new Uint8Array(0), cols = 0, rows = 0;

    function butterflyAt(t) {
      // Kelebek: parçacıklarla soldan gelir, buketin çevresinde dolaşır, zambağa konar
      const K = [
        [0, -3.2, -0.2, 0.6], [2.5, -1.7, 0.9, 0.7], [5, -0.9, 1.9, 0.5], [7, 0.6, 2.0, 0.4], [8.8, -0.2, 1.75, 0.7], [10.2, land[0], land[1], land[2]],
      ];
      if (t >= K[K.length - 1][0]) return { p: land, settled: true };
      let k = 0;
      while (k < K.length - 2 && t > K[k + 1][0]) k++;
      const a = K[k], b = K[k + 1], q = ez((t - a[0]) / (b[0] - a[0]));
      return { p: [mix(a[1], b[1], q), mix(a[2], b[2], q) + 0.08 * Math.sin(t * 3.1), mix(a[3], b[3], q)], settled: false };
    }

    function camera(t, W, H, user) {
      const base = Math.min(W / 2.75, H / 3.45) * (scene.fit || 1) * (user.fit || 1);
      let zoom = 1, cx = 0, cy = 0.3;
      const m = !opt.macro || t < T.macroIn ? 0 : t < T.macroHold ? ez((t - T.macroIn) / 2.0) : 1 - ez((t - T.macroHold) / (T.macroOut - T.macroHold));
      zoom = mix(1, 2.35, m);
      cx = mix(0, target.pos[0] + 0.05, m);
      cy = mix(0.3, target.pos[1] - 0.05, m);
      const rotY = (1 - m) * 0.18 * Math.sin(t * 0.21) + user.yaw;
      return { scale: base * zoom, cx, cy, rotY, rotX: -0.08 + user.pitch + 0.03 * Math.sin(t * 0.17) };
    }

    /**
     * Bir kare: hücre başına karakter ve renk.
     * W, H: çizim alanı (px). cw, chh: hücre boyu (px). t: saniye.
     */
    function frame(t, W, H, cw, chh, user = { yaw: 0, pitch: 0, dx: 0 }) {
      const nc = Math.ceil(W / cw), nr = Math.ceil(H / chh);
      if (nc !== cols || nr !== rows) {
        cols = nc; rows = nr;
        zb = new Float32Array(cols * rows); ci = new Int32Array(cols * rows); ch = new Uint8Array(cols * rows);
      }
      zb.fill(-1e9); ci.fill(-1);
      const cam = camera(t, W, H, user);
      const cy = Math.cos(cam.rotY), sy = Math.sin(cam.rotY), cx = Math.cos(cam.rotX), sx = Math.sin(cam.rotX);
      const f = 7.5, S = cam.scale, ox = W / 2 + (user.dx || 0), oy = H / 2;
      const { S: Sp, B, O, G, A, D, K } = scene;
      const glyph = [];
      const col = [];
      const flight = 1.5;
      for (let i = 0; i < n; i++) {
        const a0 = A[i];
        let a = (t - a0) / flight;
        if (a < 0) continue; // henüz yola çıkmadı
        a = a > 1 ? 1 : ez(a);
        const i3 = i * 3;
        let x, y, z;
        const g = G[i];
        if (g >= 0) {
          const o = ez((t - bloomOf[g] - D[i] * 1.6) / 2.4);
          x = B[i3] + (O[i3] - B[i3]) * o; y = B[i3 + 1] + (O[i3 + 1] - B[i3 + 1]) * o; z = B[i3 + 2] + (O[i3 + 2] - B[i3 + 2]) * o;
        } else { x = O[i3]; y = O[i3 + 1]; z = O[i3 + 2]; }
        let flying = false;
        if (a < 1) {
          flying = true;
          const q = 1 - a;
          x = x + (Sp[i3] - x) * q; y = y + (Sp[i3 + 1] - y) * q + Math.sin(t * 2.2 + i) * 0.25 * q; z = z + (Sp[i3 + 2] - z) * q;
        }
        // kamera
        let X = x * cy + z * sy, Z = -x * sy + z * cy, Y = y;
        const Y2 = Y * cx - Z * sx; Z = Y * sx + Z * cx; Y = Y2;
        const p = f / (f - Z);
        const px = ox + (X - cam.cx) * S * p, py = oy - (Y - cam.cy) * S * p;
        const c = (px / cw) | 0, rr = (py / chh) | 0;
        if (px < 0 || py < 0 || c >= cols || rr >= rows) continue;
        const idx = rr * cols + c;
        if (Z > zb[idx]) {
          zb[idx] = Z; ci[idx] = i;
          ch[idx] = flying ? 255 : K[i] === 1 && Math.sin(D[i]) * cy - Math.cos(D[i]) * sy < -0.05 ? 2 : K[i];
        }
      }
      // kelebek
      const bf = butterflyAt(t);
      const flap = bf.settled ? 0.5 + 0.45 * Math.sin(t * 2.2) : 0.9 * Math.sin(t * 13);
      const bscale = 0.95;
      const bnum = bpts.length / 5;
      const extra = [];
      for (let k = 0; k < bnum; k++) {
        const lx = bpts[k * 5] * bscale, ly = bpts[k * 5 + 1] * bscale;
        for (const s of [-1, 1]) {
          const wx = s * lx * Math.cos(flap), wz = Math.abs(lx) * Math.sin(flap) * 0.9;
          const x = bf.p[0] + wx * 0.9 + ly * 0.25, y = bf.p[1] + ly, z = bf.p[2] + wz;
          let X = x * cy + z * sy, Z = -x * sy + z * cy, Y = y;
          const Y2 = Y * cx - Z * sx; Z = Y * sx + Z * cx; Y = Y2;
          const p = f / (f - Z);
          const px = ox + (X - cam.cx) * S * p, py = oy - (Y - cam.cy) * S * p;
          const c = (px / cw) | 0, rr = (py / chh) | 0;
          if (px < 0 || py < 0 || c >= cols || rr >= rows) continue;
          const idx = rr * cols + c;
          if (Z + 0.05 > zb[idx]) { zb[idx] = Z + 0.05; ci[idx] = -2 - k; ch[idx] = 250; }
        }
      }
      // hücreleri karakter + renge çevir
      for (let idx = 0; idx < cols * rows; idx++) {
        const i = ci[idx];
        if (i === -1) continue;
        let rC, gC, bC, chr;
        if (i <= -2) {
          const k = -2 - i;
          rC = bpts[k * 5 + 2]; gC = bpts[k * 5 + 3]; bC = bpts[k * 5 + 4];
          chr = rC + gC + bC > 420 ? '*' : '#';
        } else {
          rC = scene.C[i * 3]; gC = scene.C[i * 3 + 1]; bC = scene.C[i * 3 + 2];
          const depth = cl(0.86 + zb[idx] * 0.16);
          rC *= depth; gC *= depth; bC *= depth;
          const kind = ch[idx];
          if (kind === 2) { rC *= 0.55; gC *= 0.42; bC *= 0.48; }
          if (kind === 255) {
            chr = FLY[(i + ((t * 6) | 0)) % FLY.length];
            rC = mix(rC, 255, 0.35); gC = mix(gC, 240, 0.35); bC = mix(bC, 245, 0.35);
          } else {
            const ramp = RAMP[kind] || RAMP[0];
            const l = (0.3 * rC + 0.59 * gC + 0.11 * bC) / 255;
            chr = ramp[Math.min(ramp.length - 1, (l * ramp.length * 1.08) | 0)];
          }
        }
        glyph.push(idx % cols, (idx / cols) | 0, chr);
        col.push(rC | 0, gC | 0, bC | 0);
      }
      return { cols, rows, glyph, col };
    }
    return { frame, T, target, n };
  }
  return { create };
})();
if (typeof module !== 'undefined') module.exports = Sahne;
