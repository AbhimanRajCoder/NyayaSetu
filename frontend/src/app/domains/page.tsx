"use client";

import Link from "next/link";
import { DomainsGrid } from "@/components/DomainsGrid";
import { useSaaS } from "@/components/SaaSProvider";

export default function DomainsPage() {
  const { uiLang, stateCode, setStateCode, meta, openActionSheet } = useSaaS();
  const states = meta?.states ?? [
    { code: "IN", name: "All India (Pan-India Central Laws)" },
    { code: "MH", name: "Maharashtra (includes Maharashtra Rent Control Act, 1999)" },
    { code: "DL", name: "Delhi" },
    { code: "KA", name: "Karnataka" },
  ];

  return (
    <div className="bg-bone">
      <div className="mx-auto flex max-w-[1200px] flex-wrap items-center justify-between gap-4 border-b border-ash px-4 py-5 sm:px-6">
        <div className="flex items-center gap-3 text-[13px] text-fossil">
          <Link href="/" className="font-medium text-ink underline-offset-4 hover:underline">
            {uiLang === "hi" ? "← मुख्य खोज पर लौटें" : "← Back to Legal Router"}
          </Link>
          <span>/</span>
          <span>{uiLang === "hi" ? "9 कानूनी क्षेत्र" : "9 Legal Domains"}</span>
        </div>

        <div className="flex items-center gap-2">
          <label htmlFor="domains-state-select" className="text-[12px] font-medium text-smoke">
            {uiLang === "hi" ? "राज्य फ़िल्टर:" : "Jurisdiction:"}
          </label>
          <select
            id="domains-state-select"
            value={stateCode}
            onChange={(e) => setStateCode(e.target.value)}
            className="rounded-[8px] border border-pebble bg-paper px-3 py-1.5 text-[13px] text-ink focus:border-ink focus:outline-none"
          >
            {states.map((st) => (
              <option key={st.code} value={st.code}>
                {st.code} — {st.name}
              </option>
            ))}
          </select>
        </div>
      </div>

      <DomainsGrid
        uiLang={uiLang}
        stateCode={stateCode}
        onOpenActionSheet={(cardId) => openActionSheet(cardId, uiLang)}
      />
    </div>
  );
}
