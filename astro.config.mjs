import { defineConfig } from 'astro/config';

export default defineConfig({
  site: 'https://yachela.github.io',
  base: '/portfolio',
  output: 'static',
  markdown: {
    shikiConfig: {
      theme: 'github-dark',
    },
  },
});
