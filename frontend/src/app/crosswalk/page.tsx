"use client";

import Link from "next/link";
import { CrosswalkExplorer } from "@/components/CrosswalkExplorer";
import { useSaaS } from "@/components/SaaSProvider";

export default function CrosswalkPage() {
  const { uiLang, openActionSheet } = useSaaS();

  return (
    <div className="bg-bone">
      <div className="mx-auto flex max-w-[1200px] items-center justify-between gap-4 border-b border-ash px-4 py-5 sm:px-6">
        <div className="flex items-center gap-3 text-[13px] text-fossil">
          <Link href="/" className="font-medium text-ink underline-offset-4 hover:underline">
            {uiLang === "hi" ? "← मुख्य खोज पर लौटें" : "← Back to Legal Router"}
          </Link>
          <span>/</span>
          <span>{uiLang === "hi" ? "पुराना-नया कानून क्रॉसवॉक" : "Law Crosswalk (2024–2025)"}</span>
        </div>
        <Link
          href="/domains"
          className="rounded-[8px] border border-ink px-3 py-1.5 text-[13px] text-ink transition hover:bg-sand"
        >
          {uiLang === "hi" ? "90 कार्ड देखें →" : "Browse 90 Cards →"}
        </Link>
      </div>

      <CrosswalkExplorer
        uiLang={uiLang}
        onOpenActionSheet={(cardId) => openActionSheet(cardId, uiLang)}
      />
    </div>
  );
}
