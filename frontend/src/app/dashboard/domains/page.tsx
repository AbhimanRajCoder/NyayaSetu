"use client";

import { DashboardShell } from "@/components/DashboardShell";
import { DomainsGrid } from "@/components/DomainsGrid";
import { useSaaS } from "@/components/SaaSProvider";

export default function DashboardDomainsPage() {
  const { uiLang, stateCode, setStateCode, meta, openActionSheet } = useSaaS();
  const states = meta?.states ?? [
    { code: "IN", name: "All India (Pan-India Central Laws)" },
    { code: "MH", name: "Maharashtra (includes Maharashtra Rent Control Act, 1999)" },
    { code: "DL", name: "Delhi" },
    { code: "KA", name: "Karnataka" },
  ];

  return (
    <DashboardShell
      title={uiLang === "hi" ? "9 कानूनी क्षेत्र (90 कार्ड)" : "9 Legal Domains & 90 Action Cards"}
      subtitle={
        uiLang === "hi"
          ? "किसी भी विषय को चुनकर सत्यापित कार्ड और एक्शन शीट खोलें"
          : "Browse verified plain-language cards by domain and jurisdiction"
      }
    >
      <div className="mb-4 flex items-center justify-end gap-2">
        <label htmlFor="dash-domains-state" className="text-[12px] font-medium text-smoke">
          {uiLang === "hi" ? "राज्य फ़िल्टर:" : "Jurisdiction:"}
        </label>
        <select
          id="dash-domains-state"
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

      <DomainsGrid
        uiLang={uiLang}
        stateCode={stateCode}
        onOpenActionSheet={(cardId) => openActionSheet(cardId, uiLang)}
      />
    </DashboardShell>
  );
}
