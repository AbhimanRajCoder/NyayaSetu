"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { useState } from "react";
import { pickText, UI_COPY } from "@/lib/i18n";
import type { UILanguage } from "@/lib/types";

interface TopNavProps {
  uiLang: UILanguage;
  onToggleUiLang: (lang: UILanguage) => void;
}

export function TopNav({ uiLang, onToggleUiLang }: TopNavProps) {
  const [menuOpen, setMenuOpen] = useState(false);
  const pathname = usePathname();

  const navItems = [
    { href: "/", label: pickText(UI_COPY.nav.search, uiLang) },
    { href: "/domains", label: pickText(UI_COPY.nav.domains, uiLang) },
    { href: "/crosswalk", label: pickText(UI_COPY.nav.crosswalk, uiLang) },
    { href: "/benchmarks", label: pickText(UI_COPY.nav.benchmarks, uiLang) },
  ];

  return (
    <header className="no-print sticky top-0 z-40 border-b border-ash bg-bone/95 backdrop-blur-sm">
      <div className="mx-auto flex max-w-[1200px] items-center justify-between gap-3 px-4 py-3.5 sm:px-6">
        <Link href="/" className="flex items-center gap-2.5 text-ink">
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
        </Link>

        <nav className="hidden items-center gap-2 md:flex" aria-label="Primary">
          {navItems.map((item) => {
            const active = pathname === item.href;
            return (
              <Link
                key={item.href}
                href={item.href}
                className={`rounded-[8px] px-3 py-1.5 text-[14px] transition ${
                  active
                    ? "bg-sand font-medium text-ink"
                    : "text-smoke hover:bg-sand/60 hover:text-ink"
                }`}
              >
                {item.label}
              </Link>
            );
          })}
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

          <Link
            href="/"
            className="hidden rounded-[8px] bg-ink px-4 py-2 text-[14px] text-paper transition hover:bg-forest-ink sm:inline-flex"
          >
            {pickText(UI_COPY.nav.cta, uiLang)}
          </Link>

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
            {navItems.map((item) => {
              const active = pathname === item.href;
              return (
                <Link
                  key={item.href}
                  href={item.href}
                  onClick={() => setMenuOpen(false)}
                  className={`rounded-[8px] px-3 py-2 text-[15px] ${
                    active ? "bg-sand font-medium text-ink" : "text-ink hover:bg-sand"
                  }`}
                >
                  {item.label}
                </Link>
              );
            })}
            <div className="mt-1 flex gap-2">
              <a
                href="#helplines"
                onClick={() => setMenuOpen(false)}
                className="flex-1 rounded-[8px] border border-ink px-3 py-2 text-center text-[14px] text-ink"
              >
                {pickText(UI_COPY.nav.emergency, uiLang)}
              </a>
              <Link
                href="/"
                onClick={() => setMenuOpen(false)}
                className="flex-1 rounded-[8px] bg-ink px-3 py-2 text-center text-[14px] text-paper"
              >
                {pickText(UI_COPY.nav.cta, uiLang)}
              </Link>
            </div>
          </div>
        </div>
      )}
    </header>
  );
}
