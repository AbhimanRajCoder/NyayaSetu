"use client";

import type { UILanguage } from "@/lib/types";

interface BenchmarksBandProps {
  uiLang: UILanguage;
}

const EVAL_ROWS = [
  { metric: "Correct card at rank 1 (70 EN/HI/Hinglish)", kw: "75.9%", p2: "98.3%" },
  { metric: "Acceptable card at rank 1 (70 eval)", kw: "77.6%", p2: "100.0%" },
  { metric: "Acceptable card in top 3 (70 eval)", kw: "86.2%", p2: "100.0%" },
  { metric: "Mean Reciprocal Rank (MRR)", kw: "0.819", p2: "1.000" },
  { metric: "Same top card for EN & HI pairs", kw: "55.6%", p2: "96.3%" },
  { metric: "Out-of-scope queries refused", kw: "58.3%", p2: "100.0%" },
  { metric: "All 22 Scheduled Languages (Rank-1)", kw: "n/a", p2: "95.5% (21/22)" },
  { metric: "All 22 Scheduled Languages (Top-3)", kw: "9.1% (2/22)", p2: "100.0% (22/22)" },
  { metric: "Maharashtra (MH) state leaks", kw: "0", p2: "0" },
  { metric: "Verified official links", kw: "n/a", p2: "100.0%" },
];

export function BenchmarksBand({ uiLang }: BenchmarksBandProps) {
  return (
    <section
      id="benchmarks"
      className="no-print border-t border-ash bg-lavender-wash py-16 lg:py-20"
    >
      <div className="mx-auto max-w-[1200px] px-4 sm:px-6">
        <div className="max-w-2xl">
          <span className="inline-flex items-center rounded-[22px] border border-forest-ink bg-paper px-3.5 py-1.5 text-[11px] font-medium tracking-[0.08em] uppercase text-forest-ink">
            Measured Quality &amp; Transparency
          </span>
          <h2 className="font-editorial-display mt-4 text-[34px] text-ink sm:text-[46px]">
            {uiLang === "hi"
              ? "मूल्यांकन परिणाम और पूर्ण मॉडल पारदर्शिता"
              : "Measured retrieval benchmarks & zero hidden models"}
          </h2>
          <p className="mt-3 text-[16px] leading-relaxed text-smoke">
            {uiLang === "hi"
              ? "70 अलग-रखे गए परीक्षण प्रश्नों (EN, HI, हिंग्लिश व आउट-ऑफ-स्कोप) पर कीवर्ड बेसलाइन बनाम Param 2 Embedding की तुलना।"
              : "Evaluated on 70 held-out queries strictly disjoint from training situations: 58 in-scope (EN, HI, Hinglish, state checks) + 12 out-of-scope refusals."}
          </p>
        </div>

        <div className="mt-10 grid gap-6 lg:grid-cols-[1.35fr_1fr]">
          {/* Card 1: Evaluation Table */}
          <div className="rounded-[12px] border border-ink/15 bg-paper p-6">
            <div className="flex flex-wrap items-center justify-between gap-2 border-b border-ash pb-3">
              <h3 className="font-editorial-heading text-[22px] text-ink">
                Keyword Baseline vs Param 2 Embedding
              </h3>
              <span className="rounded-[4px] bg-chartreuse px-2.5 py-1 text-[11px] font-medium text-ink">
                T=0.59 · T_statute=0.60
              </span>
            </div>

            <div className="mt-4 overflow-x-auto">
              <table className="w-full border-collapse text-left text-[14px]">
                <thead>
                  <tr className="border-b border-ash text-[12px] uppercase tracking-[0.06em] text-fossil">
                    <th className="py-2 pr-4">Metric</th>
                    <th className="py-2 pr-4 text-right">Keyword Baseline</th>
                    <th className="py-2 text-right">Param 2</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-ash/70">
                  {EVAL_ROWS.map((row) => (
                    <tr key={row.metric}>
                      <td className="py-2.5 pr-4 text-ink">{row.metric}</td>
                      <td className="py-2.5 pr-4 text-right text-fossil">{row.kw}</td>
                      <td className="py-2.5 text-right font-semibold text-forest-ink">{row.p2}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
            <p className="mt-4 text-[12px] text-fossil">
              Score gap at 2048-dim: min in-scope = 0.6344 vs max out-of-scope = 0.5572.
            </p>
          </div>

          {/* Right Column: Model Disclosure + Privacy Card */}
          <div className="flex flex-col gap-6">
            <div className="rounded-[12px] border border-ink/15 bg-paper p-6">
              <span className="rounded-[4px] bg-meadow px-2.5 py-1 text-[11px] font-medium uppercase tracking-[0.06em] text-forest-ink">
                Mandatory Model Call Disclosure
              </span>
              <h3 className="font-editorial-heading mt-3 text-[22px] text-ink">
                Every AI Call in NyayaSetu
              </h3>
              <ol className="mt-3 list-decimal space-y-2 pl-5 text-[14px] leading-relaxed text-smoke">
                <li>
                  <strong>Offline Cards:</strong> Param 2 embeds 1,440 situations, 90 passages &amp; 6
                  demo examples.
                </li>
                <li>
                  <strong>Offline Statutes:</strong> Param 2 embeds 3,853 Central Act sections.
                </li>
                <li>
                  <strong>Runtime Search:</strong> At most 1 Param 2 call per query (0 on saved
                  examples or fallback).
                </li>
                <li>
                  <strong>Evaluation:</strong> Param 2 embeds 70 held-out EN/HI queries + 22 queries across all Eighth Schedule languages.
                </li>
              </ol>
              <p className="mt-3 text-[12px] text-fossil">
                Zero LLMs, zero re-rankers, zero translation APIs.
              </p>
            </div>

            <div className="rounded-[12px] border border-ink/15 bg-paper p-6">
              <h3 className="font-editorial-heading text-[20px] text-ink">
                Privacy &amp; Post-6 PM Survival
              </h3>
              <ul className="mt-2.5 space-y-1.5 text-[14px] text-smoke">
                <li>• User problem text is never saved or logged.</li>
                <li>• Feedback endpoint strictly rejects extra text fields.</li>
                <li>• Precomputed examples + deterministic keyword fallback work offline.</li>
              </ul>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}
