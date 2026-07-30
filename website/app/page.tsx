import Navbar from "@/components/Navbar";
import Hero from "@/components/Hero";
import KPISection from "@/components/KPISection";
import DashboardGallery from "@/components/DashboardGallery";
import MLSection from "@/components/MLSection";
import TechStack from "@/components/TechStack";
import RoadMap from "@/components/Roadmap";
import Footer from "@/components/Footer";

export default function Home() {
  return (
    <main className="min-h-screen bg-slate-950 text-white">
      <Navbar />
      <Hero />
      <KPISection />
      <DashboardGallery />
      <MLSection />
      <TechStack />
      <RoadMap/>
      <Footer />
    </main>
  );
}