"use client";

import { Button } from "@/components/ui/button";
import { ArrowRight } from "lucide-react";

export default function Hero() {
  return (
    <section id ="hero" className="relative overflow-hidden">
      <div className="mx-auto flex min-h-[85vh] max-w-7xl flex-col items-center justify-center px-6 text-center">

        <span className="rounded-full border border-blue-500/30 bg-blue-500/10 px-4 py-2 text-sm text-blue-300">
          AI • Business Intelligence • Machine Learning
        </span>

        <h1 className="mt-8 text-6xl font-extrabold tracking-tight md:text-7xl">
          Decision<span className="text-blue-400">IQ</span>
        </h1>

        <h2 className="mt-6 max-w-4xl text-2xl font-semibold text-slate-300 md:text-4xl">
          AI-Powered Business Decision Intelligence Platform
        </h2>

        <p className="mt-8 max-w-3xl text-lg leading-8 text-slate-400">
          DecisionIQ transforms raw e-commerce data into actionable business
          insights using SQL, Python, Machine Learning, and interactive Power BI
          dashboards built on the Olist Brazilian E-Commerce dataset.
        </p>

        <div className="mt-10 flex flex-wrap justify-center gap-4">
          <Button size="lg" className="gap-2">
            Explore Dashboard
            <ArrowRight className="h-5 w-5" />
          </Button>

          <Button size="lg" variant="outline">
            GitHub Repository
          </Button>
        </div>

        <div className="mt-16 flex flex-wrap justify-center gap-8 text-center">
          <div>
            <h3 className="text-3xl font-bold text-blue-400">100K+</h3>
            <p className="text-slate-400">Orders Analysed</p>
          </div>

          <div>
            <h3 className="text-3xl font-bold text-blue-400">5</h3>
            <p className="text-slate-400">Interactive Dashboards</p>
          </div>

          <div>
            <h3 className="text-3xl font-bold text-blue-400">4</h3>
            <p className="text-slate-400">ML Models</p>
          </div>

          <div>
            <h3 className="text-3xl font-bold text-blue-400">20+</h3>
            <p className="text-slate-400">Business KPIs</p>
          </div>
        </div>

      </div>
    </section>
  );
}