"use client";

import { useState } from "react";
import Image from "next/image";
import Link from "next/link";
import {
  LayoutDashboard,
  ShoppingCart,
  Users,
  Truck,
  BrainCircuit,
  ArrowUpRight,
  CheckCircle2,
} from "lucide-react";

const reportLink =
  "https://app.powerbi.com/links/Z9IbdrgYNH?ctid=ff335ba2-bb68-489a-bbdd-f49ab4319838&pbi_source=linkShare";

const dashboards = [
  {
    id: 0,
    title: "Executive Dashboard",
    image: "/dashboard/Executive_Dashboard.png",
    icon: LayoutDashboard,
    subtitle: "Business Performance Overview",
    description:
      "Monitor revenue, customers, orders and overall KPIs from a single executive dashboard designed for quick business decision-making.",

    features: [
      "Revenue Analysis",
      "Order Trends",
      "Customer KPIs",
      "Business Overview",
    ],
  },

  {
    id: 1,
    title: "Sales Analytics",
    image: "/dashboard/Sales_Analytics.png",
    icon: ShoppingCart,
    subtitle: "Sales Performance",
    description:
      "Understand product performance, category-wise revenue, payment methods and sales trends through interactive analytics.",

    features: [
      "Category Revenue",
      "Sales Trends",
      "Top Products",
      "Payment Analysis",
    ],
  },

  {
    id: 2,
    title: "Customer Analytics",
    image: "/dashboard/Customer_Analytics.png",
    icon: Users,
    subtitle: "Customer Intelligence",
    description:
      "Analyze customer demographics, satisfaction, retention, review scores and purchasing behaviour.",

    features: [
      "Customer Reviews",
      "Repeat Buyers",
      "Geographical Insights",
      "Customer Segments",
    ],
  },

  {
    id: 3,
    title: "Delivery Analytics",
    image: "/dashboard/Delivery_Analytics.png",
    icon: Truck,
    subtitle: "Logistics Intelligence",
    description:
      "Track shipping performance, delivery delays and logistics efficiency across multiple regions.",

    features: [
      "Shipping Time",
      "Delayed Orders",
      "Delivery KPIs",
      "State-wise Analysis",
    ],
  },

  {
    id: 4,
    title: "ML Insights",
    image: "/dashboard/ML_insights.png",
    icon: BrainCircuit,
    subtitle: "AI Predictions",
    description:
      "Explore machine learning powered predictions including revenue forecasting, customer retention and business health score.",

    features: [
      "Revenue Forecast",
      "Retention Prediction",
      "Business Health",
      "AI Recommendations",
    ],
  },
];
export default function DashboardGallery() {
  const [active, setActive] = useState(0);

  const current = dashboards[active];
  const Icon = current.icon;

  return (
    <section
      id="decision-center"
      className="bg-slate-950 py-24 px-6">

        {/* Heading */}

        <div className="text-center mb-16">

          <span className="inline-block bg-blue-600/20 text-blue-400 px-4 py-2 rounded-full text-sm font-semibold mb-4">
            DECISION CENTER
          </span>

          <h2 className="text-5xl font-bold text-white">
            Explore Every Business Insight
          </h2>

          <p className="mt-6 text-slate-400 text-lg max-w-3xl mx-auto leading-8">
            DecisionIQ combines Business Intelligence and AI into one
            centralized platform. Switch between dashboards to explore
            revenue, customers, logistics, sales performance and machine
            learning predictions.
          </p>

        </div>

        {/* Main Card */}

        <div className="rounded-3xl overflow-hidden border border-slate-800 bg-slate-900 shadow-2xl">

          {/* Image */}

         <div className="bg-slate-900 p-8">
            <div className="mx-auto relative max-w-5xl overflow-hidden rounded-2xl border border-slate-700 shadow-2xl">
            <Image
              src={current.image}
              alt={current.title}
              width={1600}
              height={900}
              className="w-full h-auto transition-all duration-500"
            />
            </div>

          </div>

          {/* Bottom Content */}

          <div className="grid lg:grid-cols-2 gap-10 p-10">

            {/* Left */}

            <div>

              <div className="flex items-center gap-4 mb-6">

                <div className="bg-blue-600 p-3 rounded-xl">
                  <Icon className="w-6 h-6 text-white" />
                </div>

                <div>

                  <p className="text-blue-400 text-sm font-semibold uppercase tracking-wider">
                    {current.subtitle}
                  </p>

                  <h3 className="text-3xl font-bold text-white">
                    {current.title}
                  </h3>

                </div>

              </div>

              <p className="text-slate-400 leading-8 text-lg">
                {current.description}
              </p>
                          {/* Right */}

            <div>

              <h4 className="text-white text-xl font-semibold mb-6">
                Key Capabilities
              </h4>

              <div className="grid grid-cols-2 gap-4 mb-8">

                {current.features.map((feature) => (
                  <div
                    key={feature}
                    className="flex items-center gap-3 bg-slate-800 rounded-xl p-4 border border-slate-700 hover:border-blue-500 transition"
                  >
                    <CheckCircle2 className="text-blue-500 w-5 h-5 flex-shrink-0" />

                    <span className="text-slate-300 text-sm">
                      {feature}
                    </span>
                  </div>
                ))}

              </div>

              <Link
                href={reportLink}
                target="_blank"
                className="inline-flex items-center gap-2 bg-blue-600 hover:bg-blue-700 transition-all duration-300 px-6 py-4 rounded-xl font-semibold text-white shadow-lg hover:shadow-blue-500/30"
              >
                Explore Interactive Dashboard

                <ArrowUpRight size={20} />
              </Link>

            </div>

         </div>
                  {/* Dashboard Selector */}
                  
          <div className="mt-12">

          <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-5 gap-4">

            {dashboards.map((dashboard, index) => {

              const TabIcon = dashboard.icon;

              return (

                <button
                  key={dashboard.id}
                  onClick={() => setActive(index)}
                  className={`group rounded-2xl border p-5 transition-all duration-300 text-left ${
                    active === index
                      ? "bg-blue-600 border-blue-500 shadow-lg shadow-blue-500/20 scale-[1.03]"
                      : "bg-slate-900 border-slate-800 hover:border-blue-500 hover:bg-slate-800"
                  }`}
                >

                  <div
                    className={`w-12 h-12 rounded-xl flex items-center justify-center mb-4 ${
                      active === index
                        ? "bg-white/20"
                        : "bg-slate-800 group-hover:bg-blue-600"
                    }`}
                  >
                    <TabIcon className="w-6 h-6 text-white" />
                  </div>

                  <h3 className="text-white font-semibold">
                    {dashboard.title}
                  </h3>

                  <p
                    className={`text-sm mt-2 ${
                      active === index
                        ? "text-blue-100"
                        : "text-slate-400"
                    }`}
                  >
                    {dashboard.subtitle}
                  </p>

                </button>

              );

            })}

          </div>

         </div>
        </div>

      </div>

    </section>
  );
}