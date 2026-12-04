import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';

// SITE ve BASE_PATH, GitHub Actions tarafından otomatik verilir (.github/workflows/deploy.yml).
// Yerelde ikisi de boş kalır ve site http://localhost:4321/ adresinde çalışır.
// Kendi alan adını bağladığında hiçbir şeyi değiştirmen gerekmez.
const base = (process.env.BASE_PATH || '/').replace(/\/?$/, '/');

export default defineConfig({
  site: process.env.SITE || 'https://example.com',
  base,
  trailingSlash: 'always',
  integrations: [
    sitemap({
      // Yönlendirme sayfası ve 404 site haritasına girmez
      filter: (page) => {
        const path = new URL(page).pathname;
        return path !== base && !path.endsWith('/404/');
      },
      i18n: { defaultLocale: 'en', locales: { en: 'en', tr: 'tr', ru: 'ru' } },
    }),
  ],
});
