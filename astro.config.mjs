import { defineConfig } from 'astro/config';

// SITE ve BASE_PATH, GitHub Actions tarafından otomatik verilir (.github/workflows/deploy.yml).
// Yerelde ikisi de boş kalır ve site http://localhost:4321/ adresinde çalışır.
// Kendi alan adını bağladığında hiçbir şeyi değiştirmen gerekmez.
export default defineConfig({
  site: process.env.SITE || 'https://example.com',
  base: process.env.BASE_PATH || '/',
  trailingSlash: 'always',
});
