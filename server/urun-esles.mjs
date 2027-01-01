// Ürün eşleme: aranan marka + ad ile bulunan ürün başlığı gerçekten aynı ürün mü?
// Hem sunucu (server/index.mjs) hem uygulama (dev/patches57.py bu dosyayı gömer) aynı kuralları kullanır.
// İlke: emin değilsek fotoğraf yok. Yanlış ürünün fotoğrafı, harf rozetinden kötüdür.

export function ueNorm(s) {
  return String(s || "")
    .toLowerCase()
    .replace(/ı/g, "i")
    .replace(/[™®©]/g, "")
    .normalize("NFKD")
    .replace(/[\u0300-\u036f]/g, "")
    .replace(/[’'`´]/g, "")
    .replace(/(\d)[.,](\d)/g, "$1p$2") // 0.2 ile 2 karışmasın
    .replace(/spf ?(\d+)/g, "spf $1 ")
    .replace(/[^\p{L}\p{N}]+/gu, " ")
    .trim();
}
// Farklı mağazaların farklı yazdığı aynı sözcükler
const UE_ES = {
  moisturising: "moisturizing", moisturiser: "moisturizer", colour: "color", mask: "masque", perfector: "perfecting",
  lotion: "milk", lait: "milk", creme: "cream", gel: "gel", hydrator: "moisturizer", repairing: "restorative",
  liquid: "fluid", lengthening: "lengths", years: "", no: "", number: "", n: "",
};
const UE_BOS = new Set("the a an of by and with for de la le et in to new nib authentic original formula facial face skin product ml oz fl g gr gram lt liter litre pack count ct size fragrance free women men unisex all types type makeup plus".split(" "));
// Marka adının ayırt etmeyen parçaları
const UE_MARKA_BOS = new Set("beauty cosmetics cosmetic paris new york professional professionals makeup skincare skin hair london milano inc official by rihanna selena gomez co laboratoires laboratoire dermatologique".split(" "));
// Ürünün türü: adda yazan tür başlıkta da olmalı
const UE_TUR = {
  shampoo: "shampoo", conditioner: "conditioner", mascara: "mascara", foundation: "foundation", concealer: "concealer",
  primer: "primer", powder: "powder", blush: "blush", bronzer: "bronzer", highlighter: "highlighter", lipstick: "lipstick",
  gloss: "gloss", eyeliner: "liner", liner: "liner", eyeshadow: "eyeshadow", toner: "toner", serum: "serum",
  cleanser: "cleanser", cleansing: "cleanser", wash: "cleanser", exfoliant: "exfoliant", masque: "masque", sunscreen: "spf",
  deodorant: "deodorant", perfume: "perfume", parfum: "perfume", palette: "palette", brush: "brush", remover: "remover",
  spray: "spray", scrub: "scrub", booster: "booster", essence: "essence", tint: "tint", balm: "balm",
  cream: "cream", moisturizer: "cream", moisturizing: "cream", milk: "cream",
};
// Başlıkta olup adda yoksa başka bir sürüm demektir
const UE_SURUM = new Set("set kit duo trio bundle sample refill refillable mini travel spf uv tinted light lite rich extra body eye lip brow hand baby kids men oily dry mineral waterproof matte dewy satin powder stick pen palette case empty tester dupe compatible intense amplified night day".split(" "));
// Türü söyleyen sözcük sürüm sözcüğüyse iki kez sayılmaz; ayrıca çoğu mağaza bunları açıklama olarak yazar
const UE_ACIKLAMA = new Set("oily dry day night matte rich light men intense dewy satin".split(" "));
// Eksik ya da araya girmiş olması ürünü değiştirmeyen tanıtım sözcükleri. Listede olmayan bir sözcük
// (ör. "firework", "sky high", "vinyl") ürünün adıdır: eksikse ya da araya girmişse başka ürün sayılır.
const UE_YUMUSAK = new Set("hair water fluid micellar deep neutralizing invisible overnight daily oil restorative protective hydrating moisturizing moisturizer soothing gentle smoothing purifying foaming pore minimizing refining treatment lightweight buildable coverage longwear lasting long loose broad spectrum acid anti aging ageing auto replenishing concentre concentrate classic universal volumizing volume lengths nourishing repair intensive".split(" "));
const UE_TENLI = new Set(["foundation", "concealer", "powder", "tint", "blush"]);

function ueKok(t) {
  return t in UE_ES ? UE_ES[t] : t;
}
function ueKelime(s) {
  return ueNorm(s)
    .replace(/\b(\d+(?:p\d+)?) ?(ml|oz|fl oz|floz|g|gr|lt|l|cl|ct|count|pack)\b/g, " ") // ambalaj boyu
    .split(" ")
    .map(ueKok)
    .filter((t) => t && !UE_BOS.has(t));
}
export function ueMarka(a, b) {
  const ay = (s) => {
    const t = ueNorm(s).split(" ").filter(Boolean);
    const k = t.filter((e) => !UE_MARKA_BOS.has(e));
    return k.length ? k : t;
  };
  const x = ay(a), y = ay(b);
  if (!x.length || !y.length) return false;
  if (x.join("") === y.join("")) return true;
  const [k, u] = x.length <= y.length ? [x, y] : [y, x];
  return k.join("").length > 2 && k.every((e) => u.includes(e));
}
// 0: aynı ürün değil; 0-1: ne kadar emin
export function ueEsles(aranan, bulunan) {
  const markalar = [].concat(bulunan.brands || bulunan.brand || []).map((e) => (e && e.name) || e).filter(Boolean);
  const baslik = ueNorm(bulunan.title);
  const marka = ueNorm(aranan.brand);
  if (marka) {
    const bas = baslik.split(" ").slice(0, 6).join(" ");
    if (!(markalar.length ? markalar.some((m) => ueMarka(marka, m)) : ueMarka(marka, bas))) return 0;
  }
  const mk = new Set([marka, ...markalar.map(ueNorm)].join(" ").split(" ").map(ueKok));
  const ad = ueKelime(aranan.name).filter((t) => !mk.has(t));
  const at = new Set(ad.length ? ad : ueKelime(aranan.name));
  const bt = new Set(ueKelime(bulunan.title));
  if (!at.size) return 0;
  const bitisik = [...bt].join("");
  const var_ = (t) => bt.has(t) || (t.length > 4 && bitisik.includes(t));
  // Sayılar (No. 3, %2, SPF 50, 0.2) tutmak zorunda
  for (const t of at) if (/\d/.test(t) && !var_(t)) return 0;
  const sayi = (s) => new Set([...String(s || "").toLowerCase().matchAll(/(\d+(?:[.,]\d+)?) ?%|\bspf ?(\d+)|\bn[o°º]\.? ?(\d+)\b/g)].map((m) => m[1] || m[2] || m[3]));
  const as = sayi(aranan.name);
  if (as.size) for (const e of sayi(bulunan.title)) if (!as.has(e) && !at.has(ueNorm(e))) return 0;
  // Tür: adda ya da bilinen türde geçen, başlıktaki türle çelişmemeli
  const tur = (k) => new Set([...k].map((t) => UE_TUR[t]).filter(Boolean));
  const aT = tur(at), bT = tur(bt), kT = tur(ueKelime(aranan.kind));
  if (aT.size) {
    for (const t of aT) if (!bT.has(t) && (bT.size || aT.size === 1)) return 0;
  } else if (kT.size && bT.size && ![...kT].some((t) => bT.has(t))) return 0;
  // Sürüm: set, mini, SPF'li, yedek…
  const tam = new Set([...at, ...ueKelime(aranan.kind), ...(aranan.kind ? ueNorm(aranan.kind).split(" ") : [])]);
  let ceza = 0;
  for (const t of bt) {
    if (!UE_SURUM.has(t) || tam.has(t) || mk.has(t)) continue;
    // Fondötende SPF çoğu zaman yalnızca başlıkta yazar; krem ve losyonda ise ayrı üründür
    if (t === "spf" && ["foundation", "concealer"].some((e) => bT.has(e))) { ceza += 0.05; continue; }
    if (t === "light" && ![...bT].some((e) => UE_TENLI.has(e))) return 0;
    if (UE_ACIKLAMA.has(t)) ceza += 0.05;
    else if (UE_TUR[t] && aT.has(UE_TUR[t])) continue;
    else if (t === "mini" || t === "travel") ceza += 0.12;
    else return 0;
  }
  if (/\b(bundle|set of|pack of \d|\d ?x ?\d+ ?ml)\b/.test(baslik)) return 0;
  // Ayırt edici sözcüklerin hepsi başlıkta olmalı (uzun adlarda biri eksik olabilir)
  const yumusak = (t) => UE_YUMUSAK.has(t) || !!UE_TUR[t];
  const ayirt = [...at].filter((t) => !yumusak(t));
  const eksik = ayirt.filter((t) => !var_(t)).length;
  if (eksik > (ayirt.length >= 6 ? 1 : 0)) return 0;
  const tutan = [...at].filter(var_).length / at.size;
  if (tutan < 0.6) return 0;
  // Adın arasına giren yabancı sözcük başka ürünü gösterir ("Lash Sensational [Sky High] Mascara")
  const dizi = ueKelime(bulunan.title).filter((t) => !mk.has(t));
  const yer = dizi.map((t, i) => (at.has(t) ? i : -1)).filter((i) => i >= 0);
  const bas = at.size < 3 ? 0 : yer[0];
  for (let i = bas; i < yer[yer.length - 1]; i++) {
    const t = dizi[i];
    if (at.has(t) || tam.has(t) || /\d/.test(t) || (UE_YUMUSAK.has(t) && t !== "water" && t !== "oil")) continue;
    if (aT.size ? aT.has(UE_TUR[t]) : false) continue;
    return 0;
  }
  const fazla = [...bt].filter((t) => !at.has(t) && !mk.has(t) && !/\d/.test(t)).length;
  return Math.max(0.01, Math.min(1, tutan - ceza - Math.min(0.2, fazla * 0.02)));
}
