"use client";

import { useEffect, useState } from "react";
import { fetchCrosswalk } from "@/lib/api";
import type { CrosswalkItem, UILanguage } from "@/lib/types";

interface CrosswalkExplorerProps {
  uiLang: UILanguage;
  onOpenActionSheet: (cardId: string) => void;
}

const QUICK_FILTERS = ["420", "498A", "125", "154", "41A", "Wages", "65B"];

export function CrosswalkExplorer({ uiLang, onOpenActionSheet }: CrosswalkExplorerProps) {
  const [query, setQuery] = useState("");
  const [items, setItems] = useState<CrosswalkItem[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    let cancelled = false;
    const timer = setTimeout(() => {
      setLoading(true);
      fetchCrosswalk(query)
        .then((res) => {
          if (!cancelled) setItems(res.items);
        })
        .catch(() => {
          if (!cancelled) setItems([]);
        })
        .finally(() => {
          if (!cancelled) setLoading(false);
        });
    }, 150);

    return () => {
      cancelled = true;
      clearTimeout(timer);
    };
  }, [query]);

  return (
    <section id="crosswalk" className="no-print mx-auto max-w-[1200px] px-4 py-16 sm:px-6 lg:py-20">
      <div className="flex flex-col justify-between gap-6 md:flex-row md:items-end">
        <div>
          <span className="inline-flex items-center rounded-[22px] border border-forest-ink bg-meadow px-3.5 py-1.5 text-[11px] font-medium tracking-[0.08em] uppercase text-forest-ink">
            2024–2025 Statutory Reforms →
          </span>
          <h2 className="font-editorial-display mt-4 text-[34px] text-ink sm:text-[46px]">
            {uiLang === "hi"
              ? "पुराना बनाम नया भारतीय कानून (Crosswalk)"
              : "Legacy-to-New Indian Law Crosswalk"}
          </h2>
        </div>
        <p className="max-w-md text-[16px] leading-relaxed text-fossil">
          {uiLang === "hi"
            ? "IPC, CrPC, साक्ष्य अधिनियम या 1936 वेतन कानून की पुरानी धारा लिखकर आज की लागू धारा देखें।"
            : "Search familiar IPC, CrPC, Evidence Act, or 1936 Wage sections to see the exact 2024–2025 replacement."}
        </p>
      </div>

      <div className="mt-8 rounded-[14px] border border-ash bg-paper p-5 sm:p-6">
        <div className="flex flex-col gap-3 sm:flex-row sm:items-center sm:justify-between">
          <input
            id="nyayasetu-crosswalk-search"
            name="crosswalkQuery"
            type="search"
            aria-label="Filter legacy-to-new law crosswalk"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder={
              uiLang === "hi"
                ? "धारा या कानून खोजें (जैसे 420, 498A, 125, Wages)…"
                : "Filter by section or Act (e.g., 420, 498A, 125, 154, Wages)…"
            }
            className="w-full rounded-[8px] border border-pebble bg-parchment/60 px-3.5 py-2.5 text-[15px] text-ink focus:border-ink focus:bg-paper focus:outline-none sm:max-w-md"
          />

          <div className="flex flex-wrap gap-1.5">
            {QUICK_FILTERS.map((tag) => (
              <button
                key={tag}
                type="button"
                onClick={() => setQuery((prev) => (prev === tag ? "" : tag))}
                className={`rounded-[4px] border px-2.5 py-1 text-[12px] font-medium transition ${
                  query === tag
                    ? "border-ink bg-ink text-paper"
                    : "border-ash bg-bone text-ink hover:border-ink"
                }`}
              >
                {tag}
              </button>
            ))}
          </div>
        </div>

        <div className="mt-5 overflow-x-auto">
          <table className="w-full border-collapse text-left text-[14px]">
            <thead>
              <tr className="border-b border-ash text-[12px] font-medium tracking-[0.06em] uppercase text-fossil">
                <th className="py-2.5 pr-4">Legacy Law &amp; Section</th>
                <th className="py-2.5 pr-4">Current Law &amp; Section</th>
                <th className="py-2.5 pr-4">Effective</th>
                <th className="py-2.5 pr-4">Topic</th>
                <th className="py-2.5 text-right">Action</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-ash/70">
              {loading ? (
                <tr>
                  <td colSpan={5} className="py-6 text-fossil">
                    Loading statutory crosswalk…
                  </td>
                </tr>
              ) : items.length === 0 ? (
                <tr>
                  <td colSpan={5} className="py-6 text-fossil">
                    No matching crosswalk entries for &ldquo;{query}&rdquo;.
                  </td>
                </tr>
              ) : (
                items.slice(0, 10).map((row) => (
                  <tr key={`${row.old_act}-${row.old_section}`} className="hover:bg-bone/60">
                    <td className="py-3 pr-4 text-smoke">
                      <span className="font-medium text-ink">{row.old_act}</span>
                      <div className="text-[12px] text-fossil">Sec {row.old_section}</div>
                    </td>
                    <td className="py-3 pr-4">
                      <span className="rounded-[4px] bg-buttercream px-2 py-0.5 text-[12px] font-medium text-ink">
                        {row.new_act} · Sec {row.new_section}
                      </span>
                    </td>
                    <td className="py-3 pr-4 text-[13px] text-fossil">{row.effective_from}</td>
                    <td className="py-3 pr-4 text-[13px] text-smoke">{row.topic}</td>
                    <td className="py-3 text-right">
                      <button
                        type="button"
                        onClick={() => onOpenActionSheet(row.related_card_id)}
                        className="whitespace-nowrap text-[13px] font-medium text-ink underline decoration-olive underline-offset-4 hover:text-olive"
                      >
                        Open Card →
                      </button>
                    </td>
                  </tr>
                ))
              )}
            </tbody>
          </table>
        </div>
      </div>
    </section>
  );
}
