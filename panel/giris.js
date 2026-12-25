// Giriş, ilk kurulum ve davet. Şifre yok: cihazın Face ID, parmak izi ya da Windows Hello'su kullanılır.
const $ = (i) => document.getElementById(i), dugme = $("dugme");
const b64 = (b) => btoa(String.fromCharCode(...new Uint8Array(b))).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
const coz = (s) => Uint8Array.from(atob(s.replace(/-/g, "+").replace(/_/g, "/")), (c) => c.charCodeAt(0));
async function api(yol, v = {}) {
  const r = await fetch("/api/giris/" + yol, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(v) });
  const c = await r.json().catch(() => ({})); if (!r.ok) throw new Error(c.hata || "Bağlantı kurulamadı."); return c;
}
const cihaz = () => { const u = navigator.userAgent; return /iPhone/.test(u) ? "iPhone" : /iPad/.test(u) || (/Mac/.test(u) && navigator.maxTouchPoints > 1) ? "iPad" : /Android/.test(u) ? "Android" : /Windows/.test(u) ? "Windows" : /Mac/.test(u) ? "Mac" : "Cihaz"; };

async function gir() {
  const { secenek } = await api("baslat");
  const c = await navigator.credentials.get({ publicKey: { challenge: coz(secenek.challenge), rpId: secenek.rpId, userVerification: "required" } });
  await api("bitir", { id: c.id, istemci: b64(c.response.clientDataJSON), dogrulayici: b64(c.response.authenticatorData), imza: b64(c.response.signature) });
}
async function kaydol(davet) {
  const { secenek: s } = await api("kayit-baslat", { davet });
  const c = await navigator.credentials.create({ publicKey: { challenge: coz(s.challenge), rp: s.rp, user: { ...s.user, id: coz(s.user.id) }, pubKeyCredParams: [{ type: "public-key", alg: -7 }, { type: "public-key", alg: -257 }], authenticatorSelection: { residentKey: "required", userVerification: "required" }, attestation: "none" } });
  const r = c.response;
  await api("kayit-bitir", { davet, id: c.id, istemci: b64(r.clientDataJSON), dogrulayici: b64(r.getAuthenticatorData()), acik: b64(r.getPublicKey()), alg: r.getPublicKeyAlgorithm(), cihaz: cihaz() });
}

const parca = location.hash.slice(1); let is = gir;
if (parca) history.replaceState(null, "", location.pathname); // davet kodu geçmişte kalmasın
if (!window.PublicKeyCredential) { $("yazi").textContent = "Bu tarayıcı geçiş anahtarını desteklemiyor. Safari, Chrome ya da Edge'in güncel sürümüyle açın."; dugme.hidden = true; }
else if (parca === "kurulum") {
  $("yazi").textContent = "İlk yönetici kurulumu. Cloudflare'e yazdığınız kurulum anahtarını girin; sonra cihazınız yüzünüzü ya da parmak izinizi ister.";
  $("kurulum").hidden = false; dugme.textContent = "Kurulumu tamamla"; let davet;
  is = async () => { davet ||= (await api("kurulum", { ad: $("ad").value, anahtar: $("anahtar").value })).davet; await kaydol(davet); };
} else if (parca) {
  $("yazi").textContent = "VİTRUDİO paneline davet edildiniz. Bu cihazda bir geçiş anahtarı oluşturulacak; bundan sonra yüzünüz, parmak iziniz ya da cihaz şifrenizle gireceksiniz.";
  dugme.textContent = "Bu cihazı ekle"; is = () => kaydol(parca);
}
dugme.addEventListener("click", async () => {
  dugme.disabled = true; $("hata").hidden = true;
  try { await is(); location.replace("/panel/"); }
  catch (e) { $("hata").textContent = e.name === "NotAllowedError" ? "İşlem iptal edildi ya da süresi doldu. Yeniden deneyin." : e.message; $("hata").hidden = false; }
  dugme.disabled = false;
});
