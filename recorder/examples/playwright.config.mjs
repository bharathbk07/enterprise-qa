import { defineConfig } from 'playwright/test';
const outputDir = process.env.EQ_LAB_ARTIFACT_DIR;
if (!outputDir) throw new Error('This synthetic lab requires a new explicit artifact directory.');
export default defineConfig({
  testDir: '.', testMatch: 'checkout.spec.mjs',
  workers: 1, retries: 0, timeout: 15000, outputDir,
  reporter: [['json']],
  projects: [
    { name: 'api', grep: /API:/ },
    { name: 'ui', grep: /UI:/, use: { browserName:'chromium', headless:true, viewport:{width:980,height:600} } }
  ]
});
