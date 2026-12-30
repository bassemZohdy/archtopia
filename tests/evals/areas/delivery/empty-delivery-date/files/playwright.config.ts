import { defineConfig } from "@playwright/test";

export default defineConfig({
  testDir: "./e2e",
  retries: 5,
  reporter: [["dot"]],
  use: { baseURL: "http://localhost:3000" },
});
