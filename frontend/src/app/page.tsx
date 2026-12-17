"use client";

import { useEffect, useState } from "react";
import { ActionSheetModal } from "@/components/ActionSheetModal";
import { AnnouncementBar } from "@/components/AnnouncementBar";
import { BenchmarksBand } from "@/components/BenchmarksBand";
import { CrosswalkExplorer } from "@/components/CrosswalkExplorer";
import { DomainsGrid } from "@/components/DomainsGrid";
import { EditorialProcessBand } from "@/components/EditorialProcessBand";
import { Footer } from "@/components/Footer";
import { HeroSearchConsole } from "@/components/HeroSearchConsole";
import { ResultsWorkspace } from "@/components/ResultsWorkspace";
import { TopNav } from "@/components/TopNav";
import { ApiClientError, clarifyResults, fetchHealth, fetchMeta, searchLaw } from "@/lib/api";
import { pickText } from "@/lib/i18n";
import type {
  ClarifyResponse,
  DetectedLanguage,
  HealthResponse,
  MetaResponse,
  QueryLanguage,
  SearchResponse,
  UILanguage,
} from "@/lib/types";

export default function HomePage() {
  const [uiLang, setUiLang] = useState<UILanguage>("en");
  const [meta, setMeta] = useState<MetaResponse | null>(null);
  const [health, setHealth] = useState<HealthResponse | null>(null);

  // Search Console State
  const [queryText, setQueryText] = useState("");
  const [queryLang, setQueryLang] = useState<QueryLanguage>("auto");
  const [stateCode, setStateCode] = useState("IN");
  const [searchLoading, setSearchLoading] = useState(false);
  const [validationError, setValidationError] = useState<string | null>(null);

  // Search & Clarify Results
  const [searchResponse, setSearchResponse] = useState<SearchResponse | null>(null);
  const [clarifyState, setClarifyState] = useState<ClarifyResponse | null>(null);
  const [clarifyLoading, setClarifyLoading] = useState(false);

  // Action Sheet Modal State
  const [modalCardId, setModalCardId] = useState<string | null>(null);
  const [modalLang, setModalLang] = useState<DetectedLanguage>("en");
  const [modalChipId, setModalChipId] = useState<string | null>(null);

  useEffect(() => {
    fetchMeta().then(setMeta).catch(() => null);
    fetchHealth().then(setHealth).catch(() => null);

    // Support WhatsApp / shareable deep links: /?card=<card_id>&lang=<lang>&chip=<chip_id>
    const params = new URLSearchParams(window.location.search);
    const sharedCard = params.get("card");
    const sharedLang = params.get("lang");
    const sharedChip = params.get("chip");
    if (sharedLang === "hi" || sharedLang === "mr") {
      setUiLang("hi");
    }
    if (sharedCard) {
      setModalCardId(sharedCard);
      setModalLang(
        sharedLang === "hi" || sharedLang === "mr" || sharedLang === "en" ? sharedLang : "en"
      );
      setModalChipId(sharedChip);
    }
  }, []);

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
        candidate_card_ids: searchResponse.results.map((c) => c.card_id),
        selected_chip_id: chipId,
        lang: searchResponse.detected_lang,
        state: searchResponse.state_applied,
      });
      setClarifyState(res);
    } finally {
      setClarifyLoading(false);
    }
  }

  function handleOpenActionSheet(cardId: string, chipId?: string | null) {
    const langForModal: DetectedLanguage =
      searchResponse?.detected_lang ?? (uiLang === "hi" ? "hi" : "en");
    setModalCardId(cardId);
    setModalLang(langForModal);
    setModalChipId(chipId ?? null);
  }

  return (
    <div id="top" className="min-h-screen bg-bone text-ink">
      <AnnouncementBar uiLang={uiLang} />
      <TopNav uiLang={uiLang} onToggleUiLang={setUiLang} />

      <main>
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
          onOpenActionSheet={handleOpenActionSheet}
        />

        <DomainsGrid
          uiLang={uiLang}
          stateCode={stateCode}
          onOpenActionSheet={(cid) => handleOpenActionSheet(cid, null)}
        />

        <EditorialProcessBand uiLang={uiLang} />

        <CrosswalkExplorer
          uiLang={uiLang}
          onOpenActionSheet={(cid) => handleOpenActionSheet(cid, null)}
        />

        <BenchmarksBand uiLang={uiLang} />
      </main>

      <Footer uiLang={uiLang} />

      <ActionSheetModal
        cardId={modalCardId}
        lang={modalLang}
        uiLang={uiLang}
        selectedChipId={modalChipId}
        onClose={() => setModalCardId(null)}
      />
    </div>
  );
}
