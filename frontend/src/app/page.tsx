"use client";

import Link from "next/link";
import { EditorialProcessBand } from "@/components/EditorialProcessBand";
import { useSaaS } from "@/components/SaaSProvider";
import { pickText, UI_COPY } from "@/lib/i18n";

export default function LandingPage() {
  const { uiLang, setUiLang, health } = useSaaS();

  return (
    <div className="min-h-screen bg-bone text-ink">
      {/* Minimal Uncluttered Top Bar */}
      <header className="sticky top-0 z-40 border-b border-ash bg-bone/95 backdrop-blur-sm">
        <div className="mx-auto flex max-w-[1200px] items-center justify-between gap-4 px-4 py-4 sm:px-6">
          <Link href="/" className="flex items-center gap-2.5 text-ink">
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" aria-hidden="true">
              <path
                d="M4 17h16M6 17V9m12 8V9M3 9c3-3 6-4 9-4s6 1 9 4M12 5v12"
                stroke="currentColor"
                strokeWidth="1.5"
                strokeLinecap="round"
                strokeLinejoin="round"
              />
            </svg>
            <span className="font-serif text-[23px] font-light tracking-[-0.03em] text-ink">
              NyayaSetu
            </span>
          </Link>

          <nav className="hidden items-center gap-7 text-[15px] text-smoke md:flex">
            <a href="#how-it-works" className="transition hover:text-ink">
              {uiLang === "hi" ? "कैसे काम करता है" : "How it works"}
            </a>
            <Link href="/dashboard/domains" className="transition hover:text-ink">
              {uiLang === "hi" ? "9 कानूनी क्षेत्र" : "9 Legal Domains"}
            </Link>
            <Link href="/dashboard/crosswalk" className="transition hover:text-ink">
              {uiLang === "hi" ? "कानून क्रॉसवॉक" : "Law Crosswalk"}
            </Link>
            <Link href="/dashboard/benchmarks" className="transition hover:text-ink">
              {uiLang === "hi" ? "बेंचमार्क" : "Benchmarks"}
            </Link>
          </nav>

          <div className="flex items-center gap-2.5">
            <div
              className="inline-flex rounded-[8px] border border-ash bg-paper p-0.5 text-[12px]"
              role="group"
              aria-label="Interface language"
            >
              <button
                type="button"
                onClick={() => setUiLang("en")}
                className={`rounded-[6px] px-2.5 py-1 font-medium transition ${
                  uiLang === "en" ? "bg-sand text-ink" : "text-fossil hover:text-ink"
                }`}
              >
                EN
              </button>
              <button
                type="button"
                onClick={() => setUiLang("hi")}
                className={`rounded-[6px] px-2.5 py-1 font-medium transition ${
                  uiLang === "hi" ? "bg-sand text-ink" : "text-fossil hover:text-ink"
                }`}
              >
                हिं
              </button>
            </div>

            <Link
              href="/dashboard"
              className="rounded-[8px] bg-ink px-4 py-2 text-[14px] font-medium text-paper transition hover:bg-forest-ink"
            >
              {uiLang === "hi" ? "डैशबोर्ड खोलें →" : "Open Dashboard →"}
            </Link>
          </div>
        </div>
      </header>

      {/* Clean Editorial Hero */}
      <section className="mx-auto max-w-[1200px] px-4 pt-12 pb-16 sm:px-6 lg:pt-20 lg:pb-24">
        <div className="grid items-center gap-12 lg:grid-cols-[1.05fr_0.95fr]">
          <div>
            <span className="inline-flex items-center rounded-[22px] border border-forest-ink bg-meadow px-3.5 py-1.5 text-[11px] font-medium tracking-[0.08em] uppercase text-forest-ink">
              {pickText(UI_COPY.hero.pill, uiLang)}
            </span>

            <h1 className="font-editorial-hero mt-6 text-[44px] text-ink sm:text-[62px] lg:text-[76px]">
              {pickText(UI_COPY.hero.titleStart, uiLang)}{" "}
              <span className="underline decoration-olive decoration-2 underline-offset-[6px]">
                {pickText(UI_COPY.hero.titleAccent, uiLang)}
              </span>
            </h1>

            <p className="mt-6 max-w-[540px] text-[17px] leading-[1.6] text-fossil">
              {uiLang === "hi"
                ? "अंग्रेज़ी, हिंग्लिश या भारत की सभी 22 अनुसूचित भाषाओं में अपनी समस्या लिखें। सत्यापित एक्शन शीट अंग्रेज़ी व हिंदी में पाएं—बिना किसी AI भ्रम के।"
                : "Describe your problem in English, Hinglish, or any of India's 22 scheduled languages. Verified Action Sheets, deadlines, and draft notices render in English or Hindi—zero LLM hallucination."}
            </p>

            <div className="mt-8 flex flex-wrap items-center gap-3">
              <Link
                href="/dashboard"
                className="rounded-[8px] bg-ink px-6 py-3.5 text-[15px] font-medium text-paper transition hover:bg-forest-ink"
              >
                {uiLang === "hi" ? "लीगल डैशबोर्ड खोलें →" : "Open Legal Dashboard →"}
              </Link>
              <Link
                href="/dashboard?sample=wages"
                className="rounded-[8px] border border-ink px-6 py-3.5 text-[15px] text-ink transition hover:bg-sand"
              >
                {uiLang === "hi" ? "उदाहरण आज़माएं" : "Try Unseen Sample"}
              </Link>
            </div>

            <p className="mt-8 border-t border-ash pt-5 text-[13px] text-smoke">
              {health
                ? `${health.cards_loaded} Legal Cards · 23 Active Central Acts (${health.statute_sections_indexed.toLocaleString()} chunks) · All 22 Indian Languages · 90.9% Unseen Rank-1`
                : pickText(UI_COPY.hero.trustLine, uiLang)}
            </p>
          </div>

          {/* Right: Single Calm SaaS Product Preview Card */}
          <div className="rounded-[16px] border border-ash bg-paper p-1.5 shadow-[var(--shadow-frame)]">
            <div className="flex items-center justify-between rounded-t-[12px] bg-chartreuse px-5 py-3">
              <span className="text-[11px] font-medium tracking-[0.08em] uppercase text-ink">
                Action Sheet Preview · Param 2 Match
              </span>
              <span className="rounded-[4px] bg-paper/85 px-2 py-0.5 text-[11px] font-medium text-ink">
                Strong Match
              </span>
            </div>

            <div className="space-y-4 p-5 sm:p-6">
              <div className="rounded-[8px] border border-ash bg-parchment px-4 py-3">
                <p className="text-[11px] font-medium uppercase tracking-[0.06em] text-fossil">
                  Citizen Query (Hinglish · State: IN)
                </p>
                <p className="mt-1 text-[15px] text-ink">
                  &ldquo;Boss pichle do mahine se tankhwah rok kar baithe hain aur HR koi reply nahi de raha&rdquo;
                </p>
              </div>

              <div>
                <div className="flex flex-wrap items-center gap-2">
                  <span className="rounded-[4px] bg-meadow px-2.5 py-0.5 text-[11px] font-medium text-forest-ink">
                    Code on Wages, 2019 · Sec 17(1)
                  </span>
                  <span className="rounded-[4px] bg-buttercream px-2.5 py-0.5 text-[11px] font-medium text-ink">
                    Replaces 1936 Wages Act
                  </span>
                </div>
                <h2 className="font-editorial-heading mt-3 text-[22px] text-ink">
                  Monthly Salary Delayed or Unpaid While Employed
                </h2>
                <p className="mt-1.5 text-[14px] leading-relaxed text-smoke">
                  Monthly wages must be paid before the 7th day of the succeeding month. File via Samadhan portal or Labour Commissioner.
                </p>
              </div>

              <div className="grid grid-cols-3 gap-2 border-t border-ash pt-4 text-center text-[12px]">
                <div className="rounded-[8px] bg-bone p-2.5">
                  <div className="font-semibold text-ink">4 Proofs</div>
                  <div className="text-fossil">Checklist</div>
                </div>
                <div className="rounded-[8px] bg-bone p-2.5">
                  <div className="font-semibold text-ink">3 Years</div>
                  <div className="text-fossil">Time Limit</div>
                </div>
                <div className="rounded-[8px] bg-bone p-2.5">
                  <div className="font-semibold text-ink">EN / HI</div>
                  <div className="text-fossil">Draft Notice</div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* How It Works */}
      <div id="how-it-works">
        <EditorialProcessBand uiLang={uiLang} />
      </div>

      {/* Compact Landing Footer */}
      <footer className="border-t border-ash bg-bone">
        <div className="mx-auto flex max-w-[1200px] flex-col justify-between gap-4 px-4 py-8 text-[13px] text-fossil sm:flex-row sm:items-center sm:px-6">
          <div>
            <p className="font-medium text-ink">NyayaSetu · BharatGen Embeddathon 2026</p>
            <p className="mt-0.5">
              {uiLang === "hi"
                ? "सामान्य कानूनी जानकारी (कानूनी सलाह नहीं) · केवल Param 2 Embedding द्वारा संचालित।"
                : "General legal information, not legal advice · Powered solely by BharatGen Param 2 Embedding."}
            </p>
          </div>
          <div className="flex flex-wrap items-center gap-5 text-[13px] font-medium text-ink">
            <Link href="/dashboard" className="hover:underline underline-offset-4">
              Dashboard
            </Link>
            <Link href="/dashboard/helplines" className="hover:underline underline-offset-4">
              Emergency 112 / 1930
            </Link>
            <Link href="/dashboard/benchmarks" className="hover:underline underline-offset-4">
              Benchmarks
            </Link>
          </div>
        </div>
      </footer>
    </div>
  );
}
