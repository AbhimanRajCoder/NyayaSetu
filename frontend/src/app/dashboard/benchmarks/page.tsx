"use client";

import { BenchmarksBand } from "@/components/BenchmarksBand";
import { DashboardShell } from "@/components/DashboardShell";
import { useSaaS } from "@/components/SaaSProvider";

export default function DashboardBenchmarksPage() {
  const { uiLang } = useSaaS();

  return (
    <DashboardShell
      title={uiLang === "hi" ? "बेंचमार्क व मॉडल पारदर्शिता" : "Benchmarks & Model Transparency"}
      subtitle={
        uiLang === "hi"
          ? "25 अनदेखे प्रश्नों का टेस्ट, 22 भाषाएं और प्रत्येक Param 2 कॉल का विवरण"
          : "25-query unseen held-out test, 70-query calibration, 22 languages & Param 2 call disclosure"
      }
    >
      <BenchmarksBand uiLang={uiLang} />
    </DashboardShell>
  );
}
