"use client";

import { useState } from "react";
import { pickText, UI_COPY } from "@/lib/i18n";
import type { UILanguage } from "@/lib/types";

interface TopNavProps {
  uiLang: UILanguage;
  onToggleUiLang: (lang: UILanguage) => void;
}

export function TopNav({ uiLang, onToggleUiLang }: TopNavProps) {
  const [menuOpen, setMenuOpen] = useState(false);

  const navItems = [
    { href: "#workspace", label: pickText(UI_COPY.nav.search, uiLang) },
    { href: "#domains", label: pickText(UI_COPY.nav.domains, uiLang) },
    { href: "#crosswalk", label: pickText(UI_COPY.nav.crosswalk, uiLang) },
    { href: "#benchmarks", label: pickText(UI_COPY.nav.benchmarks, uiLang) },
  ];

  return (
    <header className="no-print sticky top-0 z-40 border-b border-ash bg-bone/95 backdrop-blur-sm">
      <div className="mx-auto flex max-w-[1200px] items-center justify-between gap-3 px-4 py-3.5 sm:px-6">
        <a href="#top" className="flex items-center gap-2.5 text-ink">
          <svg
            width="24"
            height="24"
            viewBox="0 0 24 24"
            fill="none"
            aria-hidden="true"
            className="shrink-0 text-ink"
          >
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
        </a>

        <nav className="hidden items-center gap-7 md:flex" aria-label="Primary">
          {navItems.map((item) => (
            <a
              key={item.href}
              href={item.href}
              className="nav-link-underline text-[15px] text-ink transition hover:text-forest-ink"
            >
              {item.label}
            </a>
          ))}
        </nav>

        <div className="flex items-center gap-2">
          <div
            className="inline-flex rounded-[8px] border border-ash bg-paper p-0.5 text-[12px]"
            role="group"
            aria-label="Interface language"
          >
            <button
              type="button"
              onClick={() => onToggleUiLang("en")}
              className={`rounded-[6px] px-2.5 py-1 font-medium transition ${
                uiLang === "en" ? "bg-sand text-ink" : "text-fossil hover:text-ink"
              }`}
            >
              EN
            </button>
            <button
              type="button"
              onClick={() => onToggleUiLang("hi")}
              className={`rounded-[6px] px-2.5 py-1 font-medium transition ${
                uiLang === "hi" ? "bg-sand text-ink" : "text-fossil hover:text-ink"
              }`}
            >
              हिं
            </button>
          </div>

          <a
            href="#helplines"
            className="hidden rounded-[8px] border border-ink px-3.5 py-2 text-[14px] text-ink transition hover:bg-sand sm:inline-flex"
          >
            {pickText(UI_COPY.nav.emergency, uiLang)}
          </a>

          <a
            href="#workspace"
            className="hidden rounded-[8px] bg-ink px-4 py-2 text-[14px] text-paper transition hover:bg-forest-ink sm:inline-flex"
          >
            {pickText(UI_COPY.nav.cta, uiLang)}
          </a>

          <button
            type="button"
            onClick={() => setMenuOpen((prev) => !prev)}
            aria-label="Toggle navigation menu"
            aria-expanded={menuOpen}
            className="inline-flex items-center justify-center rounded-[8px] border border-ash bg-paper p-2 text-ink md:hidden"
          >
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" aria-hidden="true">
              <path
                d={menuOpen ? "M6 6l12 12M6 18L18 6" : "M4 7h16M4 12h16M4 17h16"}
                stroke="currentColor"
                strokeWidth="1.6"
                strokeLinecap="round"
              />
            </svg>
          </button>
        </div>
      </div>

      {menuOpen && (
        <div className="border-t border-ash bg-bone px-4 py-3 md:hidden">
          <div className="flex flex-col gap-2">
            {navItems.map((item) => (
              <a
                key={item.href}
                href={item.href}
                onClick={() => setMenuOpen(false)}
                className="rounded-[8px] px-3 py-2 text-[15px] text-ink hover:bg-sand"
              >
                {item.label}
              </a>
            ))}
            <div className="mt-1 flex gap-2">
              <a
                href="#helplines"
                onClick={() => setMenuOpen(false)}
                className="flex-1 rounded-[8px] border border-ink px-3 py-2 text-center text-[14px] text-ink"
              >
                {pickText(UI_COPY.nav.emergency, uiLang)}
              </a>
              <a
                href="#workspace"
                onClick={() => setMenuOpen(false)}
                className="flex-1 rounded-[8px] bg-ink px-3 py-2 text-center text-[14px] text-paper"
              >
                {pickText(UI_COPY.nav.cta, uiLang)}
              </a>
            </div>
          </div>
        </div>
      )}
    </header>
  );
}
