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
src/data/cities.json        Ana sayfadaki şehir kartları (countryCode vize için kullanılır)
src/data/istanbul.json      Şehir rehberleri (ELLE DÜZENLEME: scripts/content/ içinden üretilir)
src/data/paris.json
src/data/visa.json          Vize verisi (pasaport -> ülke), kontrol tarihi ve resmî kaynaklar
src/data/site.json          Sosyal medya linkleri ve iletişim e-postası
src/lib/guide.ts            Rehber listesi ve yardımcılar (yeni şehir buraya eklenir)
src/i18n/ui.ts              Arayüz metinleri (en, tr, ru)
src/pages/[lang]/           Ana sayfa, şehir, gün sayfaları, hakkında/açıklama sayfası
scripts/content/            Şehir içerikleri (Python) -> src/data/*.json
scripts/illustrations.py    Çizimler -> public/img/<şehir>/*.svg
scripts/og-images.cjs       Paylaşım görselleri -> public/og*.png
```

## İçeriği güncellemek

```bash
python3 scripts/content/build.py
```

```bash
PYTHONPATH=scripts python3 scripts/illustrations.py
```

```bash
node scripts/og-images.cjs
```

İlki JSON verisini, ikincisi SVG çizimleri, üçüncüsü paylaşım görsellerini (Playwright gerekir) yeniden üretir.

## Yeni şehir eklemek

1. `scripts/content/<sehir>.py` oluştur (paris.py ile aynı yapı), `build.py` listesine ekle.
2. Çizimleri `scripts/illustrations.py` içine ekle (her durak ve yemek için bir SVG).
3. `src/lib/guide.ts` içindeki `guides` listesine ekle, `cities.json` içinde `"live": true` yap.

## Affiliate linkleri

`areas[].link` (Booking, semt filtreli), `tours[].link` (GetYourGuide) ve `car.link` (Discover Cars)
şu an genel linkler, affiliate kimliği yok. Programlara katıldıktan sonra kendi linklerinle değiştir.
Tüm dış ticari linkler `rel="sponsored noopener"` ile işaretlenir; açıklama sayfası `/<dil>/about/#affiliate`.

## Yayından önce kontrol

- Fiyatlar Aralık 2026 tarihli; TL fiyatları hızlı değişir, birkaç ayda bir güncelle (`checked` alanı).
- Vize verisi resmî ve ikincil kaynaklardan derlendi; yayından önce resmî sitelerden doğrula.
- Rusça ve Türkçe metinleri ana dili konuşan biri kontrol etmeli.
- Koordinatlar yaklaşıktır.
- Görseller özgün vektör çizimlerdir (fotoğraf değil); istersen gerçek fotoğraflarla değiştirebilirsin.
- GitHub Pages ticari kullanım için uygun değil: affiliate gelir başlamadan Cloudflare Pages'e taşı.
