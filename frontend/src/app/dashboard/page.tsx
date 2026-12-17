"use client";

import { Suspense, useEffect, useRef, useState } from "react";
import { useSearchParams } from "next/navigation";
import { DashboardShell } from "@/components/DashboardShell";
import { ResultsWorkspace } from "@/components/ResultsWorkspace";
import { useSaaS } from "@/components/SaaSProvider";
import { ApiClientError, clarifyResults, searchLaw } from "@/lib/api";
import { pickText, UI_COPY } from "@/lib/i18n";
import type { ClarifyResponse, ExampleQuery, QueryLanguage, SearchResponse } from "@/lib/types";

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
  { code: "mr", label: "Marathi (मराठी)" },
  { code: "ta", label: "Tamil (தமிழ்)" },
  { code: "bn", label: "Bengali (বাংলা)" },
  { code: "te", label: "Telugu (తెలుగు)" },
  { code: "gu", label: "Gujarati (ગુજરાતી)" },
];

function RouterWorkspaceInner() {
  const { uiLang, stateCode, setStateCode, meta, openActionSheet } = useSaaS();
  const searchParams = useSearchParams();
  const autoRanSample = useRef(false);

  const [queryText, setQueryText] = useState("");
  const [queryLang, setQueryLang] = useState<QueryLanguage>("auto");
  const [loading, setLoading] = useState(false);
  const [validationError, setValidationError] = useState<string | null>(null);
  const [searchResponse, setSearchResponse] = useState<SearchResponse | null>(null);
  const [clarifyState, setClarifyState] = useState<ClarifyResponse | null>(null);
  const [clarifyLoading, setClarifyLoading] = useState(false);

  const states = meta?.states ?? FALLBACK_STATES;
  const languages = meta?.languages ?? FALLBACK_LANGUAGES;
  const examples: ExampleQuery[] = (meta?.example_queries ?? []).slice(0, 4);
  const isMH = stateCode.toUpperCase() === "MH";

  async function runSearch(
    overrideText?: string,
    overrideLang?: QueryLanguage,
    overrideState?: string
  ) {
    const activeText = (overrideText ?? queryText).trim();
    const activeLang = overrideLang ?? queryLang;
    const activeState = overrideState ?? stateCode;

    if (activeText.length < 10) {
      setValidationError(
        uiLang === "hi"
          ? "कृपया अपनी समस्या कम से कम 10 अक्षरों में लिखें।"
          : "Please enter at least 10 characters describing your problem."
      );
      return;
    }

    setValidationError(null);
    setLoading(true);
    setClarifyState(null);

    try {
      const res = await searchLaw({ text: activeText, lang: activeLang, state: activeState });
      setSearchResponse(res);
    } catch (err) {
      if (err instanceof ApiClientError && err.bilingualMessage) {
        setValidationError(pickText(err.bilingualMessage, uiLang));
      } else {
        setValidationError(
          err instanceof Error
            ? `${err.message} (Ensure FastAPI backend is running on port 8000)`
            : "Search request failed."
        );
      }
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    if (autoRanSample.current) return;
    if (searchParams.get("sample") === "wages") {
      autoRanSample.current = true;
      const sampleText =
        "Boss pichle do mahine se tankhwah rok kar baithe hain aur HR koi reply nahi de raha";
      setQueryText(sampleText);
      setQueryLang("auto");
      setStateCode("IN");
      void runSearch(sampleText, "auto", "IN");
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [searchParams]);

  async function handleSelectClarifyChip(chipId: string) {
    if (!searchResponse || searchResponse.results.length === 0) return;
    setClarifyLoading(true);
    try {
      const res = await clarifyResults({
        candidate_card_ids: searchResponse.results.map((r) => r.card_id),
        selected_chip_id: chipId,
        lang: searchResponse.detected_lang,
        state: searchResponse.state_applied,
      });
      setClarifyState(res);
    } catch {
      // Keep original ordering
    } finally {
      setClarifyLoading(false);
    }
  }

  return (
    <DashboardShell
      title={uiLang === "hi" ? "समस्या खोजें (Legal Router)" : "Solve a Legal Problem"}
      subtitle={
        uiLang === "hi"
          ? "22 भाषाओं में समस्या लिखें · Param 2 से सटीक कानून व एक्शन शीट पाएं"
          : "Describe your situation in any of 22 Indian languages · Get verified law & Action Sheets"
      }
    >
      {/* Focused Search Card */}
      <div className="rounded-[14px] border border-ash bg-paper">
        <div className="flex flex-wrap items-center justify-between gap-2 rounded-t-[13px] border-b border-ink/10 bg-chartreuse px-5 py-3">
          <span className="text-[11px] font-medium tracking-[0.08em] uppercase text-ink">
            {pickText(UI_COPY.console.headerLabel, uiLang)}
          </span>
          <span className="text-[11px] font-medium text-ink/80">
            Input: 22 Languages · Output: EN / HI
          </span>
        </div>

        <form
          onSubmit={(e) => {
            e.preventDefault();
            void runSearch();
          }}
          className="space-y-4 p-5 sm:p-6"
        >
          <div>
            <div className="mb-1.5 flex items-center justify-between text-[12px] text-fossil">
              <label htmlFor="dashboard-query-input" className="font-medium text-ink">
                {uiLang === "hi" ? "अपनी समस्या विस्तार से लिखें" : "Describe your situation"}
              </label>
              <span>
                {queryText.trim().length} / 1000 · {pickText(UI_COPY.console.minCharsHint, uiLang)}
              </span>
            </div>
            <textarea
              id="dashboard-query-input"
              rows={3}
              maxLength={1000}
              value={queryText}
              onChange={(e) => {
                setQueryText(e.target.value);
                if (validationError) setValidationError(null);
              }}
              placeholder={pickText(UI_COPY.console.placeholder, uiLang)}
              className="w-full resize-y rounded-[8px] border border-pebble bg-parchment/50 px-3.5 py-3 text-[15px] text-ink placeholder:text-fossil/70 focus:border-ink focus:bg-paper focus:outline-none"
            />
          </div>

          <div className="grid gap-3 sm:grid-cols-2">
            <div>
              <label htmlFor="dash-lang" className="mb-1 block text-[12px] font-medium text-smoke">
                {pickText(UI_COPY.console.langLabel, uiLang)}
              </label>
              <select
                id="dash-lang"
                value={queryLang}
                onChange={(e) => setQueryLang(e.target.value as QueryLanguage)}
                className="w-full rounded-[8px] border border-pebble bg-paper px-3 py-2 text-[14px] text-ink focus:border-ink focus:outline-none"
              >
                {languages.map((l) => (
                  <option key={l.code} value={l.code}>
                    {l.label}
                  </option>
                ))}
              </select>
            </div>

            <div>
              <label htmlFor="dash-state" className="mb-1 block text-[12px] font-medium text-smoke">
                {pickText(UI_COPY.console.stateLabel, uiLang)}
              </label>
              <select
                id="dash-state"
                value={stateCode}
                onChange={(e) => setStateCode(e.target.value)}
                className="w-full rounded-[8px] border border-pebble bg-paper px-3 py-2 text-[14px] text-ink focus:border-ink focus:outline-none"
              >
                {states.map((st) => (
                  <option key={st.code} value={st.code}>
                    {st.name}
                  </option>
                ))}
              </select>
            </div>
          </div>

          <p className="text-[12px] text-fossil">
            {isMH
              ? pickText(UI_COPY.console.mhNote, uiLang)
              : pickText(UI_COPY.console.nonMhNote, uiLang)}
          </p>

          {validationError && (
            <div
              role="alert"
              className="rounded-[8px] border border-alert-ink/40 bg-alert-bg px-3.5 py-2.5 text-[13px] text-alert-ink"
            >
              {validationError}
            </div>
          )}

          <div className="flex flex-wrap items-center gap-3">
            <button
              type="submit"
              disabled={loading}
              className="rounded-[8px] bg-ink px-5 py-2.5 text-[14px] font-medium text-paper transition hover:bg-forest-ink disabled:opacity-60"
            >
              {loading
                ? pickText(UI_COPY.console.searching, uiLang)
                : pickText(UI_COPY.console.submit, uiLang)}
            </button>
            {queryText && (
              <button
                type="button"
                onClick={() => {
                  setQueryText("");
                  setSearchResponse(null);
                  setClarifyState(null);
                  setValidationError(null);
                }}
                className="rounded-[8px] border border-ash bg-bone px-4 py-2.5 text-[14px] text-ink hover:bg-sand"
              >
                {pickText(UI_COPY.console.clear, uiLang)}
              </button>
            )}
          </div>

          {examples.length > 0 && (
            <div className="border-t border-ash pt-3.5">
              <p className="mb-2 text-[11px] font-medium tracking-[0.06em] uppercase text-fossil">
                {pickText(UI_COPY.console.examplesLabel, uiLang)}
              </p>
              <div className="flex flex-wrap gap-2">
                {examples.map((ex) => (
                  <button
                    key={ex.id}
                    type="button"
                    onClick={() => {
                      setQueryText(ex.text);
                      setQueryLang("auto");
                      setStateCode(ex.state);
                      void runSearch(ex.text, "auto", ex.state);
                    }}
                    className="rounded-[22px] border border-ash bg-bone px-3 py-1 text-[12px] text-ink transition hover:border-ink hover:bg-sand"
                  >
                    {pickText(ex.label, uiLang)}
                  </button>
                ))}
              </div>
            </div>
          )}
        </form>
      </div>

      {/* Results Area */}
      <div className="mt-6">
        <ResultsWorkspace
          uiLang={uiLang}
          response={searchResponse}
          clarifyState={clarifyState}
          clarifyLoading={clarifyLoading}
          onSelectClarifyChip={handleSelectClarifyChip}
          onOpenActionSheet={(cardId, chipId) =>
            openActionSheet(cardId, searchResponse?.detected_lang ?? uiLang, chipId)
          }
        />
      </div>
    </DashboardShell>
  );
}

export default function DashboardPage() {
  return (
    <Suspense fallback={null}>
      <RouterWorkspaceInner />
    </Suspense>
  );
}
