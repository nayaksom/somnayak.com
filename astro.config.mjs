import { defineConfig } from 'astro/config';

export default defineConfig({
  site: 'https://somnayak.com',
  // Scripts stay in their own files, so the security rules in public/_headers can forbid inline ones.
  vite: { build: { assetsInlineLimit: 0 } },
});
