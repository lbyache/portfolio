import { defineConfig } from 'astro/config';

export default defineConfig({
  site: 'https://laurayachelini.dev',
  markdown: {
    shikiConfig: {
      theme: 'github-dark',
    },
  },
});
