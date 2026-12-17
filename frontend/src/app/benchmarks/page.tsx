"use client";

import Link from "next/link";
import { BenchmarksBand } from "@/components/BenchmarksBand";
import { useSaaS } from "@/components/SaaSProvider";

export default function BenchmarksPage() {
  const { uiLang } = useSaaS();

  return (
    <div className="bg-lavender-wash">
      <div className="mx-auto flex max-w-[1200px] items-center justify-between gap-4 border-b border-ink/10 px-4 py-5 sm:px-6">
        <div className="flex items-center gap-3 text-[13px] text-smoke">
          <Link href="/" className="font-medium text-ink underline-offset-4 hover:underline">
            {uiLang === "hi" ? "← मुख्य खोज पर लौटें" : "← Back to Legal Router"}
          </Link>
          <span>/</span>
          <span>{uiLang === "hi" ? "मूल्यांकन व पारदर्शिता" : "Benchmarks & Model Transparency"}</span>
        </div>
        <Link
          href="/"
          className="rounded-[8px] bg-ink px-3.5 py-1.5 text-[13px] text-paper transition hover:bg-forest-ink"
        >
          {uiLang === "hi" ? "लाइव खोज आज़माएं →" : "Try Live Search →"}
        </Link>
      </div>

      <BenchmarksBand uiLang={uiLang} />
    </div>
  );
}
