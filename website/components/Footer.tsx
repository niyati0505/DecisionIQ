"use client";

import {
  ArrowUpRight,
  Mail,
  Globe,
  User,
} from "lucide-react";

import Link from "next/link";

export default function Footer() {
  return (
    <footer className="border-t border-slate-800 bg-slate-950">

      <div className="mx-auto max-w-7xl px-6 py-20">

        {/* CTA */}

        <div className="rounded-3xl border border-blue-500/20 bg-gradient-to-r from-blue-600/10 to-slate-900 p-10">

          <div className="flex flex-col gap-6 lg:flex-row lg:items-center lg:justify-between">

            <div>

              <h2 className="text-4xl font-bold text-white">
                Ready to Explore DecisionIQ?
              </h2>

              <p className="mt-4 max-w-2xl text-slate-400">
                An AI-powered Business Intelligence platform combining
                analytics, machine learning, and modern web technologies to
                transform business data into actionable insights.
              </p>

            </div>

            <a
              href="#hero"
              className="inline-flex items-center gap-2 rounded-xl bg-blue-600 px-6 py-3 font-semibold text-white transition hover:bg-blue-500"
            >
              Back to Top

              <ArrowUpRight className="h-5 w-5" />

            </a>

          </div>

        </div>

        {/* Footer */}

        <div className="mt-16 grid gap-10 md:grid-cols-3">

          {/* Left */}

          <div>

            <h3 className="text-2xl font-bold text-white">
              DecisionIQ
            </h3>

            <p className="mt-4 leading-7 text-slate-400">
              AI-powered Business Intelligence platform built using
              Power BI, PostgreSQL, Python, Machine Learning,
              FastAPI and Next.js.
            </p>

          </div>

          {/* Navigation */}

          <div>

            <h4 className="font-semibold text-white">
              Navigation
            </h4>

            <div className="mt-4 flex flex-col gap-3">

              <Link href="#business-impact" className="text-slate-400 hover:text-blue-400">
                Business Impact
              </Link>

              <Link href="#decision-center" className="text-slate-400 hover:text-blue-400">
                Decision Center
              </Link>

              <Link href="#ai-engine" className="text-slate-400 hover:text-blue-400">
                AI Engine
              </Link>

              <Link href="#tech-stack" className="text-slate-400 hover:text-blue-400">
                Tech Stack
              </Link>

              <Link href="#architecture" className="text-slate-400 hover:text-blue-400">
                Architecture
              </Link>

              <Link href="#roadmap" className="text-slate-400 hover:text-blue-400">
                Roadmap
              </Link>

            </div>

          </div>

          {/* Contact */}

          <div>

            <h4 className="font-semibold text-white">
              Connect
            </h4>

            <div className="mt-4 flex gap-5">

              <a
                href="https://github.com/niyati0505"
                target="_blank"
                className="text-slate-400 hover:text-white"
              >
                <Globe />
              </a>

              <a
                href="https://www.linkedin.com/in/niyatiseth/"
                target="_blank"
                className="text-slate-400 hover:text-white"
              >
                <User />
              </a>

              <a
                href="mailto:niyati.seth2303@gmail.com"
                className="text-slate-400 hover:text-white"
              >
                <Mail />
              </a>

            </div>

          </div>

        </div>

        <div className="mt-16 border-t border-slate-800 pt-8 text-center text-slate-500">

          © {new Date().getFullYear()} DecisionIQ. Built with Next.js,
          FastAPI, PostgreSQL, Power BI & Machine Learning.

        </div>

      </div>

    </footer>
  );
}