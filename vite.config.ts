// SPDX-License-Identifier: MIT
// Copyright (c) 2026 Pranjal Yadav <2k24.cs1l.2410719@gmail.com>

import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";
import path from "path";

export default defineConfig({
  plugins: [react()],
  resolve: {
    alias: {
      "@": path.resolve(__dirname, "./"),
    },
  },
  build: {
    outDir: "dist-web",
    emptyOutDir: true,
  },
});
