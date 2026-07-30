"use client";

import { useState } from "react";

export default function SalesPredictionPage() {
  const currentDate = new Date();

  const [formData, setFormData] = useState({
    year: currentDate.getFullYear(),
    month: currentDate.getMonth() + 1,
    total_orders: "",
    total_products: "",
    average_order_value: "",
    average_review_score: "",
    average_delivery_days: "",
  });

  const [prediction, setPrediction] = useState<number | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const months = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December",
  ];

  const handleInput = (
    e: React.ChangeEvent<HTMLInputElement>
  ) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value,
    });
  };

  const handleMonth = (
    e: React.ChangeEvent<HTMLSelectElement>
  ) => {
    setFormData({
      ...formData,
      month: Number(e.target.value),
    });
  };

  const handlePredict = async () => {
    setError("");
    setPrediction(null);

    if (
      !formData.total_orders ||
      !formData.total_products ||
      !formData.average_order_value ||
      !formData.average_review_score ||
      !formData.average_delivery_days
    ) {
      setError("Please fill all fields.");
      return;
    }

    setLoading(true);

    try {
      const response = await fetch(
        "http://127.0.0.1:8000/predict/sales",
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            year: Number(formData.year),
            month: Number(formData.month),
            quarter: Math.ceil(Number(formData.month) / 3),
            total_orders: Number(formData.total_orders),
            total_products: Number(formData.total_products),
            average_order_value: Number(
              formData.average_order_value
            ),
            average_review_score: Number(
              formData.average_review_score
            ),
            average_delivery_days: Number(
              formData.average_delivery_days
            ),
          }),
        }
      );

      if (!response.ok) {
        throw new Error();
      }

      const data = await response.json();

      setPrediction(data.predicted_sales);
    } catch {
      setError("Unable to connect to FastAPI.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <main className="min-h-screen bg-slate-950">

      <div className="mx-auto max-w-7xl px-6 py-16">

        {/* HERO */}

        <div className="mb-14">

          <h1 className="text-6xl font-extrabold tracking-tight bg-gradient-to-r from-blue-400 via-cyan-400 to-blue-600 bg-clip-text text-transparent">
            Revenue Forecasting
          </h1>

          <p className="mt-4 max-w-2xl text-xl text-slate-400">
            Predict future revenue using our AI-powered Random Forest model.
          </p>

          <div className="mt-8 flex flex-wrap gap-3">

            <span className="rounded-full border border-blue-500/30 bg-blue-500/10 px-4 py-2 text-sm text-blue-300">
              🤖 Random Forest
            </span>

            <span className="rounded-full border border-cyan-500/30 bg-cyan-500/10 px-4 py-2 text-sm text-cyan-300">
              ⚡ FastAPI
            </span>

            <span className="rounded-full border border-green-500/30 bg-green-500/10 px-4 py-2 text-sm text-green-300">
              📈 Live Prediction
            </span>

          </div>

        </div>

        {/* MAIN GRID */}

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8 items-start">

          {/* LEFT CARD */}

          <div className="rounded-3xl border border-slate-800 bg-slate-900/70 backdrop-blur-xl p-8 shadow-2xl">

            <h2 className="mb-8 text-3xl font-bold text-white">
              📊 Business Metrics
            </h2>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
                              {/* YEAR */}

              <div>
                <label className="mb-2 block text-sm font-medium text-slate-300">
                  Year
                </label>

                <input
                  type="number"
                  name="year"
                  value={formData.year}
                  onChange={handleInput}
                  className="w-full rounded-xl border border-slate-700 bg-slate-950 px-4 py-3 text-white outline-none transition focus:border-blue-500"
                />
              </div>

              {/* MONTH */}

              <div>
                <label className="mb-2 block text-sm font-medium text-slate-300">
                  Month
                </label>

                <select
                  value={formData.month}
                  onChange={handleMonth}
                  className="w-full rounded-xl border border-slate-700 bg-slate-950 px-4 py-3 text-white outline-none transition focus:border-blue-500"
                >
                  {months.map((month, index) => (
                    <option key={month} value={index + 1}>
                      {month}
                    </option>
                  ))}
                </select>
              </div>

              {/* TOTAL ORDERS */}

              <div>
                <label className="mb-2 block text-sm font-medium text-slate-300">
                  Total Orders
                </label>

                <input
                  type="number"
                  name="total_orders"
                  value={formData.total_orders}
                  onChange={handleInput}
                  placeholder="2500"
                  className="w-full rounded-xl border border-slate-700 bg-slate-950 px-4 py-3 text-white outline-none transition focus:border-blue-500"
                />
              </div>

              {/* TOTAL PRODUCTS */}

              <div>
                <label className="mb-2 block text-sm font-medium text-slate-300">
                  Total Products
                </label>

                <input
                  type="number"
                  name="total_products"
                  value={formData.total_products}
                  onChange={handleInput}
                  placeholder="1700"
                  className="w-full rounded-xl border border-slate-700 bg-slate-950 px-4 py-3 text-white outline-none transition focus:border-blue-500"
                />
              </div>

              {/* AVG ORDER VALUE */}

              <div>
                <label className="mb-2 block text-sm font-medium text-slate-300">
                  Average Order Value
                </label>

                <input
                  type="number"
                  name="average_order_value"
                  value={formData.average_order_value}
                  onChange={handleInput}
                  placeholder="180"
                  className="w-full rounded-xl border border-slate-700 bg-slate-950 px-4 py-3 text-white outline-none transition focus:border-blue-500"
                />
              </div>

              {/* REVIEW SCORE */}

              <div>
                <label className="mb-2 block text-sm font-medium text-slate-300">
                  Average Review Score
                </label>

                <input
                  type="number"
                  step="0.1"
                  min="1"
                  max="5"
                  name="average_review_score"
                  value={formData.average_review_score}
                  onChange={handleInput}
                  placeholder="4.5"
                  className="w-full rounded-xl border border-slate-700 bg-slate-950 px-4 py-3 text-white outline-none transition focus:border-blue-500"
                />
              </div>

              {/* DELIVERY DAYS */}

              <div className="md:col-span-2">
                <label className="mb-2 block text-sm font-medium text-slate-300">
                  Average Delivery Days
                </label>

                <input
                  type="number"
                  name="average_delivery_days"
                  value={formData.average_delivery_days}
                  onChange={handleInput}
                  placeholder="11"
                  className="w-full rounded-xl border border-slate-700 bg-slate-950 px-4 py-3 text-white outline-none transition focus:border-blue-500"
                />
              </div>

              {/* BUTTON */}

              <div className="md:col-span-2">
                <button
                  onClick={handlePredict}
                  disabled={loading}
                  className="w-full rounded-xl bg-gradient-to-r from-blue-600 to-cyan-500 py-4 text-lg font-semibold text-white transition duration-300 hover:scale-[1.02] hover:shadow-xl disabled:cursor-not-allowed disabled:opacity-60"
                >
                  {loading ? "Predicting..." : "Predict Revenue"}
                </button>

                {error && (
                  <p className="mt-4 text-center text-red-400">
                    {error}
                  </p>
                )}
              </div>

            </div>
            </div>
                  {/* RIGHT CARD */}

          <div className="sticky top-24 rounded-3xl border border-slate-800 bg-slate-900/70 backdrop-blur-xl p-8 shadow-2xl">

            <h2 className="mb-8 text-3xl font-bold text-white">
              🤖 AI Revenue Forecast
            </h2>

            {prediction === null ? (

              <div className="flex min-h-[520px] flex-col items-center justify-center text-center">

                <div className="mb-6 text-7xl">
                  🚀
                </div>

                <h3 className="mb-3 text-2xl font-bold text-white">
                  No Prediction Yet
                </h3>

                <p className="max-w-sm text-slate-400">
                  Fill in the business metrics and click
                  <span className="font-semibold text-cyan-400">
                    {" "}Predict Revenue
                  </span>
                  {" "}to generate an AI-powered sales forecast.
                </p>

              </div>

            ) : (

              <>

                {/* Revenue */}

                <div className="mb-10">

                  <p className="text-slate-400">
                    Predicted Revenue
                  </p>

                  <h1 className="mt-3 break-all text-6xl font-extrabold text-emerald-400">
                    ₹{" "}
                    {prediction.toLocaleString("en-IN", {
                      minimumFractionDigits: 2,
                      maximumFractionDigits: 2,
                    })}
                  </h1>

                </div>

                {/* Top Card */}

                <div className="mb-6 rounded-2xl bg-slate-950 p-6">

                  <p className="text-sm text-slate-400">
                    Model
                  </p>

                  <p className="mt-2 text-xl font-bold text-white">
                    Random Forest Regressor
                  </p>

                </div>

                {/* Bottom Cards */}

                <div className="grid grid-cols-2 gap-5">

                  <div className="rounded-2xl bg-slate-950 p-5">

                    <p className="text-sm text-slate-400">
                      Features
                    </p>

                    <p className="mt-2 text-2xl font-bold text-white">
                      8
                    </p>

                  </div>

                  <div className="rounded-2xl bg-slate-950 p-5">

                    <p className="text-sm text-slate-400">
                      Quarter
                    </p>

                    <p className="mt-2 text-2xl font-bold text-white">
                      Q{Math.ceil(Number(formData.month) / 3)}
                    </p>

                  </div>

                  <div className="col-span-2 rounded-2xl bg-slate-950 p-5">

                    <p className="text-sm text-slate-400">
                      Prediction Status
                    </p>

                    <div className="mt-3 flex items-center gap-3">

                      <div className="h-3 w-3 rounded-full bg-green-500"></div>

                      <p className="text-lg font-semibold text-white">
                        Prediction Successful
                      </p>

                    </div>

                  </div>

                </div>

              </>

            )}

          </div>

        </div>
     </div>

    

    </main>

  );
}