"use client";
import Link from "next/link";
import {
  BrainCircuit,
  TrendingUp,
  Users,
  Truck,
  BarChart3,
  Lightbulb,
  ArrowRight,
} from "lucide-react";

const aiModels = [
{
  title: "Revenue Forecasting",
  icon: TrendingUp,
  description:
    "Forecast future revenue trends using historical sales, order values and seasonal purchasing patterns.",
  tech: ["Python", "Scikit-Learn", "Regression"],
  link: "/predict/sales",
},

  {
  title: "Customer Retention",
  icon: Users,
  description:
    "Identify customers who are likely to return and improve retention strategies using predictive analytics.",
  tech: ["Machine Learning", "Customer Analytics", "Python"],
  link: "#",
},

  {
  title: "Delivery Prediction",
  icon: Truck,
  description:
    "Predict delivery delays and optimize logistics by analyzing shipping performance and order history.",
  tech: ["Prediction", "Logistics", "Analytics"],
  link: "/predict/delivery",
},

  {
    title: "Business Health Score",
    icon: BarChart3,
    description:
      "Generate an overall business performance score by combining multiple KPIs into a single intelligent metric.",

    tech: ["KPI Engine", "Power BI", "Analytics"],
    link: "#",
  },

  {
    title: "Review Score Prediction",
    icon: BrainCircuit,
    description:
      "Estimate customer satisfaction and review ratings using historical purchasing and delivery behaviour.",

    tech: ["Classification", "Python", "ML"],
    link: "#",
  },

  {
    title: "AI Recommendations",
    icon: Lightbulb,
    description:
      "Generate business recommendations from dashboard insights to support faster and smarter decision-making.",

    tech: ["AI", "Decision Support", "Future Scope"],
    link: "#",
  },
];
export default function MLSection() {
  return (
    <section
      id="ai-engine"
      className="bg-slate-950 py-24 px-6"
    >
      <div className="max-w-7xl mx-auto">

        {/* Heading */}

        <div className="text-center mb-16">

          <span className="inline-flex items-center gap-2 rounded-full bg-blue-600/20 px-5 py-2 text-sm font-semibold text-blue-400">
            <BrainCircuit className="w-4 h-4" />
            AI DECISION ENGINE
          </span>

          <h2 className="mt-6 text-5xl font-bold text-white">
            Intelligent Business Predictions
          </h2>

          <p className="mt-6 max-w-3xl mx-auto text-lg leading-8 text-slate-400">
            DecisionIQ combines Business Intelligence with Artificial
            Intelligence to transform historical business data into
            predictive insights. These models help organizations make
            faster, smarter and data-driven decisions.
          </p>

        </div>

        {/* AI Cards */}

        <div className="grid gap-8 md:grid-cols-2 xl:grid-cols-3">

          {aiModels.map((model) => {

            const Icon = model.icon;

            return (

              <Link
  key={model.title}
  href={model.link}
  className="group block rounded-3xl border border-slate-800 bg-slate-900 p-8 transition-all duration-300 hover:-translate-y-2 hover:border-blue-500 hover:shadow-2xl hover:shadow-blue-500/10"
>
                <div className="mb-6 flex h-16 w-16 items-center justify-center rounded-2xl bg-blue-600 text-white">

                  <Icon className="w-8 h-8" />

                </div>

                <h3 className="text-2xl font-bold text-white">
                  {model.title}
                </h3>

                <p className="mt-4 leading-7 text-slate-400">
                  {model.description}
                </p>

                <div className="mt-8 flex flex-wrap gap-3">

                  {model.tech.map((item) => (

                    <span
                      key={item}
                      className="rounded-full border border-slate-700 bg-slate-800 px-4 py-2 text-sm text-slate-300"
                    >
                      {item}
                    </span>

                  ))}

                </div>

              </Link>

            );

          })}

        </div>
                {/* Bottom Banner */}

        <div className="mt-20 overflow-hidden rounded-3xl border border-blue-500/20 bg-gradient-to-r from-blue-600/10 via-slate-900 to-slate-900 p-10">

          <div className="flex flex-col items-start justify-between gap-8 lg:flex-row lg:items-center">

            <div>

              <h3 className="text-3xl font-bold text-white">
                Built with Data. Powered by AI.
              </h3>

              <p className="mt-4 max-w-3xl text-lg leading-8 text-slate-400">
                DecisionIQ combines Business Intelligence, Machine Learning,
                and interactive dashboards into a unified analytics platform.
                The AI Decision Engine transforms historical business data into
                meaningful predictions that help organizations make smarter
                business decisions.
              </p>

            </div>

            <a
              href="#tech-stack"
              className="inline-flex items-center gap-3 rounded-xl bg-blue-600 px-8 py-4 font-semibold text-white transition hover:bg-blue-700"
            >
              Explore Tech Stack

              <ArrowRight className="w-5 h-5" />

            </a>

          </div>

        </div>

      </div>

    </section>
  );
}