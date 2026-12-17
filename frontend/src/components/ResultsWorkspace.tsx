"use client";

import { LANGUAGE_DISPLAY_NAMES, pickText, UI_COPY } from "@/lib/i18n";
import type { ClarifyResponse, SearchResponse, UILanguage } from "@/lib/types";
import { LegalCardItem } from "./LegalCardItem";

interface ResultsWorkspaceProps {
  uiLang: UILanguage;
  response: SearchResponse | null;
  clarifyState: ClarifyResponse | null;
  clarifyLoading: boolean;
  onSelectClarifyChip: (chipId: string) => void;
  onOpenActionSheet: (cardId: string, chipId?: string | null) => void;
}

export function ResultsWorkspace({
  uiLang,
  response,
  clarifyState,
  clarifyLoading,
  onSelectClarifyChip,
  onOpenActionSheet,
}: ResultsWorkspaceProps) {
  if (!response) return null;

  const activeCards = clarifyState ? clarifyState.cards : response.results;
  const activeChipId = clarifyState?.selected_chip_id ?? null;

  const modeBadge =
    response.retrieval_mode === "saved_example"
      ? { label: "Saved Result (Precomputed Param 2)", cls: "bg-chartreuse text-ink border-ink/20" }
      : response.retrieval_mode === "keyword_fallback"
      ? {
          label: "Keyword Fallback Mode (Param 2 API unreachable)",
          cls: "bg-buttercream text-ink border-saffron/40",
        }
      : { label: "Live Param 2 Embedding", cls: "bg-meadow text-forest-ink border-forest-ink/30" };

  return (
    <section
      id="results-panel"
      aria-live="polite"
      className="no-print mx-auto max-w-[1200px] px-4 pb-14 sm:px-6"
    >
      <div className="rounded-[16px] border border-ash bg-parchment p-5 sm:p-8">
        {/* Status & Retrieval Mode Header */}
        <div className="flex flex-wrap items-center justify-between gap-3 border-b border-ash pb-4">
          <div className="flex flex-wrap items-center gap-2">
            <span className={`rounded-[4px] border px-2.5 py-1 text-[12px] font-medium ${modeBadge.cls}`}>
              {modeBadge.label}
            </span>
            <span className="rounded-[4px] border border-ash bg-paper px-2.5 py-1 text-[12px] text-smoke">
              State: {response.state_applied}
            </span>
            <span className="rounded-[4px] border border-ash bg-paper px-2.5 py-1 text-[12px] text-smoke">
              Detected: {LANGUAGE_DISPLAY_NAMES[response.detected_lang] ?? response.detected_lang.toUpperCase()}
            </span>
          </div>
          <span className="text-[12px] text-fossil">
            {response.detected_lang !== "en" && response.detected_lang !== "hi"
              ? "Matched cross-lingually via Param 2; verified card shown in EN / HI · Query never stored"
              : uiLang === "hi"
              ? "गोपनीयता: आपका प्रश्न सहेजा नहीं गया है"
              : "Privacy: your query text is never logged or stored"}
          </span>
        </div>

        {/* 1. Safety Alerts (112 / 181 / 1098 / 1930) */}
        {response.safety_alerts.length > 0 && (
          <div className="mt-5 space-y-3">
            {response.safety_alerts.map((alert, idx) => (
              <div
                key={`${alert.kind}-${idx}`}
                role="alert"
                className="rounded-[12px] border border-alert-ink/50 bg-alert-bg p-4 text-alert-ink"
              >
                <div className="flex flex-wrap items-center justify-between gap-2">
                  <span className="text-[12px] font-semibold tracking-[0.06em] uppercase">
                    {alert.kind === "immediate_danger"
                      ? "Emergency Safety Priority"
                      : "Cyber Fraud Golden-Hour Alert"}
                  </span>
                  <div className="flex flex-wrap gap-1.5">
                    {alert.helplines.map((num) => (
                      <a
                        key={num}
                        href={`tel:${num}`}
                        className="rounded-[4px] bg-alert-ink px-2.5 py-1 text-[12px] font-semibold text-paper hover:opacity-90"
                      >
                        Call {num}
                      </a>
                    ))}
                  </div>
                </div>
                <p className="mt-2 text-[14px] leading-relaxed">
                  {pickText(alert.message, uiLang)}
                </p>
              </div>
            ))}
          </div>
        )}

        {/* 2. Legacy Law Citation Translations */}
        {response.old_law_translations.length > 0 && (
          <div className="mt-5 rounded-[12px] border border-saffron/40 bg-buttercream p-4">
            <p className="text-[12px] font-semibold tracking-[0.06em] uppercase text-ink">
              Legacy Law Citation Detected & Updated (2024–2025 Reforms)
            </p>
            <div className="mt-2 space-y-2">
              {response.old_law_translations.map((ref) => (
                <div key={ref.legacy_citation} className="text-[14px] text-ink">
                  <span className="font-medium line-through decoration-alert-ink/70">
                    {ref.legacy_citation}
                  </span>{" "}
                  → <span className="font-semibold">{ref.current_law}</span>{" "}
                  <span className="text-smoke">({pickText(ref.note, uiLang)})</span>
                </div>
              ))}
            </div>
          </div>
        )}

        {/* 3. Clarification Chips (F8) */}
        {response.clarify_options.length > 0 && activeCards.length > 0 && (
          <div className="mt-5 rounded-[12px] border border-ash bg-paper p-4">
            <p className="text-[13px] font-medium text-ink">
              {pickText(UI_COPY.results.clarifyTitle, uiLang)}
            </p>
            <div className="mt-2.5 flex flex-wrap gap-2">
              {response.clarify_options.map((chip) => {
                const isSelected = activeChipId === chip.chip_id;
                return (
                  <button
                    key={chip.chip_id}
                    type="button"
                    disabled={clarifyLoading}
                    onClick={() => onSelectClarifyChip(chip.chip_id)}
                    className={`rounded-[8px] border px-3.5 py-2 text-[13px] font-medium transition ${
                      isSelected
                        ? "border-ink bg-ink text-paper"
                        : "border-ash bg-sand text-ink hover:border-ink"
                    }`}
                  >
                    {pickText(chip.label, uiLang)}
                  </button>
                );
              })}
            </div>

            {clarifyState?.extra_note && (
              <div className="mt-3 rounded-[8px] border border-ash bg-bone px-3.5 py-2.5 text-[13px] text-ink">
                <p>{pickText(clarifyState.extra_note, uiLang)}</p>
                {clarifyState.extra_steps.length > 0 && (
                  <ul className="mt-1.5 list-disc pl-5 text-smoke">
                    {clarifyState.extra_steps.map((s, i) => (
                      <li key={i}>{s}</li>
                    ))}
                  </ul>
                )}
              </div>
            )}
          </div>
        )}

        {/* 4. Matched Legal Cards */}
        {activeCards.length > 0 && (
          <div className="mt-6 space-y-5">
            {activeCards.map((card, index) => (
              <LegalCardItem
                key={card.card_id}
                card={card}
                rank={index + 1}
                uiLang={uiLang}
                displayLang={response.detected_lang}
                onOpenActionSheet={(cid) => onOpenActionSheet(cid, activeChipId)}
              />
            ))}
          </div>
        )}

        {/* 5. Statute-Only Notice */}
        {response.status === "statute_only" && response.statute_only_notice && (
          <div className="mt-5 rounded-[12px] border border-saffron/40 bg-buttercream p-5 text-ink">
            <p className="text-[12px] font-semibold tracking-[0.06em] uppercase">
              Direct Central Statute Match (No Pre-Written Action Card)
            </p>
            <p className="mt-1.5 text-[15px] leading-relaxed">
              {pickText(response.statute_only_notice, uiLang)}
            </p>
          </div>
        )}

        {/* 6. Layer-2 Official Statute Sections */}
        {response.statute_references.length > 0 && (
          <div className="mt-6 rounded-[12px] border border-ash bg-paper p-5">
            <h4 className="font-editorial-heading text-[20px] text-ink">
              {pickText(UI_COPY.results.statutesTitle, uiLang)}
            </h4>
            <div className="mt-3 space-y-3">
              {response.statute_references.map((st) => (
                <details
                  key={st.chunk_id}
                  open={response.status === "statute_only"}
                  className="rounded-[8px] border border-ash bg-bone px-4 py-3"
                >
                  <summary className="cursor-pointer list-none font-medium text-ink">
                    <div className="flex flex-wrap items-center justify-between gap-2">
                      <span>
                        {st.act_name} · {st.section} — {st.heading}
                      </span>
                      <span
                        className={`rounded-[4px] px-2 py-0.5 text-[11px] ${
                          st.strength === "strong" ? "bg-chartreuse text-ink" : "bg-sand text-smoke"
                        }`}
                      >
                        {st.strength === "strong" ? "Strong section" : "Related section"}
                      </span>
                    </div>
                  </summary>
                  <p className="mt-2.5 text-[14px] leading-relaxed text-smoke">{st.text}</p>
                  <div className="mt-2 flex flex-wrap items-center justify-between gap-2 text-[12px] text-fossil">
                    {st.replaces ? <span>Replaces: {st.replaces}</span> : <span />}
                    <a
                      href={st.official_url}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="font-medium text-ink underline decoration-olive underline-offset-4"
                    >
                      India Code Source ↗
                    </a>
                  </div>
                </details>
              ))}
            </div>
          </div>
        )}

        {/* 7. Honest Abstention ("Not Sure") Screen */}
        {response.status === "no_match" && response.no_match && (
          <div className="mt-6 rounded-[12px] border border-ash bg-paper p-6 sm:p-8">
            <span className="rounded-[4px] bg-sand px-2.5 py-1 text-[12px] font-medium text-ink">
              Honest Abstention · Below Confidence Threshold
            </span>
            <h3 className="font-editorial-heading mt-3 text-[26px] text-ink">
              {pickText(UI_COPY.results.noMatchTitle, uiLang)}
            </h3>
            <p className="mt-2 max-w-2xl text-[15px] leading-relaxed text-smoke">
              {pickText(response.no_match.message, uiLang)}
            </p>

            <div className="mt-5 rounded-[12px] border border-forest-ink/30 bg-meadow p-4">
              <p className="text-[14px] font-semibold text-forest-ink">
                {response.no_match.legal_aid_name} — Call {response.no_match.legal_aid_helpline}
              </p>
              <p className="mt-1 text-[13px] text-forest-ink/90">
                {uiLang === "hi"
                  ? "मुफ्त कानूनी सलाह और सहायता के लिए राष्ट्रीय विधिक सेवा प्राधिकरण (NALSA) हेल्पलाइन 15100 पर कॉल करें।"
                  : "Free legal advice and representation across India via NALSA."}
              </p>
            </div>

            <div className="mt-5">
              <p className="text-[12px] font-medium tracking-[0.06em] uppercase text-fossil">
                Covered Legal Topics in NyayaSetu
              </p>
              <div className="mt-2 flex flex-wrap gap-2">
                {response.no_match.covered_topics.map((topic) => (
                  <span
                    key={topic}
                    className="rounded-[4px] border border-ash bg-bone px-2.5 py-1 text-[12px] text-ink"
                  >
                    {topic}
                  </span>
                ))}
              </div>
            </div>
          </div>
        )}
      </div>
    </section>
  );
}
