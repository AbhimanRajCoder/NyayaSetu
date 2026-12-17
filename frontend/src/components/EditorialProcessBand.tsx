"use client";

import { useState } from "react";
import type { UILanguage } from "@/lib/types";

interface EditorialProcessBandProps {
  uiLang: UILanguage;
}

const STEP_TABS = [
  {
    id: "match",
    label: { en: "1. Match Meaning", hi: "1. अर्थ पहचान" },
    badge: { en: "Param 2 Embedding · 2048-dim", hi: "Param 2 Embedding · 2048-dim" },
    heading: {
      en: "Cross-lingual semantic vectors—never keyword guesswork",
      hi: "भाषा से परे सटीक मिलान—केवल शब्दों का अंदाज़ा नहीं",
    },
    body: {
      en: "A citizen writes in Hinglish ('Mere employer ne 3 mahine se salary nahi di') or Devanagari Hindi. One Param 2 query call scores 864 everyday situations + 54 passages + 3,853 official Indian Central Act sections in under 2 milliseconds in memory.",
      hi: "नागरिक हिंग्लिश या हिंदी में अपनी समस्या लिखता है। एक Param 2 कॉल 864 रोज़मर्रा की स्थितियों, 54 कानूनी अंशों और 3,853 केंद्रीय धाराओं से 2 मिलीसेकंड से भी कम में मिलान करता है।",
    },
  },
  {
    id: "verify",
    label: { en: "2. Verify & Guard", hi: "2. सत्यापन व सुरक्षा" },
    badge: { en: "100% Deterministic Rules", hi: "100% नियम-आधारित जांच" },
    heading: {
      en: "Safety 112/1930, State isolation & Old-Law Guard before every answer",
      hi: "हर उत्तर से पहले 112/1930 सुरक्षा, राज्य नियम व पुराने कानून की चेतावनी",
    },
    body: {
      en: "No LLM runs inside NyayaSetu. Deterministic rules intercept physical emergencies (112/181/1098), cyber golden-hour fraud (1930), Maharashtra-only Rent laws, legacy IPC/CrPC/1936 Wages citations, and abstain honestly via NALSA 15100 when scores fall below threshold.",
      hi: "न्यायसेतु में कोई LLM नहीं है। नियम तत्काल खतरे (112/181), साइबर ठगी (1930), राज्य-विशेष कानून (MH), और पुराने IPC/CrPC के बदले नए कानूनों की पहचान कर कम स्कोर पर ईमानदारी से 15100 की सलाह देते हैं।",
    },
  },
  {
    id: "act",
    label: { en: "3. Act & Print", hi: "3. कार्रवाई व प्रिंट" },
    badge: { en: "Zero-AI Citizen Tools", hi: "नागरिक एक्शन टूल्स" },
    heading: {
      en: "From statutory text to printable evidence checklist, deadline & notice",
      hi: "कानूनी धारा से लेकर प्रिंटेबल चेकलिस्ट, समयसीमा व नोटिस ड्राफ्ट तक",
    },
    body: {
      en: "Every matched card opens a printable 1–2 page Action Sheet with an evidence checklist, government portal links (Samadhan, e-Jagriti, cybercrime.gov.in), statutory deadline calculator, and fill-in-the-blank notice generator—plus WhatsApp share containing only the card ID.",
      hi: "हर कार्ड पर प्रिंटेबल एक्शन शीट, सबूत सूची, सरकारी पोर्टल लिंक, समयसीमा कैलकुलेटर और नोटिस ड्राफ्ट मिलता है—जिसे बिना प्रश्न साझा किए व्हाट्सएप पर भेजा जा सकता है।",
    },
  },
] as const;

export function EditorialProcessBand({ uiLang }: EditorialProcessBandProps) {
  const [activeTab, setActiveTab] = useState<(typeof STEP_TABS)[number]["id"]>("match");
  const current = STEP_TABS.find((t) => t.id === activeTab) ?? STEP_TABS[0];

  // Generate a crisp deterministic dot-matrix globe pattern for the Maze motif
  const dots: Array<{ cx: number; cy: number }> = [];
  const R = 180;
  for (let y = -R; y <= R; y += 16) {
    for (let x = -R; x <= R; x += 16) {
      if (x * x + y * y <= R * R) {
        dots.push({ cx: 200 + x, cy: 200 + y });
      }
    }
  }

  return (
    <section id="how-it-works" className="no-print border-y border-ash bg-parchment py-16 lg:py-20">
      <div className="mx-auto max-w-[1200px] px-4 sm:px-6">
        {/* Maze Chartreuse Pixel-Globe Section Overlay */}
        <div className="relative overflow-hidden rounded-[16px] border border-ink/20 bg-chartreuse px-6 py-14 text-center sm:px-12 sm:py-20">
          <svg
            viewBox="0 0 400 400"
            aria-hidden="true"
            className="pointer-events-none absolute left-1/2 top-1/2 h-[420px] w-[420px] -translate-x-1/2 -translate-y-1/2 opacity-20 sm:h-[540px] sm:w-[540px]"
          >
            {dots.map((d, idx) => (
              <circle key={idx} cx={d.cx} cy={d.cy} r="3.4" fill="#1c1c1c" />
            ))}
          </svg>

          <div className="relative z-10 mx-auto max-w-3xl">
            <span className="inline-block rounded-[4px] border border-ink/30 bg-paper/85 px-3 py-1 text-[11px] font-medium tracking-[0.08em] uppercase text-ink">
              Architecture · Zero Hallucination
            </span>
            <h2 className="font-editorial-display mt-4 text-[36px] text-ink sm:text-[54px]">
              {uiLang === "hi"
                ? "एक एम्बेडिंग मॉडल। शून्य काल्पनिक कानून।"
                : "One embedding model. Zero hallucinated law."}
            </h2>
            <p className="mx-auto mt-4 max-w-xl text-[17px] leading-relaxed text-smoke">
              {uiLang === "hi"
                ? "यह सामान्य चैटबॉट नहीं है—यह सत्यापित भारतीय कानून और नागरिक कार्रवाई का भरोसेमंद मार्गदर्शक है।"
                : "Not a generic legal chatbot—a verified bilingual routing and action-sheet system built strictly around Param 2 Embedding."}
            </p>
          </div>
        </div>

        {/* Maze Segment Tab Control (Sand #eae6e1 active pill) */}
        <div className="mt-10 flex flex-wrap justify-center gap-3 sm:gap-5">
          {STEP_TABS.map((tab) => {
            const isActive = tab.id === activeTab;
            return (
              <button
                key={tab.id}
                type="button"
                onClick={() => setActiveTab(tab.id)}
                className={`font-editorial-display rounded-[8px] px-5 py-3 text-[24px] transition sm:text-[34px] ${
                  isActive ? "bg-sand text-ink" : "bg-transparent text-fossil hover:text-ink"
                }`}
              >
                {uiLang === "hi" ? tab.label.hi : tab.label.en}
              </button>
            );
          })}
        </div>

        <div className="mx-auto mt-6 max-w-3xl rounded-[12px] border border-ash bg-paper p-6 sm:p-8">
          <span className="rounded-[4px] bg-chartreuse px-2.5 py-1 text-[11px] font-medium tracking-[0.06em] uppercase text-ink">
            {uiLang === "hi" ? current.badge.hi : current.badge.en}
          </span>
          <h3 className="font-editorial-heading mt-3 text-[24px] text-ink sm:text-[28px]">
            {uiLang === "hi" ? current.heading.hi : current.heading.en}
          </h3>
          <p className="mt-2.5 text-[16px] leading-relaxed text-smoke">
            {uiLang === "hi" ? current.body.hi : current.body.en}
          </p>
        </div>
      </div>
    </section>
  );
}
