"use client";

import { useState } from "react";
import { listCards } from "@/lib/api";
import { DOMAIN_SPECS, pickText } from "@/lib/i18n";
import type { CardCategory, LegalCard, UILanguage } from "@/lib/types";

interface DomainsGridProps {
  uiLang: UILanguage;
  stateCode: string;
  onOpenActionSheet: (cardId: string) => void;
}

export function DomainsGrid({ uiLang, stateCode, onOpenActionSheet }: DomainsGridProps) {
  const [selectedCategory, setSelectedCategory] = useState<CardCategory | null>(null);
  const [domainCards, setDomainCards] = useState<LegalCard[]>([]);
  const [loading, setLoading] = useState(false);

  async function handleSelectDomain(category: CardCategory) {
    if (selectedCategory === category) {
      setSelectedCategory(null);
      return;
    }
    setSelectedCategory(category);
    setLoading(true);
    try {
      // If user clicks 'rent' while non-MH state is selected, show MH cards explicitly with MH label.
      const queryState = category === "rent" ? "MH" : stateCode;
      const items = await listCards({ category, state: queryState });
      setDomainCards(items);
    } catch {
      setDomainCards([]);
    } finally {
      setLoading(false);
    }
  }

  return (
    <section id="domains" className="no-print mx-auto max-w-[1200px] px-4 py-16 sm:px-6 lg:py-20">
      {/* Lattice Section Header Rhythm: Pill Badge -> Heading -> Description */}
      <div className="flex flex-col justify-between gap-6 md:flex-row md:items-end">
        <div>
          <span className="inline-flex items-center rounded-[22px] border border-forest-ink bg-meadow px-3.5 py-1.5 text-[11px] font-medium tracking-[0.08em] uppercase text-forest-ink">
            Coverage · 90 Action Cards + 23 Active Central Acts →
          </span>
          <h2 className="font-editorial-display mt-4 text-[34px] text-ink sm:text-[46px]">
            {uiLang === "hi"
              ? "रोज़मर्रा के नागरिक विवाद, 9 श्रेणियों में"
              : "Everyday citizen disputes, organized by domain"}
          </h2>
        </div>
        <p className="max-w-md text-[16px] leading-relaxed text-fossil">
          {uiLang === "hi"
            ? "किसी भी विषय पर क्लिक करके उसके सत्यापित कार्ड और एक्शन शीट सीधे खोलें।"
            : "Click any pastel specimen card to inspect its reviewed provisions and open an Action Sheet directly."}
        </p>
      </div>

      {/* 3x3 Lattice Pastel Card Grid */}
      <div className="mt-10 grid gap-5 sm:grid-cols-2 lg:grid-cols-3">
        {DOMAIN_SPECS.map((domain) => {
          const isOpen = selectedCategory === domain.id;
          return (
            <button
              key={domain.id}
              type="button"
              onClick={() => handleSelectDomain(domain.id)}
              className={`group flex flex-col justify-between rounded-[14px] border p-6 text-left transition ${
                domain.pastelClass
              } ${
                isOpen
                  ? "border-ink ring-1 ring-ink"
                  : "border-ink/15 hover:border-ink/60"
              }`}
            >
              <div>
                <div className="flex items-center justify-between gap-2">
                  <span className="rounded-[22px] border border-forest-ink/40 bg-paper/75 px-2.5 py-1 text-[11px] font-medium tracking-[0.06em] uppercase text-forest-ink">
                    {pickText(domain.jurisdictionBadge, uiLang)}
                  </span>
                  <span className="text-[12px] font-medium text-forest-ink/80">
                    {domain.cardCount} cards
                  </span>
                </div>
                <h3 className="font-editorial-heading mt-4 text-[22px] text-forest-ink">
                  {pickText(domain.title, uiLang)}
                </h3>
                <p className="mt-1 text-[12px] font-medium text-lichen">{domain.statute}</p>
                <p className="mt-2.5 text-[14px] leading-relaxed text-forest-ink/85">
                  {pickText(domain.description, uiLang)}
                </p>
              </div>
              <span className="mt-5 inline-flex items-center text-[13px] font-medium text-forest-ink underline decoration-forest-ink/40 underline-offset-4 group-hover:decoration-forest-ink">
                {isOpen
                  ? uiLang === "hi"
                    ? "कार्ड छिपाएं ↑"
                    : "Hide cards ↑"
                  : uiLang === "hi"
                  ? "सभी कार्ड देखें →"
                  : "Explore cards →"}
              </span>
            </button>
          );
        })}
      </div>

      {/* Inline Domain Card Explorer */}
      {selectedCategory && (
        <div className="animate-rise-in mt-6 rounded-[14px] border border-ink/25 bg-paper p-5 sm:p-6">
          <div className="flex flex-wrap items-center justify-between gap-2 border-b border-ash pb-3">
            <div>
              <h3 className="font-editorial-heading text-[22px] text-ink">
                {pickText(
                  DOMAIN_SPECS.find((d) => d.id === selectedCategory)?.title ?? {
                    en: selectedCategory,
                    hi: selectedCategory,
                  },
                  uiLang
                )}
              </h3>
              {selectedCategory === "rent" && stateCode.toUpperCase() !== "MH" && (
                <p className="mt-0.5 text-[12px] text-saffron">
                  Showing Maharashtra-scoped cards (hidden from search when State is {stateCode}).
                </p>
              )}
            </div>
            <button
              type="button"
              onClick={() => setSelectedCategory(null)}
              className="rounded-[6px] border border-ash px-3 py-1 text-[12px] text-smoke hover:border-ink"
            >
              Close ×
            </button>
          </div>

          {loading ? (
            <p className="py-6 text-[14px] text-fossil">Loading domain cards…</p>
          ) : (
            <div className="mt-4 grid gap-3 sm:grid-cols-2">
              {domainCards.map((card) => (
                <div
                  key={card.id}
                  className="flex flex-col justify-between rounded-[12px] border border-ash bg-bone p-4"
                >
                  <div>
                    <div className="flex items-center justify-between gap-2 text-[11px] text-fossil">
                      <span>
                        {card.source.act} · {card.source.section}
                      </span>
                      <span>{card.jurisdiction}</span>
                    </div>
                    <h4 className="mt-1.5 text-[16px] font-medium text-ink">
                      {pickText(card.title, uiLang)}
                    </h4>
                    <p className="mt-1.5 line-clamp-2 text-[13px] text-smoke">
                      {pickText(card.plain, uiLang)}
                    </p>
                  </div>
                  <div className="mt-3 flex items-center justify-between border-t border-ash/70 pt-2.5">
                    <span className="text-[11px] text-fossil">
                      Checked {card.status.checked_on}
                    </span>
                    <button
                      type="button"
                      onClick={() => onOpenActionSheet(card.id)}
                      className="text-[13px] font-medium text-ink underline decoration-olive underline-offset-4"
                    >
                      Action Sheet →
                    </button>
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>
      )}
    </section>
  );
}
