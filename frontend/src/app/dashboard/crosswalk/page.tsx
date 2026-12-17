"use client";

import { CrosswalkExplorer } from "@/components/CrosswalkExplorer";
import { DashboardShell } from "@/components/DashboardShell";
import { useSaaS } from "@/components/SaaSProvider";

export default function DashboardCrosswalkPage() {
  const { uiLang, openActionSheet } = useSaaS();

  return (
    <DashboardShell
      title={uiLang === "hi" ? "पुराना-नया कानून क्रॉसवॉक" : "2024–2025 Indian Law Crosswalk"}
      subtitle={
        uiLang === "hi"
          ? "IPC, CrPC, IEA व पुराने श्रम कानूनों की जगह लागू नई धाराएं"
          : "Map repealed IPC, CrPC, IEA & pre-2025 Labour Acts to BNS, BNSS, BSA & 2020 Codes"
      }
    >
      <CrosswalkExplorer
        uiLang={uiLang}
        onOpenActionSheet={(cardId) => openActionSheet(cardId, uiLang)}
      />
    </DashboardShell>
  );
}
