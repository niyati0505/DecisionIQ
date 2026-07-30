"use client";

import {
  MonitorSmartphone,
  Database,
  BrainCircuit,
  BarChart3,
  Cloud,
  Server,
} from "lucide-react";

const techCategories = [
  {
    title: "Frontend",
    icon: MonitorSmartphone,
    technologies: [
      "Next.js",
      "React",
      "TypeScript",
      "Tailwind CSS",
    ],
  },

  {
    title: "Backend",
    icon: Server,
    technologies: [
      "Python",
      "FastAPI",
      "REST APIs",
      "Joblib",
    ],
  },

  {
    title: "Machine Learning",
    icon: BrainCircuit,
    technologies: [
      "Scikit-Learn",
      "Pandas",
      "NumPy",
      "Random Forest",
    ],
  },

  {
    title: "Database",
    icon: Database,
    technologies: [
      "PostgreSQL",
      "SQL",
      "Views",
      "Data Modeling",
    ],
  },

  {
    title: "Business Intelligence",
    icon: BarChart3,
    technologies: [
      "Power BI",
      "DAX",
      "Power Query",
      "Data Visualization",
    ],
  },

  {
    title: "Deployment & Tools",
    icon: Cloud,
    technologies: [
      "Git",
      "GitHub",
      "Vercel",
      "VS Code",
    ],
  },
];
export default function TechStack() {
  return (
    <section
      id="tech-stack"
      className="bg-slate-950 py-24 px-6"
    >
      <div className="max-w-7xl mx-auto">

        {/* Heading */}

        <div className="text-center mb-16">

          <span className="inline-flex items-center gap-2 rounded-full bg-blue-600/20 px-5 py-2 text-sm font-semibold text-blue-400">
            Technology Stack
          </span>

          <h2 className="mt-6 text-5xl font-bold text-white">
            Built Using Modern Technologies
          </h2>

          <p className="mt-6 max-w-3xl mx-auto text-lg leading-8 text-slate-400">
            DecisionIQ integrates modern web technologies, Machine Learning,
            Business Intelligence, and cloud tools to deliver an intelligent
            business analytics platform.
          </p>

        </div>

        {/* Cards */}

        <div className="grid gap-8 md:grid-cols-2 xl:grid-cols-3">

          {techCategories.map((category) => {

            const Icon = category.icon;

            return (

              <div
                key={category.title}
                className="group rounded-3xl border border-slate-800 bg-slate-900 p-8 transition-all duration-300 hover:-translate-y-2 hover:border-blue-500 hover:shadow-2xl hover:shadow-blue-500/10"
              >

                <div className="mb-6 flex h-16 w-16 items-center justify-center rounded-2xl bg-blue-600 text-white">

                  <Icon className="h-8 w-8" />

                </div>

                <h3 className="text-2xl font-bold text-white">
                  {category.title}
                </h3>

                <div className="mt-8 flex flex-wrap gap-3">

                  {category.technologies.map((tech) => (

                    <span
                      key={tech}
                      className="rounded-full border border-slate-700 bg-slate-800 px-4 py-2 text-sm text-slate-300 transition hover:border-blue-500 hover:text-white"
                    >
                      {tech}
                    </span>

                  ))}

                </div>

              </div>

            );

          })}

        </div>
                {/* Bottom Banner */}

        <div className="mt-20 rounded-3xl border border-blue-500/20 bg-gradient-to-r from-blue-600/10 via-slate-900 to-slate-900 p-10">

          <div className="flex flex-col items-start justify-between gap-8 lg:flex-row lg:items-center">

            <div>

              <h3 className="text-3xl font-bold text-white">
                One Platform. Multiple Technologies.
              </h3>

              <p className="mt-4 max-w-3xl text-lg leading-8 text-slate-400">
                DecisionIQ combines Business Intelligence, Machine Learning,
                Database Engineering and Full-Stack Development into one
                unified platform. Every dashboard, prediction model and
                visualization is backed by a carefully designed technology
                stack built for scalability and real-world business analytics.
              </p>

            </div>

            <div className="flex flex-wrap gap-3">

              <span className="rounded-full bg-blue-600 px-4 py-2 text-sm font-medium text-white">
                Next.js
              </span>

              <span className="rounded-full bg-blue-600 px-4 py-2 text-sm font-medium text-white">
                Power BI
              </span>

              <span className="rounded-full bg-blue-600 px-4 py-2 text-sm font-medium text-white">
                FastAPI
              </span>

              <span className="rounded-full bg-blue-600 px-4 py-2 text-sm font-medium text-white">
                PostgreSQL
              </span>

              <span className="rounded-full bg-blue-600 px-4 py-2 text-sm font-medium text-white">
                Scikit-Learn
              </span>

            </div>

          </div>

        </div>

      </div>

    </section>
  );
}