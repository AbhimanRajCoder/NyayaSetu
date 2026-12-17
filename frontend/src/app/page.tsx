"use client";

import Link from "next/link";
import { useState } from "react";
import { EditorialProcessBand } from "@/components/EditorialProcessBand";
import { HeroSearchConsole } from "@/components/HeroSearchConsole";
import { ResultsWorkspace } from "@/components/ResultsWorkspace";
import { useSaaS } from "@/components/SaaSProvider";
import { ApiClientError, clarifyResults, searchLaw } from "@/lib/api";
import { pickText } from "@/lib/i18n";
import type { ClarifyResponse, QueryLanguage, SearchResponse } from "@/lib/types";

export default function HomePage() {
  const { uiLang, stateCode, setStateCode, meta, health, openActionSheet } = useSaaS();

  const [queryText, setQueryText] = useState("");
  const [queryLang, setQueryLang] = useState<QueryLanguage>("auto");
  const [searchLoading, setSearchLoading] = useState(false);
  const [validationError, setValidationError] = useState<string | null>(null);

  const [searchResponse, setSearchResponse] = useState<SearchResponse | null>(null);
  const [clarifyState, setClarifyState] = useState<ClarifyResponse | null>(null);
  const [clarifyLoading, setClarifyLoading] = useState(false);

  async function handleSubmitSearch(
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
    setSearchLoading(true);
    setClarifyState(null);

    try {
      const res = await searchLaw({
        text: activeText,
        lang: activeLang,
        state: activeState,
      });
      setSearchResponse(res);
      setTimeout(() => {
        document.getElementById("results-panel")?.scrollIntoView({ behavior: "smooth", block: "start" });
      }, 60);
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
      setSearchLoading(false);
    }
  }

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
      // Keep original ordering if clarification call fails.
    } finally {
      setClarifyLoading(false);
    }
  }

  const saasModules = [
    {
      href: "/domains",
      badge: uiLang === "hi" ? "9 क्षेत्र · 90 कार्ड" : "9 Domains · 90 Cards",
      title: uiLang === "hi" ? "कानूनी क्षेत्र एक्सप्लोरर" : "9 Legal Domains & Action Cards",
      desc:
        uiLang === "hi"
          ? "वेतन, उपभोक्ता, साइबर, पुलिस, RTI, परिवार व महाराष्ट्र किराया कार्ड अलग पेज पर देखें।"
          : "Browse all 90 bilingual Action Cards across 9 everyday Indian domains with state isolation.",
      cta: uiLang === "hi" ? "डोमेन खोलें →" : "Open Domains →",
      bg: "bg-mint-surface",
    },
    {
      href: "/crosswalk",
      badge: uiLang === "hi" ? "2024–2025 सुधार" : "2024–2025 Reforms",
      title: uiLang === "hi" ? "पुराना-नया कानून क्रॉसवॉक" : "Legacy-to-New Law Crosswalk",
      desc:
        uiLang === "hi"
          ? "IPC, CrPC, IEA और पुराने श्रम कानूनों की जगह नई धाराएं तुरंत खोजें।"
          : "Translate repealed IPC, CrPC, Evidence Act, and old Labour Acts to BNS, BNSS & 2020 Codes.",
      cta: uiLang === "hi" ? "क्रॉसवॉक खोलें →" : "Open Crosswalk →",
      bg: "bg-buttercream",
    },
    {
      href: "/benchmarks",
      badge: uiLang === "hi" ? "22 भाषाएं · पारदर्शिता" : "22 Languages · Audits",
      title: uiLang === "hi" ? "बेंचमार्क व मॉडल पारदर्शिता" : "Benchmarks & Model Disclosure",
      desc:
        uiLang === "hi"
          ? "25 अनदेखे प्रश्नों का टेस्ट, 22 भारतीय भाषाओं के परिणाम और प्रत्येक AI कॉल का विवरण।"
          : "Inspect the 25-query unseen held-out test, 22-language scores, and every Param 2 call.",
      cta: uiLang === "hi" ? "बेंचमार्क देखें →" : "View Benchmarks →",
      bg: "bg-lavender-surface",
    },
  ];

  return (
    <>
      <HeroSearchConsole
        uiLang={uiLang}
        meta={meta}
        health={health}
        queryText={queryText}
        queryLang={queryLang}
        stateCode={stateCode}
        loading={searchLoading}
        validationError={validationError}
        onChangeText={(val) => {
          setQueryText(val);
          if (validationError) setValidationError(null);
        }}
        onChangeLang={setQueryLang}
        onChangeState={setStateCode}
        onSubmitSearch={handleSubmitSearch}
      />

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

      {/* SaaS Workspace Navigation Cards */}
      <section className="no-print mx-auto max-w-[1200px] px-4 pb-16 sm:px-6">
        <div className="mb-6 flex flex-col justify-between gap-2 sm:flex-row sm:items-end">
          <div>
            <span className="inline-flex items-center rounded-[22px] border border-forest-ink bg-paper px-3 py-1 text-[11px] font-medium tracking-[0.08em] uppercase text-forest-ink">
              {uiLang === "hi" ? "समर्पित मॉड्यूल" : "Explore Dedicated Modules"}
            </span>
            <h2 className="font-editorial-display mt-3 text-[28px] text-ink sm:text-[36px]">
              {uiLang === "hi"
                ? "हर कानूनी टूल के लिए अलग वर्कस्पेस"
                : "Focused SaaS workspaces for every legal task"}
            </h2>
          </div>
        </div>
        <div className="grid gap-5 md:grid-cols-3">
          {saasModules.map((mod) => (
            <Link
              key={mod.href}
              href={mod.href}
              className={`group flex flex-col justify-between rounded-[14px] border border-ink/15 p-6 transition hover:border-ink ${mod.bg}`}
            >
              <div>
                <span className="inline-block rounded-[22px] border border-forest-ink/30 bg-paper/80 px-2.5 py-1 text-[11px] font-medium uppercase tracking-[0.06em] text-forest-ink">
                  {mod.badge}
                </span>
                <h3 className="font-editorial-heading mt-4 text-[22px] text-forest-ink">
                  {mod.title}
                </h3>
                <p className="mt-2 text-[14px] leading-relaxed text-forest-ink/85">{mod.desc}</p>
              </div>
              <span className="mt-5 inline-flex items-center text-[14px] font-medium text-forest-ink underline decoration-forest-ink/40 underline-offset-4 group-hover:decoration-forest-ink">
                {mod.cta}
              </span>
            </Link>
          ))}
        </div>
      </section>

      <EditorialProcessBand uiLang={uiLang} />
    </>
  );
}
