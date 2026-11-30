// SPDX-License-Identifier: MIT
// Copyright (c) 2026 Pranjal Yadav <2k24.cs1l.2410719@gmail.com>

import React from "react";
import ReactDOM from "react-dom/client";
import "./globals.css";
import WarpToggleButton from "@/components/ui/warp-toggle-button";
import ArrowFillButton from "@/components/ui/arrow-fill-button";

function App() {
  const [warpConnected, setWarpConnected] = React.useState(false);

  return (
    <div className="min-h-screen flex flex-col justify-between p-6 sm:p-12 max-w-4xl mx-auto">
      <header className="flex flex-col sm:flex-row items-center justify-between gap-4 border-b border-white/10 pb-6">
        <div className="flex items-center gap-3">
          <img
            src="/assets/icons/zero-trust-orange.svg"
            alt="Cloudflare WARP Icon"
            className="w-10 h-10"
          />
          <div>
            <h1 className="text-xl font-bold tracking-tight">Cloudflare WARP Linux GUI</h1>
            <p className="text-xs text-neutral-400">Interactive Component Showcase • Built by Pranjal Yadav</p>
          </div>
        </div>
        <div className="flex items-center gap-3">
          <a
            href="https://github.com/pranjal2410719/cloudflare-warp-gui"
            target="_blank"
            rel="noreferrer"
            className="text-xs px-3 py-1.5 rounded-lg border border-white/15 bg-white/5 hover:bg-white/10 transition-colors"
          >
            GitHub Repository
          </a>
        </div>
      </header>

      <main className="my-12 space-y-12">
        <section className="text-center space-y-4">
          <span className="text-xs uppercase tracking-widest font-semibold px-3 py-1 rounded-full bg-orange-500/10 text-orange-400 border border-orange-500/20">
            UI Architecture
          </span>
          <h2 className="text-3xl font-extrabold tracking-tight sm:text-4xl">
            Modern Zero Trust Experience
          </h2>
          <p className="text-sm text-neutral-400 max-w-lg mx-auto">
            This component library powers both the native GTK 4 / Libadwaita Cairo renderer
            and web showcases, featuring Hyperiux-style dynamic arrow-fill toggle animations.
          </p>
        </section>

        <section className="grid grid-cols-1 md:grid-cols-2 gap-8 items-center">
          <div className="flex flex-col items-center justify-center p-8 rounded-2xl bg-neutral-900/60 border border-white/10 backdrop-blur-md">
            <span className="text-xs uppercase font-medium text-neutral-400 mb-4">
              WARP Toggle Controller
            </span>
            <WarpToggleButton
              initialConnected={warpConnected}
              onToggle={(connected) => setWarpConnected(connected)}
            />
          </div>

          <div className="flex flex-col items-center justify-center p-8 rounded-2xl bg-neutral-900/60 border border-white/10 backdrop-blur-md space-y-6">
            <span className="text-xs uppercase font-medium text-neutral-400">
              Hyperiux Arrow Fill Button
            </span>
            <ArrowFillButton
              btnText="Explore Repository"
              href="https://github.com/pranjal2410719/cloudflare-warp-gui"
              target="_blank"
              rel="noreferrer"
              className="text-base px-8 py-3.5 shadow-md"
            />
            <p className="text-xs text-neutral-500 text-center">
              Hover to trigger dynamic radial ink expansion
            </p>
          </div>
        </section>
      </main>

      <footer className="pt-6 border-t border-white/10 text-center text-xs text-neutral-500 space-y-2">
        <p>
          Cloudflare WARP GUI &copy; 2026{" "}
          <a
            href="https://github.com/pranjal2410719"
            target="_blank"
            rel="noreferrer"
            className="text-neutral-300 underline hover:text-white"
          >
            Pranjal Yadav
          </a>
          . Licensed under MIT.
        </p>
        <p>Canonical repository: pranjal2410719/cloudflare-warp-gui</p>
      </footer>
    </div>
  );
}

ReactDOM.createRoot(document.getElementById("root")!).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>
);
