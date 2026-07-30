"use client";

import {
  CheckCircle2,
  Wrench,
  Rocket,
  Clock3,
} from "lucide-react";

const roadmap = [
  {
    phase: "Phase 1",
    title: "Business Intelligence Platform",
    status: "Completed",
    icon: CheckCircle2,
    color: "text-green-400",
    border: "border-green-500/30",
    bg: "bg-green-500/10",
    features: [
      "Interactive Power BI Dashboards",
      "Sales & Customer Analytics",
      "Delivery Performance Analysis",
      "Executive KPI Dashboard",
    ],
  },

  {
    phase: "Phase 2",
    title: "Machine Learning Engine",
    status: "Completed",
    icon: CheckCircle2,
    color: "text-green-400",
    border: "border-green-500/30",
    bg: "bg-green-500/10",
    features: [
      "Sales Forecasting",
      "Customer Segmentation",
      "Delivery Delay Prediction",
      "Product Recommendation",
      "Customer Churn Prediction",
    ],
  },

  {
    phase: "Phase 3",
    title: "Prediction API",
    status: "In Progress",
    icon: Wrench,
    color: "text-yellow-400",
    border: "border-yellow-500/30",
    bg: "bg-yellow-500/10",
    features: [
      "FastAPI Integration",
      "Real-time Predictions",
      "Interactive Prediction Pages",
      "Model Serving",
    ],
  },

  {
    phase: "Phase 4",
    title: "Real-time Analytics",
    status: "Planned",
    icon: Clock3,
    color: "text-blue-400",
    border: "border-blue-500/30",
    bg: "bg-blue-500/10",
    features: [
      "Live Dashboard Updates",
      "Streaming Data",
      "Automated Reports",
      "Business Alerts",
    ],
  },

  {
    phase: "Phase 5",
    title: "Enterprise AI Assistant",
    status: "Future",
    icon: Rocket,
    color: "text-purple-400",
    border: "border-purple-500/30",
    bg: "bg-purple-500/10",
    features: [
      "Natural Language Queries",
      "AI Business Advisor",
      "Decision Recommendations",
      "Executive Copilot",
    ],
  },
];
export default function Roadmap() {
  return (
    <section
      id="roadmap"
      className="bg-slate-950 py-24 px-6"
    >
      <div className="max-w-7xl mx-auto">

        <div className="text-center mb-16">

          <span className="inline-flex rounded-full bg-blue-600/20 px-5 py-2 text-sm font-semibold text-blue-400">
            Product Roadmap
          </span>

          <h2 className="mt-6 text-5xl font-bold text-white">
            The Future of DecisionIQ
          </h2>

          <p className="mt-6 max-w-3xl mx-auto text-lg leading-8 text-slate-400">
            DecisionIQ continues to evolve from a Business Intelligence solution
            into a comprehensive AI-powered analytics platform.
          </p>

        </div>

        <div className="grid gap-8 lg:grid-cols-2">

          {roadmap.map((item) => {

            const Icon = item.icon;

            return (

              <div
                key={item.phase}
                className={`rounded-3xl border ${item.border} ${item.bg} p-8 transition-all duration-300 hover:-translate-y-2`}
              >

                <div className="flex items-center justify-between">

                  <div>

                    <p className="text-blue-400 font-semibold">
                      {item.phase}
                    </p>

                    <h3 className="mt-2 text-2xl font-bold text-white">
                      {item.title}
                    </h3>

                  </div>

                  <Icon className={`h-10 w-10 ${item.color}`} />

                </div>

                <span className={`mt-5 inline-block rounded-full px-4 py-2 text-sm font-medium ${item.bg} ${item.color}`}>
                  {item.status}
                </span>

                <ul className="mt-8 space-y-3">

                  {item.features.map((feature) => (

                    <li
                      key={feature}
                      className="flex items-center gap-3 text-slate-300"
                    >
                      <CheckCircle2 className="h-5 w-5 text-blue-400" />

                      {feature}

                    </li>

                  ))}

                </ul>

              </div>

            );

          })}

        </div>
                <div className="mt-20 rounded-3xl border border-blue-500/20 bg-gradient-to-r from-blue-600/10 to-slate-900 p-10 text-center">

          <h3 className="text-3xl font-bold text-white">
            Building the Next Generation of Business Intelligence
          </h3>

          <p className="mt-5 max-w-4xl mx-auto text-lg leading-8 text-slate-400">
            DecisionIQ is designed with scalability in mind. The roadmap
            focuses on expanding AI capabilities, enabling real-time analytics,
            and providing intelligent decision support for businesses through
            predictive insights and automation.
          </p>

        </div>

      </div>
    </section>
  );
}