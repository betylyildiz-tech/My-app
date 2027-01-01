// Adorn ürün fotoğrafı sunucusu (Cloudflare Workers; bağımlılık yok).
//   GET /api/product-image?brand=CeraVe&name=Moisturising%20Cream&kind=Moisturizer → {"id":"…","url":"…"} ya da {"id":null}
//   GET /api/product-image/<id> → fotoğrafın kendisi
// Ürünler Channel3 kataloğunda aranır (100 milyondan fazla ürün, zemini temizlenmiş kare fotoğraf).
// Eşleşen ürünün kimliği KV'de saklanır: bir ürün için tek arama ödenir, sonrası ücretsizdir.
// Anahtar (CHANNEL3_API_KEY) yalnızca burada durur. Kurulum: docs/URUN-FOTOGRAFLARI.md
import { ueNorm, ueEsles } from "./urun-esles.mjs";

const C3 = "https://api.trychannel3.com/v1";
const GUN = 86400;
const AYRINTI = new Set(["lifestyle", "on_model", "in_use", "detail", "size_chart", "product_information", "merchant_information", "scale_reference"]);

// Zemini temizlenmiş ana fotoğraf önce; yoksa düz ürün çekimi. Yaşam tarzı, mankenli ve ayrıntı çekimleri alınmaz.
export function fotoSec(urun) {
  const l = (urun.images || []).filter((e) => e && !AYRINTI.has(e.shot_type));
  const sira = (e) => (e.cleaned_url ? 0 : 2) + (e.is_main_image ? 0 : 1);
  const e = l.sort((a, b) => sira(a) - sira(b))[0];
  const u = e && (e.cleaned_url || e.url);
  return u && /^https:\/\//.test(u) ? u : "";
}

export function enIyi(aranan, urunler) {
  return (
    (urunler || [])
      .map((e, i) => ({ e, p: fotoSec(e) ? ueEsles(aranan, { title: e.title, brands: e.brands }) - i * 0.005 : 0 }))
      .filter((e) => e.p >= 0.55)
      .sort((a, b) => b.p - a.p)[0]?.e || null
  );
}

async function c3(env, yol, govde) {
  const r = await fetch(C3 + yol, {
    method: govde ? "POST" : "GET",
    headers: { "x-api-key": env.CHANNEL3_API_KEY, "content-type": "application/json" },
    body: govde && JSON.stringify(govde),
    signal: AbortSignal.timeout(8000),
  });
  if (r.status === 404 && !govde) return null;
  if (!r.ok) throw new Error(`channel3 ${r.status}`);
  return r.json();
}

// Ücretli arama sayısı günlük sınırı geçmez (KV'deki sayaç yaklaşıktır)
async function kotaVar(env) {
  const k = `kota:${new Date().toISOString().slice(0, 10)}`;
  const n = Number((await env.URUN.get(k)) || 0);
  if (n >= Number(env.GUNLUK_ARAMA || 30)) return false;
  await env.URUN.put(k, String(n + 1), { expirationTtl: 2 * GUN });
  return true;
}

async function ara(env, { brand, name, kind }) {
  const k = `urun:${ueNorm(brand)}|${ueNorm(name)}`.slice(0, 480);
  const eski = await env.URUN.get(k);
  if (eski !== null) return { id: eski || null };
  if (!(await kotaVar(env))) return { id: null, gecici: true };
  const d = await c3(env, "/search", {
    query: `${brand} ${name}`.trim(),
    limit: 20,
    // Yazıldığı gibi aranan ürün: stokta olmasa da fotoğrafı gösterilir
    filters: { availability: ["InStock", "OutOfStock"] },
    config: { country: env.ULKE || "US", language: "en" },
  });
  const u = enIyi({ brand, name, kind }, d.products);
  // Bulunan kimlik kalıcı; bulunamayan bir hafta sonra yeniden aranır
  await env.URUN.put(k, u ? u.id : "", u ? undefined : { expirationTtl: 7 * GUN });
  return { id: u ? u.id : null };
}

async function foto(env, id) {
  const u = await c3(env, `/products/${encodeURIComponent(id)}`);
  const adres = u && fotoSec(u);
  if (!adres) return null;
  const r = await fetch(adres, { signal: AbortSignal.timeout(8000) });
  const tur = r.headers.get("content-type") || "";
  if (!r.ok || !/^image\/(webp|png|jpe?g|avif)/.test(tur) || Number(r.headers.get("content-length") || 0) > 6e6) return null;
  return new Response(r.body, { headers: { "content-type": tur, "x-content-type-options": "nosniff", "cache-control": "public, max-age=21600" } });
}

export default {
  async fetch(req, env, ctx) {
    const url = new URL(req.url);
    const izinli = String(env.ALLOWED_ORIGIN || "").split(",").map((e) => e.trim()).filter(Boolean);
    const kaynak = req.headers.get("origin") || "";
    const cors = { "access-control-allow-origin": izinli.includes(kaynak) ? kaynak : izinli[0] || "null", vary: "Origin" };
    const json = (o, s = 200, bas = {}) => new Response(JSON.stringify(o), { status: s, headers: { "content-type": "application/json", ...cors, ...bas } });
    if (req.method !== "GET") return json({ code: "method" }, 405);
    const m = url.pathname.match(/^\/api\/product-image(?:\/([\w-]{1,80}))?$/);
    if (!m) return json({ code: "not_found" }, 404);
    try {
      if (m[1]) {
        // Yalnızca Channel3'teki bir ürünün fotoğrafı verilir; rastgele adres aktarılmaz
        const onbellek = globalThis.caches && caches.default;
        const anahtar = new Request(url.origin + url.pathname);
        let r = onbellek && (await onbellek.match(anahtar));
        if (!r) {
          r = await foto(env, m[1]);
          if (!r) return json({ code: "not_found" }, 404);
          if (onbellek) ctx.waitUntil(onbellek.put(anahtar, r.clone()));
        }
        r = new Response(r.body, r);
        for (const [a, b] of Object.entries(cors)) r.headers.set(a, b);
        return r;
      }
      if (!izinli.includes(kaynak)) return json({ code: "origin" }, 403);
      if (env.HIZ && !(await env.HIZ.limit({ key: req.headers.get("cf-connecting-ip") || "-" })).success) return json({ code: "rate" }, 429);
      const al = (k, n) => (url.searchParams.get(k) || "").trim().slice(0, n);
      const a = { brand: al("brand", 60), name: al("name", 140), kind: al("kind", 40) };
      if (!a.brand || !a.name) return json({ code: "bad_request" }, 400);
      const s = await ara(env, a);
      if (s.gecici) return json({ code: "quota" }, 503);
      return json({ id: s.id, url: s.id ? `${url.origin}/api/product-image/${encodeURIComponent(s.id)}` : "" }, 200, { "cache-control": "private, max-age=3600" });
    } catch (e) {
      console.error(String(e));
      return json({ code: "upstream" }, 502);
    }
  },
};
