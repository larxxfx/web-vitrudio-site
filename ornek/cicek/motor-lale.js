/* ---------- BUKET MOTORU (lale, papatya) ----------
   Buket binlerce noktadan oluşur. Her nokta: uçtuğu yer (S), tomurcuk hali (B), açık hali (O),
   rengi ve gecikmeleri. sahne.js noktaları harf ızgarasına yansıtır. */
const BuketLale = (() => {
  const rng = (seed) => { let s = seed >>> 0; return () => { s = (s + 0x6d2b79f5) >>> 0; let t = s; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; };
  const cl = (v) => (v < 0 ? 0 : v > 1 ? 1 : v);
  const ez = (v) => { v = cl(v); return v * v * (3 - 2 * v); };
  const mix = (a, b, q) => a + (b - a) * q;
  const hex = (h) => [parseInt(h.slice(1, 3), 16), parseInt(h.slice(3, 5), 16), parseInt(h.slice(5, 7), 16)];
  const mixc = (a, b, q) => [mix(a[0], b[0], q), mix(a[1], b[1], q), mix(a[2], b[2], q)];
  const norm = (v) => { const l = Math.hypot(v[0], v[1], v[2]) || 1; return [v[0] / l, v[1] / l, v[2] / l]; };
  const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
  const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
  const frame = (n) => { const up = Math.abs(n[1]) < 0.9 ? [0, 1, 0] : [1, 0, 0]; const u = norm(cross(up, n)); const w = cross(n, u); return [u, w]; };
  const LIGHT = norm([-0.55, 0.6, 0.65]);

  // Üç buket: lale, papatya, karma
  const TULIPS = [
    ['#7a1f3d', '#e0607e', '#fbd0da'], // pembe
    ['#6e1018', '#d6343a', '#f59a86'], // kırmızı
    ['#7d6a35', '#f1dfa2', '#fffbe9'], // krem
    ['#3e1d48', '#9a5ab0', '#e6cdf0'], // mor
    ['#7a3416', '#ef8653', '#ffd7b8'], // mercan
  ];
  const THEMES = {
    lale: {
      paper: ['#b58556', '#dfc199'], ribbon: ['#f6ecd8', '#cbb28a'],
      tulips: TULIPS,
      ring0: 'T', ring1: () => 'T', ring2: () => 'T', n1: 6, n2: 8, focus: 'T',
    },
    papatya: {
      paper: ['#6f9cc6', '#c1daef'], ribbon: ['#ffffff', '#d3dce6'],
      ring0: 'D', ring1: () => 'D', ring2: () => 'D', n1: 7, n2: 10, focus: 'D',
    },
    karma: {
      paper: ['#e3a08f', '#f7d6c9'], ribbon: ['#fff4ef', '#e2b6a6'],
      roses: [['#5e1a28', '#c25a6e', '#f6bccb'], ['#6a1730', '#de6f8c', '#ffd0dc'], ['#5a4630', '#d8bf98', '#fbf0dc']],
      tulips: [TULIPS[0], TULIPS[2], TULIPS[4]],
      ring0: 'R', ring1: (k) => (k % 2 ? 'T' : 'R'), ring2: (k) => ['D', 'R', 'D', 'T'][k % 4], n1: 6, n2: 8, focus: 'D',
    },
  };

  function build(seed = 7, kind = 'lale') {
    const r = rng(seed);
    const TH = THEMES[kind];
    const P = { S: [], B: [], O: [], C: [], G: [], A: [], D: [], K: [] };
    const heads = []; // her çiçeğin açılma zamanı
    function add(b, o, col, g, a, d, k = 0) {
      // Uçarak gelen noktalar: soldan, dalgalı bir akışla
      const sy = o[1] * 0.6 + (r() - 0.5) * 1.6;
      P.S.push(-3.6 - r() * 2.2, sy, (r() - 0.5) * 1.5);
      P.B.push(b[0], b[1], b[2]);
      P.O.push(o[0], o[1], o[2]);
      P.C.push(Math.round(cl(col[0] / 255) * 255), Math.round(cl(col[1] / 255) * 255), Math.round(cl(col[2] / 255) * 255));
      P.G.push(g); P.A.push(a); P.D.push(d); P.K.push(k);
    }
    const shade = (c, l) => [c[0] * l, c[1] * l, c[2] * l];
    const lightOf = (n) => 0.5 + 0.5 * Math.max(-0.3, dot(n, LIGHT));
    const along = (u, w, a) => { const c = Math.cos(a), s = Math.sin(a); return [u[0] * c + w[0] * s, u[1] * c + w[1] * s, u[2] * c + w[2] * s]; };
    const at = (pos, terms) => [0, 1, 2].map((q) => terms.reduce((v, [vec, k]) => v + vec[q] * k, pos[q]));

    /* --- Ambalaj kâğıdı: kıvrımlı koni, önü alçak --- */
    const paperA = hex(TH.paper[0]), paperB = hex(TH.paper[1]);
    const apexY = -1.42;
    const topY = (th) => 0.28 + 0.36 * (1 - Math.max(0, Math.sin(th))) ** 1.3 + 0.05 * Math.sin(th * 5);
    for (let n = 0; n < 26000; n++) {
      const th = r() * Math.PI * 2, t = Math.sqrt(r());
      const tri = Math.abs(((th * 7) / (Math.PI * 2)) % 1 - 0.5) * 2 - 0.5;
      const rad = (0.07 + 0.84 * t ** 1.25) * (1 + 0.07 * tri * t) * (1 + 0.14 * t ** 5);
      const y = apexY + t * (topY(th) - apexY);
      const p = [Math.cos(th) * rad, y, Math.sin(th) * rad * 0.82];
      const nrm = norm([Math.cos(th), 0.35, Math.sin(th)]);
      let col = mixc(paperA, paperB, t * 0.7 + 0.15 * tri + 0.15);
      col = shade(col, (0.72 + 0.28 * Math.max(0, nrm[0] * LIGHT[0] + nrm[1] * LIGHT[1] + 0.3)) * (0.85 + 0.3 * (tri + 0.5)));
      add(p, p, col, -1, 0.5 + t * 1.6 + r() * 0.5, th, 1); // D: kâğıdın yönü (içini görürken koyulaştırmak için)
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
        add(p, p, shade(mixc(rib, ribD, 0.5 - 0.5 * q), q > 0.85 ? 1.15 : 0.9 + 0.15 * Math.cos(a)), -1, 2.9 + r() * 0.5, 0, 3);
      }
      for (let n = 0; n < 700; n++) { // uçlar
        const t = r(), w = (r() - 0.5) * 0.07;
        const p = [s * (0.04 + t * 0.16) + w, ry - 0.03 - t * 0.38, rr * 0.82 + 0.06];
        add(p, p, shade(rib, 0.8 + 0.25 * Math.sin(t * 9)), -1, 3.0 + r() * 0.5, 0, 3);
      }
    }
    for (let n = 0; n < 220; n++) { const a = r() * 6.283, q = Math.sqrt(r()) * 0.05; const p = [Math.cos(a) * q, ry + 0.02 + Math.sin(a) * q, rr * 0.82 + 0.09]; add(p, p, shade(ribD, 1.05), -1, 3.2, 0, 3); }

    /* --- Çiçek başları: her yönden görünsün diye kubbenin çevresine dizilir --- */
    const C0 = [0, 0.42, 0];
    const rosePal = (TH.roses || THEMES.karma.roses).map((p) => p.map(hex));
    const tulipPal = (TH.tulips || TULIPS).map((p) => p.map(hex));
    const D2R = Math.PI / 180;
    // [yükseklik açısı, azimut, tür] — ön taraf azimut 90°
    const layout = [[88, 90, TH.ring0]];
    for (let k = 0; k < TH.n1; k++) layout.push([46, 90 + (k * 360) / TH.n1, TH.ring1(k)]);
    for (let k = 0; k < TH.n2; k++) layout.push([11, 112 + (k * 360) / TH.n2, TH.ring2(k)]);
    let g = 0, ti = 0;
    layout.forEach(([el, az, type]) => {
      const e = el * D2R, a = az * D2R;
      const d = norm([Math.cos(e) * Math.cos(a), Math.sin(e), Math.cos(e) * Math.sin(a)]);
      const R = type === 'D' ? 1.0 : 0.95;
      const pos = [C0[0] + d[0] * R * 1.05, C0[1] + d[1] * R * 0.9, C0[2] + d[2] * R];
      const bloom = 4.4 + (88 - el) / 80 * 2.0 + r() * 1.4;
      const assemble = 3.0 + (pos[1] + 0.5) * 1.0 + r() * 0.5;
      heads.push({ pos, bloom, type, front: Math.sin(a) > 0.5, el });
      if (type === 'T') tulip(pos, d, 0.5 + r() * 0.06, tulipPal[ti++ % tulipPal.length], g, assemble, r() * 6.28);
      else if (type === 'D') daisy(pos, d, kind === 'papatya' ? 0.36 + r() * 0.04 : 0.32, g, assemble, r() * 6.28);
      else rose(pos, d, 0.34 + r() * 0.04, rosePal[g % rosePal.length], g, assemble);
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
          const rim = m % 3 === 0; // kenardaki noktalar kıvrımları çizer
          const s = rim ? smax * (0.97 + 0.03 * r()) : smax * Math.pow(r(), 0.7) * 0.95;
          const ro = Rk * (0.34 + 0.66 * s) + 0.28 * f * size * s * s;
          const yo = hk * s - 0.16 * f * size * s ** 3;
          const rb = Rk * 0.36 * (0.55 + 0.45 * s);
          const yb = hk * s * 1.05 + (1 - f) * size * 0.08;
          const dir = along(u, w, th);
          const O = at(pos, [[n, yo], [dir, ro]]);
          const Bp = at(pos, [[n, yb * 0.9], [dir, rb]]);
          const col = rim ? shade(mixc(pal[1], pal[2], 0.35 + 0.65 * f), 1.08 + 0.12 * f) : shade(mixc(pal[0], pal[1], 0.25 + 0.75 * s * f), (0.5 + 0.35 * f) * tone);
          add(Bp, O, col, g, a0 + r() * 0.8, (1 - f) * 0.55 + r() * 0.08, rim ? 4 : 0);
        }
      }
      sepals(pos, n, u, w, size, g, a0);
    }

    function sepals(pos, n, u, w, size, g, a0) {
      const green = hex('#3d6b3f');
      for (let k = 0; k < 5; k++) {
        const dir = along(u, w, k * 1.2566 + 0.3);
        for (let m = 0; m < 40; m++) {
          const s = r(), ww = (r() - 0.5) * 0.05 * (1 - s);
          const O = at(pos, [[n, -size * 0.1 * s - size * 0.05], [dir, size * (0.2 + 0.9 * s)], [u, ww]]);
          add(O, O, shade(green, 0.7 + 0.3 * s), g, a0, 0, 0);
        }
      }
    }

    /* Lale: altı yapraklı bir kâse; tomurcukken kapalı, açınca uçları dışa kıvrılır */
    function tulip(pos, d, size, pal, g, a0, rot) {
      const n = norm([d[0] * 0.55, d[1] * 0.45 + 0.85, d[2] * 0.55]);
      const [u, w] = frame(n);
      const green = hex('#5c8a3f');
      for (let k = 0; k < 6; k++) {
        const outer = k % 2 === 0;
        const al = rot + k * 1.0472, span = outer ? 0.7 : 0.6, L = size * (outer ? 1.0 : 0.94);
        const tone = outer ? 1 : 0.82;
        for (let m = 0; m < 620; m++) {
          const rim = m % 4 === 0;
          const s = Math.pow(r(), 0.8);
          let wv = r() * 2 - 1;
          if (rim) wv = (wv < 0 ? -1 : 1) * (0.96 + 0.04 * r());
          const ang = al + wv * span * (1 - 0.85 * s ** 3);
          const dir = along(u, w, ang);
          const bulge = 1 + 0.1 * (1 - wv * wv);
          const Ro = (size * (0.1 + 0.4 * Math.sin(Math.PI * 0.62 * s)) + size * 0.1 * s ** 4) * bulge * (outer ? 1 : 0.9);
          const Rb = size * (0.08 + 0.3 * Math.sin(Math.PI * 0.72 * s)) * (1 - 0.42 * s * s) * bulge * (outer ? 1 : 0.9);
          const O = at(pos, [[n, L * s * 0.92], [dir, Ro]]);
          const Bp = at(pos, [[n, L * s * 0.98], [dir, Rb]]);
          let col = mixc(pal[0], pal[1], 0.25 + 0.75 * s ** 0.6);
          if (s > 0.68) col = mixc(col, pal[2], (s - 0.68) / 0.32 * 0.75);
          if (s < 0.1) col = mixc(green, col, s / 0.1);
          if (rim) col = mixc(col, pal[2], 0.45);
          const lit = 0.74 + 0.34 * Math.max(0, dot(dir, LIGHT) + 0.25);
          add(Bp, O, shade(col, lit * tone), g, a0 + r() * 0.8, (outer ? 0 : 0.15) + s * 0.2, rim ? 4 : 0);
        }
      }
      // ortadaki koyu göbek ve ercikler: açılınca görünür
      const dark = hex('#2e2218'), yel = hex('#d9b43a');
      for (let m = 0; m < 70; m++) {
        const a = r() * 6.283, q = Math.sqrt(r()) * size * 0.09;
        const O = at(pos, [[n, size * 0.16 + r() * size * 0.1], [along(u, w, a), q]]);
        add(at(pos, [[n, size * 0.2]]), O, m % 3 ? dark : yel, g, a0 + 0.6, 0.4, 0);
      }
    }

    /* Papatya: sarı göbek, çevresinde ince beyaz yapraklar; tomurcukken yapraklar kalkık */
    function daisy(pos, d, size, g, a0, rot) {
      const n = norm([d[0], d[1] + 0.35, d[2]]);
      const [u, w] = frame(n);
      const rc = size * 0.26, N = 22;
      const white = hex('#ffffff'), cream = hex('#ece6d6');
      for (let k = 0; k < N; k++) {
        const al = rot + (k * Math.PI * 2) / N + (r() - 0.5) * 0.08;
        const rad = along(u, w, al), tan = along(u, w, al + Math.PI / 2);
        const L = size * (0.92 + 0.14 * r()), layer = k % 2 ? -0.012 : 0.012;
        const lit = 0.8 + 0.28 * Math.max(0, dot(n, LIGHT) + 0.2 + 0.3 * dot(rad, LIGHT));
        for (let m = 0; m < 150; m++) {
          const s = r(), wv = r() * 2 - 1;
          const hw = size * 0.08 * Math.pow(Math.sin(Math.PI * Math.min(1, s * 1.05 + 0.03)), 0.6);
          const O = at(pos, [[rad, rc * 0.9 + L * s], [tan, wv * hw], [n, 0.03 * size - 0.2 * size * s * s + layer]]);
          const Bp = at(pos, [[n, rc * 0.45 + L * s * 0.78], [rad, rc * 0.95 + 0.06 * size * s], [tan, wv * hw * 0.55]]);
          let col = mixc(cream, white, Math.min(1, s * 1.6));
          if (Math.abs(wv) < 0.12) col = shade(col, 0.9);
          add(Bp, O, shade(col, lit * (k % 2 ? 0.93 : 1)), g, a0 + r() * 0.8, s * 0.3 + (k % 2) * 0.1, 5);
        }
      }
      const sun = hex('#f2c230'), deep = hex('#b4730c');
      for (let m = 0; m < 520; m++) {
        const a = r() * 6.283, q = Math.sqrt(r());
        const O = at(pos, [[along(u, w, a), q * rc], [n, 0.035 * size + 0.08 * size * (1 - q * q)]]);
        const spot = Math.sin(a * 13 + q * 21) > 0.55;
        add(O, O, shade(mixc(sun, deep, q * 0.7 + (spot ? 0.3 : 0)), 0.85 + 0.25 * (1 - q)), g, a0 + r() * 0.5, 0, 9);
      }
      sepals(pos, n, u, w, size * 0.6, g, a0);
    }

    /* --- Yeşillik: kubbenin kenarından taşan yapraklar --- */
    const leafA = hex('#264d2c'), leafB = hex('#5a9455');
    const long = kind === 'lale'; // lalenin uzun, kılıç gibi yaprakları
    for (let k = 0; k < 16; k++) {
      const th = (k / 16) * Math.PI * 2 + (r() - 0.5) * 0.2;
      const base = [Math.cos(th) * 0.78, 0.34 + r() * 0.2, Math.sin(th) * 0.7];
      const dir = norm([Math.cos(th) * 1.0, (long ? 0.9 : 0.45) + r() * 0.35, Math.sin(th) * 0.9]);
      const side = norm(cross(dir, [0, 1, 0]));
      const L = (long ? 0.55 : 0.38) + r() * 0.2, W = (long ? 0.07 : 0.09) + r() * 0.04;
      for (let m = 0; m < 360; m++) {
        const s = r(), wv = r() * 2 - 1;
        const hw = W * Math.sin(Math.PI * s) ** 0.8;
        const bend = -0.18 * s * s;
        const p = [base[0] + dir[0] * L * s + side[0] * wv * hw, base[1] + dir[1] * L * s + side[1] * wv * hw + bend, base[2] + dir[2] * L * s + side[2] * wv * hw - 0.04 * wv * wv];
        let col = mixc(leafA, leafB, 0.3 + 0.7 * (1 - Math.abs(wv)) * s);
        if (Math.abs(wv) < 0.08) col = mixc(col, hex('#a6c994'), 0.6);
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
        add(p, p, shade(hex('#fffaf2'), 0.8 + r() * 0.25), -1, 4.2 + r() * 1.2, 0, 9);
      }
    }

    return {
      n: P.G.length,
      S: Float32Array.from(P.S), B: Float32Array.from(P.B), O: Float32Array.from(P.O),
      C: Uint8Array.from(P.C), G: Int16Array.from(P.G), A: Float32Array.from(P.A), D: Float32Array.from(P.D), K: Uint8Array.from(P.K),
      heads, focus: TH.focus, fit: 1,
    };
  }

  /* --- Uğur böceği: kırmızı kanatlı, benekli; uçarken kanatlarını açar --- */
  function ladybug(seed = 3) {
    const r = rng(seed);
    const pts = [];
    const red = hex('#d3232f'), hi = hex('#ff6b5e'), ink = hex('#1b1416');
    // sağ kanat yarısı (sol yarısı aynası); x>0
    const spots = [[0.045, 0.03], [0.07, -0.025], [0.035, -0.055]];
    for (let m = 0; m < 900; m++) {
      const x = r() * 0.1, y = (r() * 2 - 1) * 0.085;
      if ((x / 0.1) ** 2 + (y / 0.085) ** 2 > 1) continue;
      let col = mixc(red, hi, Math.max(0, 0.6 - Math.hypot(x - 0.03, y - 0.04) * 8));
      if (spots.some(([sx, sy]) => Math.hypot(x - sx, y - sy) < 0.017)) col = ink;
      if (x < 0.006) col = ink; // kanatların birleştiği çizgi
      pts.push(x, y, ...col);
    }
    for (let m = 0; m < 160; m++) { // baş
      const a = r() * Math.PI, q = Math.sqrt(r()) * 0.045;
      pts.push(Math.abs(Math.cos(a) * q), 0.085 + Math.sin(a) * q * 0.75, ...ink);
    }
    pts.push(0.018, 0.115, 240, 236, 230); // gözler
    return Float32Array.from(pts);
  }

  return { build, ladybug, ez, cl, mix };
})();
if (typeof module !== 'undefined') module.exports = BuketLale;
