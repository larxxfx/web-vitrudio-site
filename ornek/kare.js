// 3B sahnelerin önceden çizilmiş karelerini tek dosyadan okur ve sırası gelince çözer.
// Dosya düzeni: 4 bayt başlık uzunluğu, JSON başlık {n,w,h,b:[bayt sayıları]}, ardından WebP kareler.
// Kareler sıkıştırılmış durur, yalnızca yakındakiler çözülür; böylece telefonun belleği dolmaz.
window.Kareler = function (adres, sinir) {
  var k = this; k.bilgi = null; k.parca = []; k.acik = new Map(); k.sinir = sinir || 14; k.bekleyen = [];
  k.hata = null;
  k.bitti = fetch(adres).then(function (c) {
    if (!c.ok) throw new Error("kare dosyası " + c.status);
    var tampon = new Uint8Array(0), sira = 0, yer = 0;
    function ekle(p) { var y = new Uint8Array(tampon.length + p.length); y.set(tampon); y.set(p, tampon.length); tampon = y; ayir(); }
    function ayir() {
      if (!k.bilgi) {
        if (tampon.length < 4) return;
        var u = new DataView(tampon.buffer).getUint32(0, true);
        if (tampon.length < 4 + u) return;
        k.bilgi = JSON.parse(new TextDecoder().decode(tampon.subarray(4, 4 + u))); yer = 4 + u;
      }
      while (sira < k.bilgi.n && tampon.length >= yer + k.bilgi.b[sira]) {
        k.parca[sira] = new Blob([tampon.slice(yer, yer + k.bilgi.b[sira])], { type: "image/webp" });
        yer += k.bilgi.b[sira]; sira++;
      }
      if (yer > 262144) { tampon = tampon.slice(yer); yer = 0; }
      k.bekleyen = k.bekleyen.filter(function (b) { if (sira > b[0]) { b[1](); return false; } return true; });
    }
    if (!c.body || !c.body.getReader) return c.arrayBuffer().then(function (a) { ekle(new Uint8Array(a)); });
    var o = c.body.getReader();
    return (function oku() { return o.read().then(function (r) { if (r.done) return; ekle(r.value); return oku(); }); })();
  }).then(function () { if (!k.bilgi || k.parca.length < k.bilgi.n) throw new Error("kare dosyası eksik indi"); }).catch(function (e) { k.hata = e; k.bekleyen.forEach(function (b) { b[2](e); }); k.bekleyen = []; throw e; });
  k.bitti.catch(function () {});
};
Kareler.prototype.var = function (i) { return !!this.parca[i]; };
Kareler.prototype.bekle = function (i) {
  var k = this;
  if (k.parca[i]) return Promise.resolve();
  if (k.hata) return Promise.reject(k.hata);
  return new Promise(function (t, r) { k.bekleyen.push([i, t, r]); });
};
// i. kareyi çözülmüş olarak verir; hazır değilse null döner ve çözmeyi başlatır.
Kareler.prototype.al = function (i) {
  var k = this, a = k.acik.get(i);
  if (a) { if (a.resim) { k.acik.delete(i); k.acik.set(i, a); } return a.resim || null; }
  if (!k.parca[i]) return null;
  a = { resim: null }; k.acik.set(i, a);
  a.soz = createImageBitmap(k.parca[i]).then(function (r) { if (a.birak) r.close(); else a.resim = r; return r; }, function (h) { if (k.acik.get(i) === a) k.acik.delete(i); throw h; });
  a.soz.catch(function () {});
  if (k.acik.size > k.sinir) {
    var ilk = k.acik.keys().next().value, e = k.acik.get(ilk);
    k.acik.delete(ilk); e.birak = true; if (e.resim) e.resim.close();
  }
  return null;
};
Kareler.prototype.coz = function (i) {
  var k = this;
  return k.bekle(i).then(function () { var r = k.al(i); return r || k.acik.get(i).soz; });
};
