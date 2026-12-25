import tailwindcss from "@tailwindcss/vite";
import react from "@vitejs/plugin-react";
import { defineConfig } from "vite";

// The reference answers are read straight from ../data, outside this folder.
export default defineConfig({
  base: "./", // GitHub Pages serves the app from /benslens/
  plugins: [react(), tailwindcss()],
  server: {
    fs: { allow: [".", "../data/gold", "../data/labels/automatic", "../data/caveats.json", "../data/listed.json", "../data/document_dates.json", "../data/baseline"] },
    proxy: { "/chat": "http://127.0.0.1:8000" }, // the agent runs in the backend (make up)
  },
});
