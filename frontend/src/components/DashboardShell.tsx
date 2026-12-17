"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { useState } from "react";
import { useSaaS } from "@/components/SaaSProvider";

interface DashboardShellProps {
  title: string;
  subtitle: string;
  children: React.ReactNode;
}

export function DashboardShell({ title, subtitle, children }: DashboardShellProps) {
  const pathname = usePathname();
  const { uiLang, setUiLang, stateCode, health } = useSaaS();
  const [drawerOpen, setDrawerOpen] = useState(false);

  const navLinks = [
    {
      href: "/dashboard",
      label: uiLang === "hi" ? "समस्या खोजें (Router)" : "Solve a Problem",
      icon: "M21 21l-4.35-4.35M10.5 18a7.5 7.5 0 1 1 0-15 7.5 7.5 0 0 1 0 15Z",
    },
    {
      href: "/dashboard/domains",
      label: uiLang === "hi" ? "9 कानूनी क्षेत्र (90)" : "9 Legal Domains",
      icon: "M4 5h6v6H4V5Zm10 0h6v6h-6V5ZM4 15h6v6H4v-6Zm10 0h6v6h-6v-6Z",
    },
    {
      href: "/dashboard/crosswalk",
      label: uiLang === "hi" ? "कानून क्रॉसवॉक" : "Law Crosswalk",
      icon: "M7 7h10l-3-3m3 3-3 3M17 17H7l3-3m-3 3 3 3",
    },
    {
      href: "/dashboard/helplines",
      label: uiLang === "hi" ? "हेल्पलाइन व पोर्टल" : "Helplines & Portals",
      icon: "M22 16.92v3a2 2 0 0 1-2.18 2 19.8 19.8 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.12 4.18 2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.12.96.36 1.9.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.91.34 1.85.58 2.81.7A2 2 0 0 1 22 16.92Z",
    },
    {
      href: "/dashboard/benchmarks",
      label: uiLang === "hi" ? "बेंचमार्क व AI पारदर्शिता" : "Benchmarks & AI",
      icon: "M4 19V9m6 10V5m6 14v-7m6 7v-4",
    },
  ];

  const sidebarContent = (
    <div className="flex h-full flex-col justify-between p-4">
      <div>
        <Link href="/" className="flex items-center gap-2.5 px-2 py-1.5 text-ink">
          <svg width="22" height="22" viewBox="0 0 24 24" fill="none" aria-hidden="true">
            <path
              d="M4 17h16M6 17V9m12 8V9M3 9c3-3 6-4 9-4s6 1 9 4M12 5v12"
              stroke="currentColor"
              strokeWidth="1.5"
              strokeLinecap="round"
              strokeLinejoin="round"
            />
          </svg>
          <span className="font-serif text-[21px] font-light tracking-[-0.03em] text-ink">
            NyayaSetu
          </span>
        </Link>

        <div className="mt-6">
          <p className="px-2.5 text-[11px] font-medium tracking-[0.08em] uppercase text-fossil">
            {uiLang === "hi" ? "वर्कस्पेस" : "Workspace"}
          </p>
          <nav className="mt-2 space-y-1" aria-label="Dashboard navigation">
            {navLinks.map((item) => {
              const active = pathname === item.href;
              return (
                <Link
                  key={item.href}
                  href={item.href}
                  onClick={() => setDrawerOpen(false)}
                  className={`flex items-center gap-2.5 rounded-[8px] px-3 py-2.5 text-[14px] transition ${
                    active
                      ? "border border-ink/15 bg-sand font-medium text-ink"
                      : "text-smoke hover:bg-sand/60 hover:text-ink"
                  }`}
                >
                  <svg
                    width="16"
                    height="16"
                    viewBox="0 0 24 24"
                    fill="none"
                    aria-hidden="true"
                    className="shrink-0"
                  >
                    <path
                      d={item.icon}
                      stroke="currentColor"
                      strokeWidth="1.6"
                      strokeLinecap="round"
                      strokeLinejoin="round"
                    />
                  </svg>
                  <span>{item.label}</span>
                </Link>
              );
            })}
          </nav>
        </div>
      </div>

      <div className="space-y-3 border-t border-ash pt-4">
        <div className="rounded-[10px] border border-alert-ink/25 bg-alert-bg p-3 text-[12px] text-alert-ink">
          <p className="font-semibold">
            {uiLang === "hi" ? "तत्काल सहायता" : "Urgent Helplines"}
          </p>
          <p className="mt-1">
            Emergency <strong>112</strong> · Cyber <strong>1930</strong> · Aid{" "}
            <strong>15100</strong>
          </p>
        </div>
        <Link
          href="/"
          className="flex items-center justify-between rounded-[8px] border border-ash bg-paper px-3 py-2 text-[13px] text-smoke transition hover:border-ink hover:text-ink"
        >
          <span>{uiLang === "hi" ? "← मुख्य पृष्ठ (Landing)" : "← Back to Landing"}</span>
        </Link>
      </div>
    </div>
  );

  return (
    <div className="flex min-h-screen bg-bone text-ink">
      {/* Desktop Sidebar */}
      <aside className="no-print hidden w-[250px] shrink-0 border-r border-ash bg-parchment lg:block">
        <div className="sticky top-0 h-screen overflow-y-auto">{sidebarContent}</div>
      </aside>

      {/* Mobile Drawer */}
      {drawerOpen && (
        <div className="no-print fixed inset-0 z-50 flex lg:hidden">
          <div
            className="fixed inset-0 bg-ink/40"
            onClick={() => setDrawerOpen(false)}
            aria-hidden="true"
          />
          <aside className="relative z-10 h-full w-[260px] border-r border-ash bg-parchment">
            {sidebarContent}
          </aside>
        </div>
      )}

      {/* Main Content Area */}
      <div className="flex min-w-0 flex-1 flex-col">
        {/* Compact SaaS Top Utility Bar */}
        <header className="no-print sticky top-0 z-30 border-b border-ash bg-bone/95 backdrop-blur-sm">
          <div className="mx-auto flex max-w-[1120px] items-center justify-between gap-3 px-4 py-3 sm:px-8">
            <div className="flex items-center gap-3">
              <button
                type="button"
                onClick={() => setDrawerOpen(true)}
                aria-label="Open workspace menu"
                className="inline-flex rounded-[8px] border border-ash bg-paper p-2 text-ink lg:hidden"
              >
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" aria-hidden="true">
                  <path
                    d="M4 7h16M4 12h16M4 17h16"
                    stroke="currentColor"
                    strokeWidth="1.6"
                    strokeLinecap="round"
                  />
                </svg>
              </button>
              <div>
                <h1 className="font-serif text-[22px] font-normal leading-tight tracking-[-0.02em] text-ink">
                  {title}
                </h1>
                <p className="hidden text-[12px] text-fossil sm:block">{subtitle}</p>
              </div>
            </div>

            <div className="flex items-center gap-2">
              <span className="hidden rounded-[4px] border border-ash bg-paper px-2.5 py-1 text-[11px] font-medium text-smoke sm:inline-flex">
                State: {stateCode}
              </span>
              <span className="hidden items-center gap-1.5 rounded-[4px] border border-forest-ink/25 bg-meadow px-2.5 py-1 text-[11px] font-medium text-forest-ink md:inline-flex">
                <span className="h-1.5 w-1.5 rounded-full bg-forest-ink" />
                {health?.api_key_configured ? "Param 2 Ready" : "Fallback Ready"}
              </span>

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
            </div>
          </div>
        </header>

        <main className="mx-auto w-full max-w-[1120px] flex-1 px-4 py-6 sm:px-8 sm:py-8">
          {children}
        </main>
      </div>
    </div>
  );
}
