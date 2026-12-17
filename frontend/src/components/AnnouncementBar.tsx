"use client";

import Link from "next/link";
import { useState } from "react";
import { pickText, UI_COPY } from "@/lib/i18n";
import type { UILanguage } from "@/lib/types";

interface AnnouncementBarProps {
  uiLang: UILanguage;
}

export function AnnouncementBar({ uiLang }: AnnouncementBarProps) {
  const [dismissed, setDismissed] = useState(false);

  if (dismissed) return null;

  return (
    <div className="no-print relative flex min-h-10 w-full items-center justify-center bg-charcoal px-10 py-2 text-center text-[13px] text-paper sm:text-[14px]">
      <p className="leading-snug">
        <span>{pickText(UI_COPY.announcement, uiLang)} </span>
        <Link
          href="/benchmarks"
          className="font-medium text-chartreuse underline decoration-chartreuse/70 underline-offset-4 hover:text-paper"
        >
          {pickText(UI_COPY.announcementLink, uiLang)}
        </Link>
      </p>
      <button
        type="button"
        onClick={() => setDismissed(true)}
        aria-label="Dismiss announcement"
        className="absolute right-3 top-1/2 -translate-y-1/2 rounded px-2 py-1 text-base leading-none text-paper/80 transition hover:text-paper"
      >
        ×
      </button>
    </div>
  );
}
