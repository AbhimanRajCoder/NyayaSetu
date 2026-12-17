"use client";

import Link from "next/link";
import { pickText, UI_COPY } from "@/lib/i18n";
import type {
  ExampleQuery,
  HealthResponse,
  MetaResponse,
  QueryLanguage,
  UILanguage,
} from "@/lib/types";

interface HeroSearchConsoleProps {
  uiLang: UILanguage;
  meta: MetaResponse | null;
  health: HealthResponse | null;
  queryText: string;
  queryLang: QueryLanguage;
  stateCode: string;
  loading: boolean;
  validationError: string | null;
  onChangeText: (val: string) => void;
  onChangeLang: (lang: QueryLanguage) => void;
  onChangeState: (state: string) => void;
  onSubmitSearch: (overrideText?: string, overrideLang?: QueryLanguage, overrideState?: string) => void;
}

const FALLBACK_STATES = [
  { code: "IN", name: "All India (Pan-India Central Laws)" },
  { code: "MH", name: "Maharashtra (includes Maharashtra Rent Control Act, 1999)" },
  { code: "DL", name: "Delhi" },
  { code: "KA", name: "Karnataka" },
  { code: "UP", name: "Uttar Pradesh" },
];

const FALLBACK_LANGUAGES: Array<{ code: QueryLanguage; label: string }> = [
  { code: "auto", label: "Auto-detect script (EN + 22 Indian languages)" },
  { code: "en", label: "English" },
  { code: "hi", label: "Hindi / Hinglish (हिन्दी)" },
  { code: "as", label: "Assamese (অসমীয়া)" },
  { code: "bn", label: "Bengali (বাংলা)" },
  { code: "brx", label: "Bodo (बर')" },
  { code: "doi", label: "Dogri (डोगरी)" },
  { code: "gu", label: "Gujarati (ગુજરાતી)" },
  { code: "kn", label: "Kannada (ಕನ್ನಡ)" },
  { code: "ks", label: "Kashmiri (کٲشُر)" },
  { code: "kok", label: "Konkani (कोंकणी)" },
  { code: "mai", label: "Maithili (मैथिली)" },
  { code: "ml", label: "Malayalam (മലയാളം)" },
  { code: "mni", label: "Manipuri / Meitei (ꯃꯤꯇꯩ ꯂꯣꯟ)" },
  { code: "mr", label: "Marathi (मराठी)" },
  { code: "ne", label: "Nepali (नेपाली)" },
  { code: "or", label: "Odia (ଓଡ଼ିଆ)" },
  { code: "pa", label: "Punjabi (ਪੰਜਾਬੀ)" },
  { code: "sa", label: "Sanskrit (संस्कृतम्)" },
  { code: "sat", label: "Santali (ᱥᱟᱱᱛᱟᱲᱤ)" },
  { code: "sd", label: "Sindhi (سنڌي)" },
  { code: "ta", label: "Tamil (தமிழ்)" },
  { code: "te", label: "Telugu (తెలుగు)" },
  { code: "ur", label: "Urdu (اردو)" },
];

export function HeroSearchConsole({
  uiLang,
  meta,
  health,
  queryText,
  queryLang,
  stateCode,
  loading,
  validationError,
  onChangeText,
  onChangeLang,
  onChangeState,
  onSubmitSearch,
}: HeroSearchConsoleProps) {
  const states = meta?.states ?? FALLBACK_STATES;
  const languages = meta?.languages ?? FALLBACK_LANGUAGES;
  const examples: ExampleQuery[] = meta?.example_queries ?? [];
  const trimmedLen = queryText.trim().length;
  const isMH = stateCode.toUpperCase() === "MH";

  return (
    <section id="workspace" className="no-print mx-auto max-w-[1200px] px-4 pt-10 pb-14 sm:px-6 lg:pt-16 lg:pb-20">
      <div className="grid items-start gap-10 lg:grid-cols-[1.02fr_1.15fr] lg:gap-12">
        {/* Left: Maze Editorial Hero Headline Block */}
        <div className="pt-2">
          <Link
            href="/benchmarks"
            className="inline-flex items-center gap-2 rounded-[22px] border border-forest-ink bg-meadow px-3.5 py-1.5 text-[11px] font-medium tracking-[0.08em] uppercase text-forest-ink transition hover:bg-chartreuse"
          >
            <span>{pickText(UI_COPY.hero.pill, uiLang)}</span>
          </Link>

          <h1 className="font-editorial-hero mt-6 text-[42px] text-ink sm:text-[60px] lg:text-[74px]">
            {pickText(UI_COPY.hero.titleStart, uiLang)}{" "}
            <span className="underline decoration-olive decoration-2 underline-offset-[6px]">
              {pickText(UI_COPY.hero.titleAccent, uiLang)}
            </span>
          </h1>

          <p className="mt-6 max-w-[520px] text-[17px] leading-[1.55] text-fossil">
            {pickText(UI_COPY.hero.subtitle, uiLang)}
          </p>

          <div className="mt-8 flex flex-wrap items-center gap-3">
            <button
              type="button"
              onClick={() => {
                const el = document.getElementById("nyayasetu-query-input");
                el?.focus();
              }}
              className="rounded-[8px] bg-ink px-5 py-3 text-[15px] text-paper transition hover:bg-forest-ink"
            >
              {pickText(UI_COPY.hero.primaryCta, uiLang)}
            </button>
            <Link
              href="/domains"
              className="rounded-[8px] border border-ink px-5 py-3 text-[15px] text-ink transition hover:bg-sand"
            >
              {pickText(UI_COPY.hero.secondaryCta, uiLang)}
            </Link>
          </div>

          <div className="mt-8 border-t border-ash pt-5 text-[13px] text-smoke">
            {health
              ? `${health.cards_loaded} Action Cards · ${health.statute_sections_indexed.toLocaleString()} Central Statute Sections · All 22 Indian Languages · ${health.vector_dim}-dim ${health.model}`
              : pickText(UI_COPY.hero.trustLine, uiLang)}
          </div>
        </div>

        {/* Right: Maze Report Preview Styled Interactive Legal Router */}
        <div className="rounded-[16px] border border-ash bg-paper shadow-[var(--shadow-frame)]">
          {/* Chartreuse Header Band */}
          <div className="flex flex-wrap items-center justify-between gap-2 rounded-t-[15px] border-b border-ink/15 bg-chartreuse px-5 py-3.5">
            <span className="text-[11px] font-medium tracking-[0.08em] uppercase text-ink">
              {pickText(UI_COPY.console.headerLabel, uiLang)}
            </span>
            <span className="rounded-[4px] border border-ink/25 bg-paper/80 px-2 py-0.5 text-[11px] font-medium text-ink">
              {health?.api_key_configured ? "Param 2 Ready" : "Fallback Ready"}
            </span>
          </div>

          <form
            className="p-5 sm:p-6"
            onSubmit={(e) => {
              e.preventDefault();
              onSubmitSearch();
            }}
          >
            <div className="flex items-center justify-between gap-2">
              <label
                htmlFor="nyayasetu-query-input"
                className="text-[13px] font-medium text-ink"
              >
                {uiLang === "hi"
                  ? "अपनी समस्या अपने शब्दों में लिखें (10–1,000 अक्षर)"
                  : "Describe your situation in everyday words (10–1,000 chars)"}
              </label>
              {queryText.length > 0 && (
                <button
                  type="button"
                  onClick={() => onChangeText("")}
                  className="text-[12px] text-fossil underline underline-offset-2 hover:text-ink"
                >
                  {pickText(UI_COPY.console.clear, uiLang)}
                </button>
              )}
            </div>

            <textarea
              id="nyayasetu-query-input"
              rows={4}
              value={queryText}
              maxLength={1000}
              onChange={(e) => onChangeText(e.target.value)}
              placeholder={pickText(UI_COPY.console.placeholder, uiLang)}
              className="mt-2 w-full resize-y rounded-[8px] border border-pebble bg-parchment/60 px-3.5 py-3 text-[16px] leading-relaxed text-ink placeholder:text-fossil/75 focus:border-ink focus:bg-paper focus:outline-none"
            />

            <div className="mt-1.5 flex items-center justify-between text-[12px] text-fossil">
              <span>
                {trimmedLen < 10
                  ? pickText(UI_COPY.console.minCharsHint, uiLang)
                  : uiLang === "hi"
                  ? "खोज के लिए तैयार"
                  : "Ready to match"}
              </span>
              <span>{queryText.length} / 1000</span>
            </div>

            {validationError && (
              <div
                role="alert"
                className="mt-3 rounded-[8px] border border-alert-ink/30 bg-alert-bg px-3.5 py-2.5 text-[13px] text-alert-ink"
              >
                {validationError}
              </div>
            )}

            <div className="mt-4 grid gap-3 sm:grid-cols-2">
              <div>
                <label
                  htmlFor="nyayasetu-lang-select"
                  className="block text-[12px] font-medium text-smoke"
                >
                  {pickText(UI_COPY.console.langLabel, uiLang)}
                </label>
                <select
                  id="nyayasetu-lang-select"
                  value={queryLang}
                  onChange={(e) => onChangeLang(e.target.value as QueryLanguage)}
                  className="mt-1 w-full rounded-[8px] border border-pebble bg-paper px-3 py-2.5 text-[14px] text-ink focus:border-ink focus:outline-none"
                >
                  {languages.map((opt) => (
                    <option key={opt.code} value={opt.code}>
                      {opt.label}
                    </option>
                  ))}
                </select>
              </div>

              <div>
                <label
                  htmlFor="nyayasetu-state-select"
                  className="block text-[12px] font-medium text-smoke"
                >
                  {pickText(UI_COPY.console.stateLabel, uiLang)}
                </label>
                <select
                  id="nyayasetu-state-select"
                  value={stateCode}
                  onChange={(e) => onChangeState(e.target.value)}
                  className="mt-1 w-full rounded-[8px] border border-pebble bg-paper px-3 py-2.5 text-[14px] text-ink focus:border-ink focus:outline-none"
                >
                  {states.map((st) => (
                    <option key={st.code} value={st.code}>
                      {st.name}
                    </option>
                  ))}
                </select>
              </div>
            </div>

            <p className="mt-2 text-[12px] text-fossil">
              {isMH
                ? pickText(UI_COPY.console.mhNote, uiLang)
                : pickText(UI_COPY.console.nonMhNote, uiLang)}
            </p>

            {examples.length > 0 && (
              <div className="mt-4 border-t border-ash/70 pt-4">
                <p className="text-[12px] font-medium text-smoke">
                  {pickText(UI_COPY.console.examplesLabel, uiLang)}
                </p>
                <div className="mt-2 flex flex-wrap gap-1.5">
                  {examples.map((ex) => (
                    <button
                      key={ex.id}
                      type="button"
                      disabled={loading}
                      onClick={() => {
                        onChangeText(ex.text);
                        onChangeState(ex.state);
                        onSubmitSearch(ex.text, "auto", ex.state);
                      }}
                      className="rounded-[4px] border border-ash bg-bone px-2.5 py-1 text-left text-[12px] text-ink transition hover:border-ink hover:bg-sand disabled:opacity-50"
                    >
                      {pickText(ex.label, uiLang)}
                    </button>
                  ))}
                </div>
              </div>
            )}

            <button
              type="submit"
              disabled={loading}
              className="mt-5 flex w-full items-center justify-center rounded-[8px] bg-ink px-5 py-3 text-[15px] font-medium text-paper transition hover:bg-forest-ink disabled:cursor-not-allowed disabled:opacity-60"
            >
              {loading
                ? pickText(UI_COPY.console.searching, uiLang)
                : pickText(UI_COPY.console.submit, uiLang)}
            </button>
          </form>
        </div>
      </div>
    </section>
  );
}
