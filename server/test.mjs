// node --test server/test.mjs
import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import { ueEsles } from "./urun-esles.mjs";
import worker, { enIyi, fotoSec } from "./index.mjs";

const u = (marka, ad, kind) => ({ brand: marka, name: ad, kind });
const ESIK = 0.55;
// Mağazalarda gerçekten görülen başlıklar
const AYNI = [
  [u("CeraVe", "Moisturising Cream"), "CeraVe", "CeraVe Moisturizing Cream for Normal to Dry Skin, 16 oz"],
  [u("CeraVe", "Hydrating Facial Cleanser"), "CeraVe", "Hydrating Cleanser 236ml"],
  [u("The Ordinary", "Niacinamide 10% + Zinc 1%"), "The Ordinary", "The Ordinary Niacinamide 10% + Zinc 1% Serum"],
  [u("The Ordinary", "Retinol 0.2% in Squalane"), "The Ordinary", "The Ordinary Retinol 0.2% in Squalane 30ml"],
  [u("La Roche-Posay", "Anthelios UVMune 400 Fluid SPF50+"), "La Roche-Posay", "Anthelios UVMUNE 400 Invisible Fluid SPF 50+"],
  [u("La Roche-Posay", "Toleriane Double Repair Moisturizer"), "La Roche-Posay", "La Roche-Posay Toleriane Double Repair Face Moisturizer – Fragrance-Free, Oil-Free Hydration"],
  [u("Olaplex", "No. 3 Hair Perfector"), "OLAPLEX", "Nº.3 Hair Perfector"],
  [u("Matrix", "So Silver Shampoo"), "Matrix", "Matrix Total Results Color Obsessed So Silver Neutralizing Shampoo 300ml"],
  [u("Briogeo", "Don't Despair, Repair! Deep Conditioning Mask"), "Briogeo", "Briogeo Don’t Despair, Repair!™ Deep Conditioning Hair Mask 8 oz"],
  [u("Giorgio Armani Beauty", "Luminous Silk Foundation"), "Armani Beauty", "Luminous Silk Foundation"],
  [u("Maybelline", "Lash Sensational Sky High"), "Maybelline New York", "Lash Sensational Sky High Mascara Very Black"],
  [u("Kérastase", "Nutritive 8H Magic Night Serum"), "Kerastase", "Kérastase Nutritive 8H Magic Night Overnight Hair Serum for Dry Hair"],
  [u("Dr. Althea", "Aqua Marine Watery Cream"), "Dr.Althea", "Dr. Althea Aqua Marine Watery Cream 50ml"],
  [u("IT Cosmetics", "Your Skin But Better CC+ Cream SPF 50+"), "IT Cosmetics", "Your Skin But Better CC+ Cream with SPF 50+"],
  [u("Fenty Beauty", "Killawatt Freestyle Highlighter"), "Fenty Beauty by Rihanna", "Killawatt Freestyle Highlighter — Trophy Wife"],
  [u("Charlotte Tilbury", "Matte Revolution Lipstick, Pillow Talk"), "Charlotte Tilbury", "Matte Revolution Lipstick - Pillow Talk"],
  [u("Paula's Choice", "Skin Perfecting 2% BHA Liquid Exfoliant"), "Paula's Choice", "SKIN PERFECTING 2% BHA Liquid Exfoliant"],
  [u("Bioderma", "Sensibio H2O"), "Bioderma", "Bioderma Sensibio H2O Micellar Water 500 ml"],
  [u("Milk Makeup", "Hydro Grip Primer"), "Milk Makeup", "Hydro Grip Hydrating Primer"],
  [u("Clinique", "Moisture Surge 100H Auto-Replenishing Hydrator"), "Clinique", "Moisture Surge 100H Auto-Replenishing Hydrator Moisturizer, 2.5-oz."],
  [u("Estée Lauder", "Double Wear Stay-in-Place Foundation"), "Estee Lauder", "Double Wear Stay-in-Place Makeup Foundation SPF 10"],
  [u("Drunk Elephant", "Protini Polypeptide Cream"), "Drunk Elephant", "Protini Polypeptide Cream by Drunk Elephant – 1.69 oz Unisex Firming Moisturizer"],
  [u("Benefit", "The POREfessional Face Primer"), "Benefit Cosmetics", "Benefit Cosmetics the POREfessional Pore Minimizing Face Primer 0.75 Ounce"],
  [u("e.l.f.", "Camo CC Cream"), "e.l.f. Cosmetics", "Camo CC Cream"],
  [u("Maybelline", "Fit Me Loose Finishing Powder"), "Maybelline", "Maybelline, Fit Me®, Loose Finishing Powder, 15 Light, 0.7 oz (20 g)"],
  [u("SheaMoisture", "Coconut & Hibiscus Curl Enhancing Smoothie"), "SheaMoisture", "Shea Moisture Coconut & Hibiscus Curl Enhancing Smoothie 12 oz"],
  [u("Blinc", "Tubing Mascara Amplified"), "blinc", "Amplified TUBING™ Mascara"],
  [u("wet n wild", "MegaGlo Highlighting Powder"), "wet n wild", "wet n wild, MegaGlo, Highlighting Powder, 319B Blossom Glow, 0.19 oz"],
  [u("Laura Mercier", "Translucent Loose Setting Powder"), "Laura Mercier", "Translucent Loose Setting Powder - Honey"],
  [u("Avène", "Cicalfate+ Restorative Protective Cream"), "Eau Thermale Avène", "Avene Cicalfate Plus Restorative Protective Cream 1.3 fl oz"],
  [u("Glossier", "Perfecting Skin Tint"), "Glossier", "Perfecting Skin Tint"],
  [u("Huda Beauty", "Easy Bake Loose Baking & Setting Powder"), "HUDA BEAUTY", "Easy Bake Loose Baking & Setting Powder Banana Bread"],
  [u("Rare Beauty", "Soft Pinch Liquid Blush"), "Rare Beauty by Selena Gomez", "Rare Beauty Joy Soft Pinch Liquid Blush – Buildable Color, Matte or Dewy Finish"],
  [u("Clinique", "Take The Day Off Cleansing Balm"), "Clinique", "Take The Day Off Cleansing Balm Makeup Remover"],
  [u("Nivea", "Creme"), "NIVEA", "Nivea Creme Tin 150ml"],
];
const FARKLI = [
  [u("Paula's Choice", "Skin Perfecting 2% BHA Liquid Exfoliant"), "Paula's Choice", "Skin Perfecting 6% Mandelic Acid + 2% Lactic Acid Liquid Exfoliant"],
  [u("Paula's Choice", "Skin Perfecting 2% BHA Liquid Exfoliant"), "Paula's Choice", "Weightless Body Treatment 2% BHA"],
  [u("La Roche-Posay", "Toleriane Double Repair Moisturizer"), "La Roche-Posay", "Toleriane Double Repair Face Moisturizer UV SPF 30"],
  [u("La Roche-Posay", "Toleriane Double Repair Moisturizer"), "La Roche-Posay", "Toleriane Double Repair Matte Face Moisturizer", "belirsiz"],
  [u("The Ordinary", "Retinol 0.2% in Squalane"), "The Ordinary", "The Ordinary Retinol 0.5% in Squalane 30ml"],
  [u("The Ordinary", "Retinol 0.2% in Squalane"), "The Ordinary", "The Ordinary Retinol 1% in Squalane 30ml"],
  [u("Olaplex", "No. 3 Hair Perfector"), "Olaplex", "No.4 Bond Maintenance Shampoo"],
  [u("Olaplex", "No. 3 Hair Perfector"), "Olaplex", "No. 3 Hair Perfector Set"],
  [u("Matrix", "So Silver Shampoo"), "Matrix", "Matrix Total Results So Silver Conditioner 300ml"],
  [u("Lancôme", "Teint Idole Ultra Wear Foundation"), "Lancôme", "Teint Idole Ultra Wear All Over Concealer"],
  [u("Neutrogena", "Hydro Boost Water Gel"), "Neutrogena", "Hydro Boost Cleanser Water Gel"],
  [u("Garnier", "Fructis Hair Food Banana Mask"), "Garnier", "Fructis Hair Food Banana Shampoo"],
  [u("Too Faced", "Hangover Primer"), "Too Faced", "Hangover Wash The Day Away Cleanser"],
  [u("Moroccanoil", "Treatment Original"), "Moroccanoil", "Moroccanoil Treatment Light"],
  [u("IT Cosmetics", "Your Skin But Better CC+ Cream SPF 50+"), "IT Cosmetics", "CC+ Cream Natural Matte Foundation with SPF 40"],
  [u("CeraVe", "Moisturising Cream"), "Cetaphil", "Cetaphil Moisturizing Cream"],
  [u("Charlotte Tilbury", "Charlotte's Magic Cream"), "Charlotte Tilbury", "Charlotte's Magic Body Cream"],
  [u("Charlotte Tilbury", "Charlotte's Magic Cream"), "Charlotte Tilbury", "Charlotte's Magic Cream Refill"],
  [u("Blinc", "Tubing Mascara Amplified"), "blinc", "Original TUBING™ Mascara"],
  [u("Rare Beauty", "Soft Pinch Liquid Blush"), "Rare Beauty", "Soft Pinch Matte Bouncy Blush"],
  [u("Rare Beauty", "Soft Pinch Liquid Blush"), "Rare Beauty", "Rare Beauty Soft Pinch Cheek & Lip Trio"],
  [u("Fenty Beauty", "Pro Filt'r Soft Matte Longwear Foundation"), "Fenty Beauty", "Pro Filt'r Soft Matte Powder Foundation"],
  [u("Charlotte Tilbury", "Charlotte's Magic Cream"), "Charlotte Tilbury", "Charlotte's Magic Water Cream"],
  [u("Clinique", "Moisture Surge 100H Auto-Replenishing Hydrator"), "Clinique", "Moisture Surge Eye 96-Hour Hydro Filler Concentrate"],
  [u("Maybelline", "Fit Me Matte + Poreless Foundation"), "Maybelline", "Maybelline Fit Me Dewy + Smooth Foundation 220"],
  [u("e.l.f.", "Camo CC Cream"), "e.l.f.", "Hydrating Camo Concealer"],
  [u("Estée Lauder", "Double Wear Stay-in-Place Foundation"), "Estee Lauder", "Double Wear Sheer Long-Wear Foundation"],
  [u("Kérastase", "Nutritive 8H Magic Night Serum"), "Kérastase", "Nutritive Nectar Thermique"],
  [u("Dr. Althea", "Aqua Marine Watery Cream"), "Dr. Althea", "Dr. Althea 345 Relief Cream"],
  [u("Glossier", "Cloud Paint"), "Glossier", "Cloud Paint Duo"],
];
test("aynı ürünün farklı yazılışları tutar", () => {
  const k = AYNI.filter(([a, m, t]) => ueEsles(a, { title: t, brands: [{ name: m }] }) < ESIK).map((e) => e[2]);
  assert.deepEqual(k, []);
});
test("benzer ama başka ürünler elenir", () => {
  const k = FARKLI.filter(([a, m, t, b]) => !b && ueEsles(a, { title: t, brands: [{ name: m }] }) >= ESIK).map((e) => e[0].name + " ← " + e[2]);
  assert.deepEqual(k, []);
});
test("katalogdaki ürünler birbirine karışmaz", () => {
  const kat = fs.readFileSync(new URL("../dev/catalog26.txt", import.meta.url), "utf8").split("\n").filter((l) => l.trim() && l[0] !== "#").map((l) => l.split("|").map((e) => e.trim()));
  const kendi = [], karisan = [];
  for (const [b, n, k] of kat) {
    if (ueEsles(u(b, n, k), { title: `${b} ${n}`, brands: [{ name: b }] }) < ESIK) kendi.push(`${b} ${n}`);
    for (const [b2, n2] of kat) if ((b !== b2 || n !== n2) && ueEsles(u(b, n, k), { title: `${b2} ${n2}`, brands: [{ name: b2 }] }) >= ESIK) karisan.push(`${b} ${n} ← ${b2} ${n2}`);
  }
  assert.deepEqual({ kendi, karisan }, { kendi: [], karisan: [] });
});

// Sahte KV ve sahte Channel3 ile uçtan uca
function kur(urunler) {
  const m = new Map();
  let arama = 0;
  globalThis.fetch = async (a, o = {}) => {
    a = String(a);
    if (a.endsWith("/v1/search")) {
      arama++;
      assert.equal(o.headers["x-api-key"], "gizli");
      return Response.json({ products: urunler });
    }
    const p = a.match(/\/v1\/products\/(\w+)$/);
    if (p) { const e = urunler.find((e) => e.id === p[1]); return e ? Response.json(e) : new Response("", { status: 404 }); }
    return new Response("resim:" + a, { headers: { "content-type": "image/webp" } });
  };
  const env = { CHANNEL3_API_KEY: "gizli", ALLOWED_ORIGIN: "https://adorn.test", GUNLUK_ARAMA: "2", URUN: { get: async (k) => m.get(k) ?? null, put: async (k, v) => void m.set(k, v) } };
  const git = (yol, o = "https://adorn.test") => worker.fetch(new Request("https://foto.test" + yol, { headers: { origin: o } }), env, { waitUntil() {} });
  return { git, say: () => arama };
}
const R = (id, title, img) => ({ id, title, brands: [{ id: "b", name: "CeraVe" }], images: img });
const URUN = [
  R("a1", "CeraVe Moisturizing Cream Gift Set", [{ url: "https://x.test/set.jpg", is_main_image: true }]),
  R("a2", "CeraVe Moisturizing Cream 16 oz", [{ url: "https://x.test/manken.jpg", shot_type: "on_model", is_main_image: true }, { url: "https://x.test/h.jpg", cleaned_url: "https://x.test/temiz.webp", shot_type: "hero" }]),
];
test("doğru ürünün temiz zeminli fotoğrafı gelir, ikinci istek arama harcamaz", async () => {
  const s = kur(URUN);
  const y = "/api/product-image?brand=CeraVe&name=Moisturising%20Cream";
  const j = await (await s.git(y)).json();
  assert.equal(j.id, "a2");
  await s.git(y);
  assert.equal(s.say(), 1);
  const f = await s.git(new URL(j.url).pathname);
  assert.equal(await f.text(), "resim:https://x.test/temiz.webp");
  assert.equal(f.headers.get("access-control-allow-origin"), "https://adorn.test");
});
test("izinsiz kaynak, günlük sınır ve bilinmeyen ürün", async () => {
  const s = kur(URUN);
  const y = (n) => "/api/product-image?brand=CeraVe&name=" + encodeURIComponent(n);
  assert.equal((await s.git(y("Moisturising Cream"), "https://kotu.test")).status, 403);
  assert.equal((await (await s.git(y("Eye Repair Cream"))).json()).id, null);
  await s.git(y("Foaming Cleanser"));
  assert.equal((await s.git(y("SA Cleanser"))).status, 503);
  assert.equal(s.say(), 2);
  assert.equal((await s.git("/api/product-image/yok")).status, 404);
});
test("yalnızca mankenli fotoğrafı olan ürün seçilmez", () => {
  const e = R("m", "CeraVe Moisturizing Cream", [{ url: "https://x.test/m.jpg", shot_type: "on_model" }]);
  assert.equal(fotoSec(e), "");
  assert.equal(enIyi(u("CeraVe", "Moisturising Cream"), [e]), null);
});
