import { defineConfig } from 'astro/config';

export default defineConfig({
  site: 'https://LauYache.github.io',
  base: '/portfolio',
  output: 'static',
  markdown: {
    shikiConfig: {
      theme: 'github-dark',
    },
  },
});
