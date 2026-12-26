/* ---------- BUKET MOTORU ----------
   Buket binlerce noktadan oluşur. Her nokta: uçtuğu yer (S), tomurcuk hali (B), açık hali (O),
   rengi ve gecikmeleri. Her karede noktalar karakter ızgarasına yansıtılır ve harflerle çizilir. */
const Buket = (() => {
  const rng = (seed) => { let s = seed >>> 0; return () => { s = (s + 0x6d2b79f5) >>> 0; let t = s; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; };
  const cl = (v) => (v < 0 ? 0 : v > 1 ? 1 : v);
  const ez = (v) => { v = cl(v); return v * v * (3 - 2 * v); };
  const mix = (a, b, q) => a + (b - a) * q;
  const hex = (h) => [parseInt(h.slice(1, 3), 16), parseInt(h.slice(3, 5), 16), parseInt(h.slice(5, 7), 16)];
  const mixc = (a, b, q) => [mix(a[0], b[0], q), mix(a[1], b[1], q), mix(a[2], b[2], q)];
  const norm = (v) => { const l = Math.hypot(v[0], v[1], v[2]) || 1; return [v[0] / l, v[1] / l, v[2] / l]; };
  const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
  const frame = (n) => { const up = Math.abs(n[1]) < 0.9 ? [0, 1, 0] : [1, 0, 0]; const u = norm(cross(up, n)); const w = cross(n, u); return [u, w]; };
  const LIGHT = norm([-0.55, 0.6, 0.65]);

  // Üç buket: beyaz gül, beyaz zambak, karma (pembe)
  const THEMES = {
    rose: {
      paper: ['#e6dccb', '#f7f1e6'], ribbon: ['#fbf6ec', '#dccdb4'],
      roses: [['#7b7262', '#ece4d2', '#fffdf7'], ['#857864', '#f1e6cc', '#fff9ea'], ['#857070', '#f0e1dc', '#fff8f5'], ['#77736a', '#e9e7df', '#ffffff']],
      ring0: 'R', ring1: () => 'R', ring2: () => 'R', roseSize: 0.35,
    },
    lily: {
      paper: ['#cfd8c6', '#eef1e8'], ribbon: ['#ffffff', '#d8dccf'],
      lily: { white: '#ffffff', mid: '#f6f5ec', deep: '#dfe6c4', throat: '#c6d68e', spots: 0 },
      ring0: 'L', ring1: () => 'L', ring2: () => 'L', roseSize: 0.3,
    },
    mix: {
      paper: ['#e9a7b8', '#f6cdd8'], ribbon: ['#fbe7ec', '#e2b3c0'],
      roses: [['#5e1a28', '#c25a6e', '#f6bccb'], ['#6b2a2e', '#d0857f', '#f7d3cb'], ['#5a4630', '#d8bf98', '#fbf0dc'], ['#6a1730', '#de6f8c', '#ffd0dc']],
      lily: { white: '#fff1f4', mid: '#f37fa6', deep: '#c8235f', throat: '#d9e3a0', spots: 0.075 },
      ring0: 'L', ring1: (k) => (k % 2 ? 'R' : 'L'), ring2: (k) => (k % 2 ? 'L' : 'R'), roseSize: 0.34,
    },
  };

  function build(seed = 7, kind = 'mix') {
    const r = rng(seed);
    const TH = THEMES[kind];
    const P = { S: [], B: [], O: [], C: [], G: [], A: [], D: [], K: [] };
    const heads = []; // her çiçeğin açılma zamanı
    // tek nokta ekle
    function add(b, o, col, g, a, d, k = 0) {
      // Uçarak gelen parçacıklar: soldan, dalgalı bir akışla
      const sy = o[1] * 0.6 + (r() - 0.5) * 1.6;
      P.S.push(-3.6 - r() * 2.2, sy, (r() - 0.5) * 1.5);
      P.B.push(b[0], b[1], b[2]);
      P.O.push(o[0], o[1], o[2]);
      P.C.push(Math.round(cl(col[0] / 255) * 255), Math.round(cl(col[1] / 255) * 255), Math.round(cl(col[2] / 255) * 255));
      P.G.push(g); P.A.push(a); P.D.push(d); P.K.push(k);
    }
    const shade = (c, l) => [c[0] * l, c[1] * l, c[2] * l];
    const lightOf = (n) => 0.5 + 0.5 * Math.max(-0.3, n[0] * LIGHT[0] + n[1] * LIGHT[1] + n[2] * LIGHT[2]);

    /* --- Ambalaj kâğıdı: kıvrımlı koni, önü alçak --- */
    const paperA = hex(TH.paper[0]), paperB = hex(TH.paper[1]);
    const apexY = -1.42;
    const topY = (th) => 0.28 + 0.36 * (1 - Math.max(0, Math.sin(th))) ** 1.3 + 0.05 * Math.sin(th * 5);
    for (let n = 0; n < 17000; n++) {
      const th = r() * Math.PI * 2, t = Math.sqrt(r());
      const tri = Math.abs(((th * 7) / (Math.PI * 2)) % 1 - 0.5) * 2 - 0.5;
      const rad = (0.07 + 0.84 * t ** 1.25) * (1 + 0.07 * tri * t) * (1 + 0.14 * t ** 5);
      const y = apexY + t * (topY(th) - apexY);
      const p = [Math.cos(th) * rad, y, Math.sin(th) * rad * 0.82];
      const nrm = norm([Math.cos(th), 0.35, Math.sin(th)]);
      let col = mixc(paperA, paperB, t * 0.7 + 0.15 * tri + 0.15);
      col = shade(col, (0.72 + 0.28 * Math.max(0, nrm[0] * LIGHT[0] + nrm[1] * LIGHT[1] + 0.3)) * (0.85 + 0.3 * (tri + 0.5)));
      const a = 0.5 + t * 1.6 + r() * 0.5;
      add(p, p, col, -1, a, th, 1); // D: kâğıdın yönü (içini görürken koyulaştırmak için)
    }
    /* --- Kurdele ve fiyonk --- */
    const rib = hex(TH.ribbon[0]), ribD = hex(TH.ribbon[1]);
    const rt = 0.27, rr = (0.07 + 0.84 * rt ** 1.25) * 1.02, ry = apexY + rt * (0.5 - apexY);
    for (let n = 0; n < 2400; n++) {
      const th = r() * Math.PI * 2, h = (r() - 0.5) * 0.08;
      const p = [Math.cos(th) * rr, ry + h, Math.sin(th) * rr * 0.82];
      add(p, p, shade(mixc(rib, ribD, 0.3 + 0.3 * Math.cos(th * 3)), lightOf([Math.cos(th), 0, Math.sin(th)])), -1, 2.6 + r() * 0.6, 0, 3);
    }
    for (const s of [-1, 1]) {
      for (let n = 0; n < 1300; n++) { // ilmekler
        const a = r() * Math.PI * 2, q = Math.sqrt(r());
        const lx = s * (0.16 + 0.15 * Math.cos(a) * q), ly = 0.09 * Math.sin(a) * q;
        const p = [lx + s * 0.02, ry + ly + 0.02 + Math.abs(lx) * 0.25, rr * 0.82 + 0.04 + 0.05 * Math.cos(a)];
        const edge = q > 0.85 ? 1.15 : 0.9 + 0.15 * Math.cos(a);
        add(p, p, shade(mixc(rib, ribD, 0.5 - 0.5 * q), edge), -1, 2.9 + r() * 0.5, 0, 3);
      }
      for (let n = 0; n < 700; n++) { // uçlar
        const t = r(), w = (r() - 0.5) * 0.07;
        const p = [s * (0.04 + t * 0.16) + w, ry - 0.03 - t * 0.38, rr * 0.82 + 0.06];
        add(p, p, shade(rib, 0.8 + 0.25 * Math.sin(t * 9)), -1, 3.0 + r() * 0.5, 0, 3);
      }
    }
    // düğüm
    for (let n = 0; n < 220; n++) { const a = r() * 6.283, q = Math.sqrt(r()) * 0.05; const p = [Math.cos(a) * q, ry + 0.02 + Math.sin(a) * q, rr * 0.82 + 0.09]; add(p, p, shade(ribD, 1.05), -1, 3.2, 0, 3); }

    /* --- Çiçek başları: her yönden görünsün diye kubbenin çevresine dizilir --- */
    const C0 = [0, 0.42, 0];
    const rosePal = (TH.roses || THEMES.rose.roses).map((p) => p.map(hex));
    // [yükseklik açısı, azimut, tür] — ön taraf azimut 90°
    const D2R = Math.PI / 180;
    const layout = [[88, 90, TH.ring0]];
    const n1 = kind === 'lily' ? 5 : 6, n2 = kind === 'rose' ? 9 : 8;
    for (let k = 0; k < n1; k++) layout.push([46, 90 + (k * 360) / n1, TH.ring1(k)]);
    for (let k = 0; k < n2; k++) layout.push([kind === 'rose' ? 12 : 10, 112 + (k * 360) / n2, TH.ring2(k)]);
    let g = 0;
    layout.forEach(([el, az, type], k) => {
      const e = el * D2R, a = az * D2R;
      const d = norm([Math.cos(e) * Math.cos(a), Math.sin(e), Math.cos(e) * Math.sin(a)]);
      if (type === 'G') return; // yalnızca yeşillik ve cipso kalsın
      const isLily = type === 'L';
      const R = isLily ? 1.02 : 0.95;
      const pos = [C0[0] + d[0] * R * 1.05, C0[1] + d[1] * R * 0.9, C0[2] + d[2] * R];
      const bloom = 4.4 + (88 - el) / 80 * 2.0 + r() * 1.4;
      const assemble = 3.0 + (pos[1] + 0.5) * 1.0 + r() * 0.5;
      heads.push({ pos, bloom, lily: isLily, front: Math.sin(a) > 0.5, el });
      if (isLily) lily(pos, norm([d[0] * 1.15, d[1] + 0.25, d[2] * 1.15]), 0.74 + r() * 0.06, g, assemble, r() * 6.28);
      else rose(pos, d, TH.roseSize + r() * 0.04, rosePal[[0, 3, 1, 0, 2, 3, 1][k % 7]], g, assemble);
      g++;
    });

    function rose(pos, n, size, pal, g, a0) {
      const [u, w] = frame(n);
      const petals = 22;
      for (let k = 0; k < petals; k++) {
        const f = k / (petals - 1);
        const Rk = size * (0.16 + 0.84 * f ** 0.85), hk = size * (0.62 - 0.22 * f);
        const al = k * 2.39996, De = 0.5 + 0.95 * f;
        const cnt = Math.round(110 + 260 * f);
        const tone = k % 2 ? 0.86 : 1.0;
        for (let m = 0; m < cnt; m++) {
          const e = r() * 2 - 1, th = al + e * De;
          const smax = 1 - 0.3 * e * e;
          // noktaların üçte biri yaprağın kenarında: kıvrımlar çizgi gibi belirginleşsin
          const rim = m % 3 === 0;
          const s = rim ? smax * (0.97 + 0.03 * r()) : smax * Math.pow(r(), 0.7) * 0.95;
          const ro = Rk * (0.34 + 0.66 * s) + 0.28 * f * size * s * s;
          const yo = hk * s - 0.16 * f * size * s ** 3;
          const rb = Rk * 0.36 * (0.55 + 0.45 * s);
          const yb = hk * s * 1.05 + (1 - f) * size * 0.08;
          const ct = Math.cos(th), st = Math.sin(th);
          const dir = [u[0] * ct + w[0] * st, u[1] * ct + w[1] * st, u[2] * ct + w[2] * st];
          const O = [pos[0] + n[0] * yo + dir[0] * ro, pos[1] + n[1] * yo + dir[1] * ro, pos[2] + n[2] * yo + dir[2] * ro];
          const Bp = [pos[0] + n[0] * yb * 0.9 + dir[0] * rb, pos[1] + n[1] * yb * 0.9 + dir[1] * rb, pos[2] + n[2] * yb * 0.9 + dir[2] * rb];
          let col;
          if (rim) col = shade(mixc(pal[1], pal[2], 0.35 + 0.65 * f), 1.08 + 0.12 * f);
          else col = shade(mixc(pal[0], pal[1], 0.25 + 0.75 * s * f), (0.5 + 0.35 * f) * tone);
          add(Bp, O, col, g, a0 + r() * 0.8, (1 - f) * 0.55 + r() * 0.08, rim ? 4 : 0);
        }
      }
      // çanak yapraklar
      const green = hex('#3d6b3f');
      for (let k = 0; k < 5; k++) {
        const th = k * 1.2566 + 0.3, ct = Math.cos(th), st = Math.sin(th);
        const dir = [u[0] * ct + w[0] * st, u[1] * ct + w[1] * st, u[2] * ct + w[2] * st];
        for (let m = 0; m < 40; m++) {
          const s = r(), ww = (r() - 0.5) * 0.05 * (1 - s);
          const ro = size * (0.2 + 0.9 * s), yo = -size * 0.1 * s - size * 0.05;
          const O = [pos[0] + n[0] * yo + dir[0] * ro + u[0] * ww, pos[1] + n[1] * yo + dir[1] * ro + u[1] * ww, pos[2] + n[2] * yo + dir[2] * ro + u[2] * ww];
          add(O, O, shade(green, 0.7 + 0.3 * s), g, a0, 0, 0);
        }
      }
    }

    function lily(pos, n, size, g, a0, rot) {
      const [u, w] = frame(n);
      const LC = TH.lily || THEMES.mix.lily;
      const white = hex(LC.white), pinkL = hex(LC.mid), pinkD = hex(LC.deep), throat = hex(LC.throat), spot = hex('#7a0f35');
      for (let k = 0; k < 6; k++) {
        const outer = k % 2 === 0;
        const al = rot + k * 1.0472;
        const ca = Math.cos(al), sa = Math.sin(al);
        const rad = [u[0] * ca + w[0] * sa, u[1] * ca + w[1] * sa, u[2] * ca + w[2] * sa];
        const tan = [-u[0] * sa + w[0] * ca, -u[1] * sa + w[1] * ca, -u[2] * sa + w[2] * ca];
        const L = size * (outer ? 1.0 : 0.94), W = size * (outer ? 0.22 : 0.28);
        // merkez çizgisi tablosu: açık ve kapalı
        const steps = 24, cO = [], cB = [];
        let xo = 0, yo = 0, xb = 0, yb = 0;
        for (let i = 0; i <= steps; i++) {
          const s = i / steps;
          cO.push([xo, yo, 0.55 + 1.05 * s + 0.8 * s ** 3]);
          cB.push([xb, yb, 0.12 - 0.2 * s]);
          const tO = 0.55 + 1.05 * s + 0.8 * s ** 3, tB = 0.12 - 0.2 * s;
          xo += Math.sin(tO) * L / steps; yo += Math.cos(tO) * L / steps;
          xb += Math.sin(tB) * L * 0.85 / steps; yb += Math.cos(tB) * L * 0.85 / steps;
        }
        const cnt = 700;
        for (let m = 0; m < cnt; m++) {
          const s = Math.pow(r(), 0.85), wv = r() * 2 - 1;
          const i = Math.min(steps, Math.round(s * steps));
          const hw = W * Math.pow(Math.sin(Math.PI * Math.min(1, s * 1.04 + 0.02)), 0.7) * (1 - 0.3 * s);
          const lat = wv * hw;
          const [xO, yO, tO] = cO[i], [xB, yB, tB] = cB[i];
          const cup = 0.3 * hw * wv * wv;
          const ninO = [-Math.cos(tO), Math.sin(tO)], ninB = [-Math.cos(tB), Math.sin(tB)];
          const latB = lat * 0.45;
          const O = [0, 1, 2].map((q) => pos[q] + rad[q] * (xO + ninO[0] * cup) + n[q] * (yO + ninO[1] * cup) + tan[q] * lat);
          const Bp = [0, 1, 2].map((q) => pos[q] + rad[q] * (xB + 0.03 * size + ninB[0] * cup * 0.4) + n[q] * (yB + ninB[1] * cup * 0.4) + tan[q] * latB);
          const aw2 = Math.abs(wv);
          let col = aw2 < 0.4 ? mixc(pinkD, pinkL, aw2 / 0.4) : mixc(pinkL, white, (aw2 - 0.4) / 0.6);
          if (s > 0.8) col = mixc(col, white, (s - 0.8) * 3);
          if (s < 0.16) col = mixc(throat, col, s / 0.16);
          if (aw2 < 0.07 && s > 0.15) col = mixc(col, white, 0.5);
          let kind = 5;
          if (s > 0.16 && s < 0.62 && aw2 < 0.75 && r() < LC.spots) { col = spot; kind = 6; }
          const lit = 0.78 + 0.32 * Math.max(0, rad[0] * LIGHT[0] + rad[1] * LIGHT[1] + rad[2] * LIGHT[2] + 0.2);
          if (aw2 > 0.9 && kind === 5) { col = mixc(col, white, 0.7); kind = 10; }
          add(Bp, O, shade(col, lit * (kind === 10 ? 1.15 : 0.95)), g, a0 + r() * 0.8, (outer ? 0.0 : 0.12) + s * 0.25, kind);
        }
      }
      // ercikler ve dişicik
      const fil = hex('#cfe0a5'), anth = hex('#b4561e'), pist = hex('#a9c97a');
      for (let k = 0; k < 7; k++) {
        const pistil = k === 6;
        const al = rot + k * 1.0472 + 0.5, ca = Math.cos(al), sa = Math.sin(al);
        const rad = [u[0] * ca + w[0] * sa, u[1] * ca + w[1] * sa, u[2] * ca + w[2] * sa];
        const tilt = pistil ? 0.05 : 0.42, len = size * (pistil ? 0.85 : 0.78);
        for (let m = 0; m < 34; m++) {
          const s = m / 33;
          const O = [0, 1, 2].map((q) => pos[q] + n[q] * Math.cos(tilt) * len * s + rad[q] * Math.sin(tilt) * len * s * (1 + 0.3 * s));
          const Bp = [0, 1, 2].map((q) => pos[q] + n[q] * len * 0.3 * s);
          add(Bp, O, shade(pistil ? pist : fil, 0.9), g, a0 + 0.6, 0.35 + s * 0.2, 7);
        }
        for (let m = 0; m < (pistil ? 14 : 22); m++) {
          const jx = (r() - 0.5) * 0.045, jy = (r() - 0.5) * 0.02;
          const O = [0, 1, 2].map((q) => pos[q] + n[q] * (Math.cos(tilt) * len + jy) + rad[q] * (Math.sin(tilt) * len * 1.3) + (q === 0 ? jx : q === 2 ? jx * 0.5 : 0));
          const Bp = [0, 1, 2].map((q) => pos[q] + n[q] * len * 0.3);
          add(Bp, O, shade(pistil ? hex('#6f8f4a') : anth, 0.85 + r() * 0.25), g, a0 + 0.6, 0.55, 8);
        }
      }
    }

    /* --- Yeşillik: kubbenin kenarından taşan yapraklar --- */
    const leafA = hex('#264d2c'), leafB = hex('#4f8a52');
    for (let k = 0; k < 16; k++) {
      const th = (k / 16) * Math.PI * 2 + (r() - 0.5) * 0.2;
      const base = [Math.cos(th) * 0.78, 0.34 + r() * 0.2, Math.sin(th) * 0.7];
      const dir = norm([Math.cos(th) * 1.0, 0.45 + r() * 0.35, Math.sin(th) * 0.9]);
      const side = norm(cross(dir, [0, 1, 0]));
      const L = 0.38 + r() * 0.2, W = 0.09 + r() * 0.04;
      for (let m = 0; m < 360; m++) {
        const s = r(), wv = r() * 2 - 1;
        const hw = W * Math.sin(Math.PI * s) ** 0.8;
        const bend = -0.18 * s * s;
        const p = [base[0] + dir[0] * L * s + side[0] * wv * hw, base[1] + dir[1] * L * s + side[1] * wv * hw + bend, base[2] + dir[2] * L * s + side[2] * wv * hw - 0.04 * wv * wv];
        let col = mixc(leafA, leafB, 0.3 + 0.7 * (1 - Math.abs(wv)) * s);
        if (Math.abs(wv) < 0.08) col = mixc(col, hex('#9cc28e'), 0.6);
        add(p, p, col, -1, 2.6 + s * 0.8 + r() * 0.4, 0, 0);
      }
    }
    /* --- Cipso: küçük beyaz çiçek kümeleri --- */
    for (let k = 0; k < 12; k++) {
      const th = (k + 0.5) / 12 * Math.PI * 2, rad = 1.05 + r() * 0.12;
      const c = [Math.cos(th) * rad, 0.5 + r() * 0.55, Math.sin(th) * rad * 0.9];
      for (let m = 0; m < 30; m++) {
        const a = r() * 6.283, q = Math.sqrt(r()) * 0.1;
        const p = [c[0] + Math.cos(a) * q, c[1] + Math.sin(a) * q * 0.8, c[2] + (r() - 0.5) * 0.06];
        add(p, p, shade(hex('#fff7f2'), 0.75 + r() * 0.3), -1, 4.2 + r() * 1.2, 0, 9);
      }
    }

    const n = P.G.length;
    return {
      n,
      S: Float32Array.from(P.S), B: Float32Array.from(P.B), O: Float32Array.from(P.O),
      C: Uint8Array.from(P.C), G: Int16Array.from(P.G), A: Float32Array.from(P.A), D: Float32Array.from(P.D), K: Uint8Array.from(P.K),
      heads, fit: kind === 'lily' ? 0.9 : 1,
    };
  }

  /* --- Kelebek: kanat çırpan küçük bir mavi kelebek --- */
  function butterfly(seed = 3) {
    const r = rng(seed);
    const pts = [];
    const blue = hex('#2f72e0'), sky = hex('#9fd6ff'), ink = hex('#10204a');
    for (let m = 0; m < 900; m++) {
      const upper = r() < 0.6;
      const a = r() * Math.PI * 2, q = Math.sqrt(r());
      let x, y;
      if (upper) { x = 0.02 + (0.17 + 0.05 * Math.cos(a)) * q * (1 + Math.cos(a)) * 0.6; y = 0.02 + 0.13 * Math.sin(a) * q + 0.06 * q; }
      else { x = 0.02 + 0.1 * q * (1 + Math.cos(a)) * 0.55; y = -0.03 - 0.07 * q * (1 + Math.sin(a) * 0.6); }
      let col = mixc(blue, sky, q * 0.9);
      if (q > 0.88) col = ink;
      if (q > 0.55 && q < 0.6) col = mixc(col, ink, 0.6);
      pts.push(x, y, 0, ...col);
    }
    for (let m = 0; m < 40; m++) pts.push(0, -0.06 + m * 0.0035, 0, ...ink);
    return Float32Array.from(pts);
  }

  return { build, butterfly, ez, cl, mix };
})();
if (typeof module !== 'undefined') module.exports = Buket;
