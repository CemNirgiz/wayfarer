# Wayfarer (Astro)

Çok dilli (EN / RU / TR) seyahat rehberi. Statik site: sunucu gerekmez.

## Kurulum (kendi bilgisayarında)

1. Node.js 18.20 veya üstünü kur: https://nodejs.org
2. Bu klasörde terminal aç:

```bash
npm install
npm run dev
```

Tarayıcıda `http://localhost:4321` adresini aç. `/en/`, `/ru/`, `/tr/` adreslerine yönlenir.

## Yayına alma: GitHub Pages (otomatik)

`main` dalına her gönderimde `.github/workflows/deploy.yml` siteyi derleyip yayınlar.
Tek seferlik ayar: GitHub'da repo → Settings → Pages → Source: **GitHub Actions**.
Site `https://<kullanici>.github.io/<repo>/` adresinde açılır. Alt klasör ve alan adı
otomatik algılanır; `astro.config.mjs`'i elle değiştirmen gerekmez.

## Diğer seçenekler (ücretsiz)

```bash
npm run build
```

`dist/` klasörü oluşur.

- **Netlify:** `dist` klasörünü netlify.com/drop sayfasına sürükle-bırak.
- **Cloudflare Pages:** GitHub'a yükle, Build command: `npm run build`, Output: `dist`.

Ücretsiz planın ticari kullanım / affiliate şartlarını yayından önce kontrol et.

## Klasörler

```
src/data/cities.json      Ana sayfadaki şehir kartları ve filtre verisi
src/data/istanbul.json    İstanbul: duraklar, günler, yemek, alışveriş, bölgeler
src/data/visa.template.json  Vize verisi şablonu (henüz kullanılmıyor)
src/i18n/ui.ts            Arayüz metinleri (en, tr, ru)
src/pages/[lang]/         Ana sayfa ve şehir sayfası şablonu
src/layouts/Base.astro    Ortak üst ve alt kısım, dil değiştirici
src/styles/global.css     Renkler ve ortak stiller
```

## Notlar

- Sayfa içi linkleri her zaman `url()` yardımcısıyla yaz (`src/i18n/ui.ts`), yoksa alt klasörde kırılır.
- Harita kütüphanesi (Leaflet) npm paketi olarak projeye dahil; dış CDN'e bağımlı değil.
- `npm run dev` sırasında altta görünen koyu bar Astro geliştirme araç çubuğudur, yayında görünmez.

## Yeni şehir eklemek

1. `src/data/<sehir>.json` oluştur (istanbul.json ile aynı yapı).
2. `cities.json` içinde şehri `"live": true` yap.
3. `src/pages/[lang]/[city].astro` içindeki `guides` listesine ekle.

## Henüz yapılmayanlar

- Pasaport seçimi filtreyi etkilemiyor (vize verisi yok).
- Fiyatlar `[PRICE]` yer tutucu. Gerçek, tarihli veri ekle.
- Tur, araç kiralama, vize ve güvenlik bölümleri tasarımda var, kodda henüz yok.
- Rusça ve Türkçe metinleri ana dili konuşan biri kontrol etmeli.
- Koordinatlar yaklaşıktır, yayından önce haritada kontrol et.
