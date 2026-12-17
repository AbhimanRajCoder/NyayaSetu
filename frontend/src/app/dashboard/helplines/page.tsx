"use client";

import { DashboardShell } from "@/components/DashboardShell";
import { useSaaS } from "@/components/SaaSProvider";

const HELPLINES = [
  { num: "112", title: "National Emergency", desc: "Police, medical, fire & immediate physical danger" },
  { num: "181", title: "Women Helpline", desc: "Domestic violence, harassment & night-arrest help" },
  { num: "1098", title: "Childline India", desc: "Child abuse, child labour & missing/unsafe children" },
  { num: "1930", title: "Cyber Crime Golden Hour", desc: "Immediate freeze for UPI, bank & digital arrest fraud" },
  { num: "1915", title: "Consumer Helpline (NCH)", desc: "E-commerce, airlines, defects, refunds & coaching" },
  { num: "15100", title: "NALSA Free Legal Aid", desc: "Free advocates & District Legal Services Authority" },
  { num: "14567", title: "Elderline (Senior Citizens)", desc: "Maintenance, neglect & gift-deed support" },
  { num: "14448", title: "RBI Contact Centre", desc: "Banking Ombudsman, CIBIL errors & recovery agents" },
];

const PORTALS = [
  { name: "Samadhan (Labour Ministry)", url: "https://samadhan.labour.gov.in/", domain: "Wages & Labour" },
  { name: "e-Jagriti Consumer Commission", url: "https://e-jagriti.gov.in/", domain: "Consumer Courts" },
  { name: "National Cyber Crime Portal", url: "https://cybercrime.gov.in/", domain: "Cyber & Digital Arrest" },
  { name: "RTI Online", url: "https://rtionline.gov.in/", domain: "RTI Applications & Appeals" },
  { name: "RBI CMS (Ombudsman)", url: "https://cms.rbi.org.in/", domain: "Banks, Cards & CIBIL" },
  { name: "Sanchar Saathi (DoT)", url: "https://sancharsaathi.gov.in/", domain: "SIM Swap & Lost Phone" },
  { name: "EPFiGMS Grievance Portal", url: "https://epfigms.gov.in/", domain: "EPF / UAN Issues" },
  { name: "India Code (Official Bare Acts)", url: "https://www.indiacode.nic.in/", domain: "Central & State Acts" },
];

export default function DashboardHelplinesPage() {
  const { uiLang } = useSaaS();

  return (
    <DashboardShell
      title={uiLang === "hi" ? "आपातकालीन हेल्पलाइन व आधिकारिक पोर्टल" : "Helplines & Official Portals"}
      subtitle={
        uiLang === "hi"
          ? "टोल-फ्री राष्ट्रीय सहायता नंबर और सत्यापित सरकारी पोर्टल"
          : "Toll-free national helplines and official .gov.in / .nic.in filing portals"
      }
    >
      <div className="space-y-8">
        <section>
          <h2 className="font-editorial-heading text-[22px] text-ink">
            {uiLang === "hi" ? "राष्ट्रीय हेल्पलाइन नंबर" : "Toll-Free Helplines"}
          </h2>
          <div className="mt-4 grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
            {HELPLINES.map((h) => (
              <a
                key={h.num}
                href={`tel:${h.num}`}
                className="rounded-[12px] border border-ash bg-paper p-5 transition hover:border-ink"
              >
                <div className="font-serif text-[32px] font-normal text-ink">{h.num}</div>
                <div className="mt-1 text-[15px] font-semibold text-ink">{h.title}</div>
                <p className="mt-1 text-[13px] leading-relaxed text-fossil">{h.desc}</p>
              </a>
            ))}
          </div>
        </section>

        <section>
          <h2 className="font-editorial-heading text-[22px] text-ink">
            {uiLang === "hi" ? "आधिकारिक सरकारी पोर्टल" : "Verified Filing Portals"}
          </h2>
          <div className="mt-4 grid gap-3 sm:grid-cols-2">
            {PORTALS.map((p) => (
              <a
                key={p.url}
                href={p.url}
                target="_blank"
                rel="noopener noreferrer"
                className="flex items-center justify-between rounded-[12px] border border-ash bg-paper px-5 py-4 transition hover:border-ink"
              >
                <div>
                  <div className="text-[15px] font-medium text-ink">{p.name}</div>
                  <div className="text-[12px] text-fossil">{p.domain}</div>
                </div>
                <span className="text-[14px] font-medium text-ink">↗</span>
              </a>
            ))}
          </div>
        </section>
      </div>
    </DashboardShell>
  );
}
