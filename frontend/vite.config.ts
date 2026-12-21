import tailwindcss from "@tailwindcss/vite";
import react from "@vitejs/plugin-react";
import { defineConfig } from "vite";

// The sample data is read straight from ../data/labels/claude, outside this folder.
export default defineConfig({
  plugins: [react(), tailwindcss()],
  server: { fs: { allow: [".", "../data/labels/claude"] } },
});
