"use client";

import { pickText, UI_COPY } from "@/lib/i18n";
import type { CardMatchSummary, DetectedLanguage, UILanguage } from "@/lib/types";

interface LegalCardItemProps {
  card: CardMatchSummary;
  rank: number;
  uiLang: UILanguage;
  displayLang: DetectedLanguage;
  onOpenActionSheet: (cardId: string) => void;
}

export function LegalCardItem({
  card,
  rank,
  uiLang,
  displayLang,
  onOpenActionSheet,
}: LegalCardItemProps) {
  const effectiveLang = displayLang === "mr" ? "hi" : displayLang;
  const activeLang: UILanguage = uiLang === "hi" || effectiveLang === "hi" ? (uiLang === "hi" ? "hi" : "en") : "en";

  return (
    <article className="animate-rise-in rounded-[12px] border border-ash bg-paper p-5 sm:p-6">
      <div className="flex flex-wrap items-center justify-between gap-2">
        <div className="flex flex-wrap items-center gap-2">
          <span
            className={`rounded-[4px] px-2.5 py-1 text-[12px] font-medium text-ink ${
              card.strength === "strong"
                ? "bg-chartreuse"
                : "border border-ash bg-sand"
            }`}
          >
            {card.strength === "strong"
              ? pickText(UI_COPY.results.strongMatch, activeLang)
              : pickText(UI_COPY.results.possibleMatch, activeLang)}
          </span>
          <span className="rounded-[4px] border border-ash bg-parchment px-2 py-0.5 text-[11px] font-medium tracking-[0.06em] uppercase text-smoke">
            {card.category.replace("_", " ")}
          </span>
          <span className="rounded-[4px] border border-ash bg-bone px-2 py-0.5 text-[11px] text-fossil">
            {card.jurisdiction === "MH" ? "Maharashtra (MH)" : "Pan-India (IN)"}
          </span>
        </div>
        <span className="text-[12px] text-fossil">#{rank}</span>
      </div>

      <h3 className="font-editorial-heading mt-3 text-[22px] text-ink sm:text-[24px]">
        {pickText(card.title, activeLang)}
      </h3>

      {/* USP #4: Why this matched */}
      <div className="mt-3 rounded-[8px] border border-ash/80 bg-bone px-3.5 py-2.5 text-[13px]">
        <span className="font-medium text-ink">
          {pickText(UI_COPY.results.whyMatched, activeLang)}:{" "}
        </span>
        <span className="italic text-smoke">&ldquo;{card.matched_situation}&rdquo;</span>
      </div>

      {/* USP #5: Old-law Guard */}
      {card.is_replaced_law_alert && card.replaces && (
        <div className="mt-3 rounded-[8px] border border-saffron/40 bg-buttercream px-3.5 py-2.5 text-[13px] text-ink">
          <p className="font-medium">
            {pickText(UI_COPY.results.oldLawPrefix, activeLang)}: {card.replaces}
          </p>
          {card.replaced_law_note && (
            <p className="mt-0.5 text-smoke">{pickText(card.replaced_law_note, activeLang)}</p>
          )}
        </div>
      )}

      <p className="mt-3.5 text-[15px] leading-[1.6] text-ink">
        {pickText(card.plain, activeLang)}
      </p>

      {/* Official Statutory Passage */}
      <blockquote className="mt-4 rounded-r-[8px] border-l-2 border-ink bg-parchment px-4 py-3 text-[13px] leading-relaxed text-smoke">
        <div className="mb-1 flex flex-wrap items-center justify-between gap-2 font-medium text-ink">
          <span>
            {card.source_act} · {card.source_section}
          </span>
          <span className="text-[12px] font-normal text-fossil">
            {pickText(UI_COPY.results.checkedOn, activeLang)}: {card.checked_on}
          </span>
        </div>
        <p>{card.source_passage}</p>
      </blockquote>

      <div className="mt-3.5 flex flex-wrap items-center justify-between gap-3 text-[13px]">
        <p className="max-w-2xl text-fossil">
          <span className="font-medium text-smoke">
            {pickText(UI_COPY.results.limitsLabel, activeLang)}:{" "}
          </span>
          {pickText(card.limits, activeLang)}
        </p>
      </div>

      <div className="mt-4 flex flex-wrap items-center justify-between gap-3 border-t border-ash/70 pt-4">
        <a
          href={card.source_url}
          target="_blank"
          rel="noopener noreferrer"
          className="text-[14px] font-medium text-ink underline decoration-olive underline-offset-4 hover:text-olive"
        >
          {pickText(UI_COPY.results.officialLink, activeLang)}
        </a>
        <button
          type="button"
          onClick={() => onOpenActionSheet(card.card_id)}
          className="rounded-[8px] bg-ink px-4 py-2.5 text-[14px] font-medium text-paper transition hover:bg-forest-ink"
        >
          {pickText(UI_COPY.results.openActionSheet, activeLang)}
        </button>
      </div>
    </article>
  );
}
