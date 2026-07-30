"use client";

import { Button } from "@/components/ui/button";

export default function Navbar() {
  return (
    <nav className="sticky top-0 z-50 border-b border-slate-800 bg-slate-950/90 backdrop-blur">
      <div className="mx-auto flex h-16 max-w-7xl items-center justify-between px-6">
        <h1 className="text-2xl font-bold text-blue-400">
          DecisionIQ
        </h1>

        <div className="flex items-center gap-4">
          <a href="#decision-center" className="hover:text-blue-400">
            Dashboard
          </a>

          <a href="#ml" className="hover:text-blue-400">
            AI Models
          </a>

          <a href="#tech-stack" className="hover:text-blue-400">
            Tech Stack
          </a>

          <button
  onClick={() =>
    window.open(
      "https://github.com/niyati0505/DecisionIQ",
      "_blank"
    )
  }
  className="rounded-xl bg-slate-800 px-5 py-3 font-semibold text-white transition hover:bg-slate-700"
>
  GitHub
</button>
        </div>
      </div>
    </nav>
  );
}