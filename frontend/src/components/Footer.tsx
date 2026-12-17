"use client";

import type { UILanguage } from "@/lib/types";

interface FooterProps {
  uiLang: UILanguage;
}

const HELPLINES = [
  { num: "112", label: "National Emergency" },
  { num: "181", label: "Women Helpline" },
  { num: "1098", label: "Childline" },
  { num: "1930", label: "Cyber Fraud" },
  { num: "1915", label: "Consumer (NCH)" },
  { num: "15100", label: "NALSA Legal Aid" },
  { num: "14567", label: "Senior Citizens" },
];

export function Footer({ uiLang }: FooterProps) {
  return (
    <footer className="no-print border-t border-ash bg-bone">
      <div id="helplines" className="mx-auto max-w-[1200px] px-4 py-12 sm:px-6">
        <div className="rounded-[12px] border border-ash bg-paper p-5 sm:p-6">
          <p className="text-[11px] font-medium tracking-[0.08em] uppercase text-fossil">
            {uiLang === "hi"
              ? "राष्ट्रीय आपातकालीन व कानूनी सहायता हेल्पलाइन (टोल-फ्री)"
              : "National Emergency & Free Legal Aid Helplines (India)"}
          </p>
          <div className="mt-3 grid gap-2.5 sm:grid-cols-2 md:grid-cols-4 lg:grid-cols-7">
            {HELPLINES.map((item) => (
              <a
                key={item.num}
                href={`tel:${item.num}`}
                className="rounded-[8px] border border-ash bg-bone px-3 py-2.5 transition hover:border-ink hover:bg-sand"
              >
                <div className="font-serif text-[22px] font-normal text-ink">{item.num}</div>
                <div className="text-[12px] text-smoke">{item.label}</div>
              </a>
            ))}
          </div>
        </div>

        <div className="mt-8 flex flex-col justify-between gap-4 border-t border-ash pt-6 text-[13px] text-fossil md:flex-row md:items-center">
          <div>
            <p className="font-medium text-ink">
              NyayaSetu · BharatGen Embeddathon 2026
            </p>
            <p className="mt-1">
              {uiLang === "hi"
                ? "यह केवल सामान्य कानूनी जानकारी प्रदान करता है, व्यक्तिगत कानूनी सलाह नहीं।"
                : "Provides verified legal information, not legal advice. Does not predict case outcomes."}
            </p>
          </div>
          <div className="flex flex-wrap items-center gap-4 text-[12px]">
            <span>Sources: India Code · kanoonhq/open-laws (CC0-1.0) · GSMS-B (Apache-2.0)</span>
            <a
              href="/api/v1/meta"
              target="_blank"
              rel="noopener noreferrer"
              className="font-medium text-ink underline underline-offset-4"
            >
              API Meta JSON ↗
            </a>
          </div>
        </div>
      </div>
    </footer>
  );
}
