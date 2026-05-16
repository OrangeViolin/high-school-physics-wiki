import { defineConfig } from 'vitest/config';

export default defineConfig({
  test: {
    environment: 'jsdom',
    include: ['wiki/public/js/test/**/*.test.js', 'wiki/public/plugins/**/*.test.js'],
    globals: false,
  },
});
