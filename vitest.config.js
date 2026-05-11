import { defineConfig } from 'vitest/config';

export default defineConfig({
  test: {
    environment: 'jsdom',
    include: ['site/wiki/js/test/**/*.test.js', 'site/wiki/plugins/**/*.test.js'],
    globals: false,
  },
});
