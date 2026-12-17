"use client";

import { createContext, useCallback, useContext, useEffect, useState } from "react";
import { ActionSheetModal } from "@/components/ActionSheetModal";
import { AnnouncementBar } from "@/components/AnnouncementBar";
import { Footer } from "@/components/Footer";
import { TopNav } from "@/components/TopNav";
import { fetchHealth, fetchMeta } from "@/lib/api";
import type { DetectedLanguage, HealthResponse, MetaResponse, UILanguage } from "@/lib/types";

interface SaaSContextValue {
  uiLang: UILanguage;
  setUiLang: (lang: UILanguage) => void;
  stateCode: string;
  setStateCode: (state: string) => void;
  meta: MetaResponse | null;
  health: HealthResponse | null;
  openActionSheet: (cardId: string, lang?: DetectedLanguage, chipId?: string | null) => void;
}

const SaaSContext = createContext<SaaSContextValue | null>(null);

export function useSaaS(): SaaSContextValue {
  const ctx = useContext(SaaSContext);
  if (!ctx) {
    throw new Error("useSaaS must be used within SaaSProvider");
  }
  return ctx;
}

export function SaaSProvider({ children }: { children: React.ReactNode }) {
  const [uiLang, setUiLangState] = useState<UILanguage>("en");
  const [stateCode, setStateCodeState] = useState("IN");
  const [meta, setMeta] = useState<MetaResponse | null>(null);
  const [health, setHealth] = useState<HealthResponse | null>(null);

  const [modalCardId, setModalCardId] = useState<string | null>(null);
  const [modalLang, setModalLang] = useState<DetectedLanguage>("en");
  const [modalChipId, setModalChipId] = useState<string | null>(null);

  useEffect(() => {
    fetchMeta().then(setMeta).catch(() => null);
    fetchHealth().then(setHealth).catch(() => null);

    const savedLang = window.localStorage.getItem("nyayasetu_ui_lang");
    if (savedLang === "en" || savedLang === "hi") {
      setUiLangState(savedLang);
    }
    const savedState = window.localStorage.getItem("nyayasetu_state");
    if (savedState) {
      setStateCodeState(savedState);
    }

    const params = new URLSearchParams(window.location.search);
    const sharedCard = params.get("card");
    const sharedLang = params.get("lang");
    const sharedChip = params.get("chip");
    if (sharedLang === "hi" || sharedLang === "mr") {
      setUiLangState("hi");
    }
    if (sharedCard) {
      setModalCardId(sharedCard);
      setModalLang(
        sharedLang === "hi" || sharedLang === "mr" || sharedLang === "en" ? sharedLang : "en"
      );
      setModalChipId(sharedChip);
    }
  }, []);

  const setUiLang = useCallback((lang: UILanguage) => {
    setUiLangState(lang);
    window.localStorage.setItem("nyayasetu_ui_lang", lang);
  }, []);

  const setStateCode = useCallback((code: string) => {
    setStateCodeState(code);
    window.localStorage.setItem("nyayasetu_state", code);
  }, []);

  const openActionSheet = useCallback(
    (cardId: string, lang?: DetectedLanguage, chipId?: string | null) => {
      setModalCardId(cardId);
      setModalLang(lang ?? uiLang);
      setModalChipId(chipId ?? null);
    },
    [uiLang]
  );

  return (
    <SaaSContext.Provider
      value={{ uiLang, setUiLang, stateCode, setStateCode, meta, health, openActionSheet }}
    >
      <div id="top" className="flex min-h-screen flex-col bg-bone text-ink">
        <AnnouncementBar uiLang={uiLang} />
        <TopNav uiLang={uiLang} onToggleUiLang={setUiLang} />
        <main className="flex-1">{children}</main>
        <Footer uiLang={uiLang} />
        <ActionSheetModal
          cardId={modalCardId}
          uiLang={uiLang}
          lang={modalLang}
          selectedChipId={modalChipId}
          onClose={() => setModalCardId(null)}
        />
      </div>
    </SaaSContext.Provider>
  );
}
