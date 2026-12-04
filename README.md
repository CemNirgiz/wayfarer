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
src/data/cities.json      Ana sayfadaki şehir kartları (countryCode vize için kullanılır)
src/data/istanbul.json    İstanbul: duraklar, günler, maliyet, ulaşım, güvenlik, etkinlikler,
                          kalacak yerler, turlar, araç kiralama
src/data/visa.json        Vize verisi (pasaport -> ülke). Boşsa "Henüz kontrol edilmedi" görünür
src/data/site.json        Sosyal medya linkleri
src/lib/guide.ts          Rehber listesi ve yardımcılar (yeni şehir buraya eklenir)
src/i18n/ui.ts            Arayüz metinleri (en, tr, ru)
src/components/           Harita/rota, sosyal medya bandı, şehir çizimi
src/pages/[lang]/         Ana sayfa, şehir sayfası ve gün sayfaları (/tr/istanbul/day-1/)
```

## Yeni şehir eklemek

1. `src/data/<sehir>.json` oluştur (istanbul.json ile aynı yapı).
2. `src/lib/guide.ts` içindeki `guides` listesine ekle.
3. `cities.json` içinde şehri `"live": true` yap.

## Affiliate linkleri

`istanbul.json` içinde `areas[].link`, `tours[].link` ve `car.link` alanları boş.
Link eklendiğinde kart tıklanabilir olur ve link `rel="sponsored"` ile işaretlenir.
Link yoksa "Rezervasyon linkleri yakında" yazar.

## Henüz yapılmayanlar

- `[PRICE]`, `[TIME]`, `[WHERE]` gibi yer tutucular: gerçek ve tarihli verilerle doldur.
- Vize verisi boş: resmî kaynaklardan doldur ve kontrol tarihini yaz.
- Güvenlik, etkinlik ve "bilmekte fayda var" bilgilerini yayından önce doğrula.
- Rusça ve Türkçe metinleri ana dili konuşan biri kontrol etmeli.
- Koordinatlar yaklaşıktır, yayından önce haritada kontrol et.
- Tasarımdaki KidZania kartı eklenmedi (açık olup olmadığı doğrulanamadı).
- Durak penceresindeki fotoğraf alanı eklenmedi (gerçek fotoğraf yok).
