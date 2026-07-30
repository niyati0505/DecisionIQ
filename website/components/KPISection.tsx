"use client";

import { Card, CardContent } from "@/components/ui/card";
import {
  ShoppingCart,
  Users,
  IndianRupee,
  Star,
} from "lucide-react";

const kpis = [
  {
    title: "Total Orders",
    value: "99K+",
    icon: ShoppingCart,
  },
  {
    title: "Customers",
    value: "96K+",
    icon: Users,
  },
  {
    title: "Revenue",
    value: "R$16.3M",
    icon: IndianRupee,
  },
  {
    title: "Avg Review",
    value: "4.1 / 5",
    icon: Star,
  },
];

export default function KPISection() {
  return (
    <section className="py-20 px-6">

      <div className="max-w-7xl mx-auto">

        <h2 className="text-4xl font-bold text-center mb-14">
          Business Overview
        </h2>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">

          {kpis.map((item) => (
            <Card
              key={item.title}
              className="bg-slate-900 border-slate-700 hover:border-blue-500 transition-all duration-300"
            >
             <CardContent className="p-8">
  <item.icon
    size={36}
    className="mb-6 text-blue-400"
  />

  <h3 className="text-sm font-medium text-slate-400">
    {item.title}
  </h3>

  <p className="mt-3 text-4xl font-bold text-white">
    {item.value}
  </p>
</CardContent>
            </Card>
          ))}

        </div>

      </div>

    </section>
  );
}