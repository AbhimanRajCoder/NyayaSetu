"use client";

import { useEffect, useState } from "react";
import { checkDeadline, draftNotice, fetchActionSheet, submitFeedback } from "@/lib/api";
import { pickText, UI_COPY } from "@/lib/i18n";
import type {
  ActionSheetResponse,
  DeadlineCheckResponse,
  DetectedLanguage,
  NoticeDraftResponse,
  UILanguage,
} from "@/lib/types";

interface ActionSheetModalProps {
  cardId: string | null;
  lang: DetectedLanguage;
  uiLang: UILanguage;
  selectedChipId?: string | null;
  onClose: () => void;
}

type ModalTab = "sheet" | "deadline" | "notice";

export function ActionSheetModal({
  cardId,
  lang,
  uiLang,
  selectedChipId,
  onClose,
}: ActionSheetModalProps) {
  const [sheet, setSheet] = useState<ActionSheetResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [tab, setTab] = useState<ModalTab>("sheet");
  const [checkedEvidence, setCheckedEvidence] = useState<Record<number, boolean>>({});

  // Deadline Check state
  const [incidentDate, setIncidentDate] = useState("");
  const [deadlineRes, setDeadlineRes] = useState<DeadlineCheckResponse | null>(null);
  const [deadlineLoading, setDeadlineLoading] = useState(false);

  // Notice Draft state
  const [noticeRes, setNoticeRes] = useState<NoticeDraftResponse | null>(null);
  const [placeholderNames, setPlaceholderNames] = useState<string[]>([]);
  const [noticeFields, setNoticeFields] = useState<Record<string, string>>({});
  const [copiedNotice, setCopiedNotice] = useState(false);
  const [copiedLink, setCopiedLink] = useState(false);

  // Feedback state
  const [feedbackSent, setFeedbackSent] = useState<boolean | null>(null);

  useEffect(() => {
    if (!cardId) return;
    let cancelled = false;
    setLoading(true);
    setError(null);
    setTab("sheet");
    setCheckedEvidence({});
    setDeadlineRes(null);
    setIncidentDate("");
    setNoticeRes(null);
    setNoticeFields({});
    setPlaceholderNames([]);
    setFeedbackSent(null);

    const reqLang: DetectedLanguage = uiLang === "hi" ? "hi" : lang;
    fetchActionSheet({
      card_id: cardId,
      lang: reqLang,
      selected_chip_id: selectedChipId ?? null,
    })
      .then((res) => {
        if (!cancelled) setSheet(res);
      })
      .catch((err) => {
        if (!cancelled) setError(err instanceof Error ? err.message : "Failed to load action sheet");
      })
      .finally(() => {
        if (!cancelled) setLoading(false);
      });

    draftNotice({ card_id: cardId, lang: reqLang, fields: {} })
      .then((res) => {
        if (!cancelled) {
          setNoticeRes(res);
          setPlaceholderNames(res.unfilled_placeholders);
        }
      })
      .catch(() => {
        // non-blocking
      });

    return () => {
      cancelled = true;
    };
  }, [cardId, lang, uiLang, selectedChipId]);

  if (!cardId) return null;

  const activeLang: UILanguage = uiLang === "hi" ? "hi" : "en";
  const shareUrl =
    typeof window !== "undefined" && sheet
      ? `${window.location.origin}/?card=${encodeURIComponent(sheet.card_id)}&lang=${encodeURIComponent(
          sheet.lang
        )}${selectedChipId ? `&chip=${encodeURIComponent(selectedChipId)}` : ""}`
      : "";

  async function handleRunDeadline(e: React.FormEvent) {
    e.preventDefault();
    if (!cardId || !incidentDate) return;
    setDeadlineLoading(true);
    try {
      const res = await checkDeadline({ card_id: cardId, incident_date: incidentDate });
      setDeadlineRes(res);
    } finally {
      setDeadlineLoading(false);
    }
  }

  async function handleGenerateNotice(e: React.FormEvent) {
    e.preventDefault();
    if (!cardId) return;
    const reqLang: DetectedLanguage = uiLang === "hi" ? "hi" : lang;
    const res = await draftNotice({ card_id: cardId, lang: reqLang, fields: noticeFields });
    setNoticeRes(res);
  }

  async function handleFeedback(helpful: boolean) {
    if (!cardId || feedbackSent !== null) return;
    await submitFeedback({ card_id: cardId, helpful, lang: uiLang });
    setFeedbackSent(helpful);
  }

  return (
    <div
      className="fixed inset-0 z-50 flex items-center justify-center bg-charcoal/50 p-3 sm:p-6"
      role="dialog"
      aria-modal="true"
      aria-label="Action Sheet"
    >
      <div className="print-only-sheet relative max-h-[92vh] w-full max-w-3xl overflow-y-auto rounded-[16px] border border-ash bg-paper p-5 shadow-xl sm:p-8">
        <div className="no-print flex items-start justify-between gap-4 border-b border-ash pb-4">
          <div>
            <span className="rounded-[4px] bg-chartreuse px-2.5 py-1 text-[11px] font-medium tracking-[0.06em] uppercase text-ink">
              Action Sheet · {sheet?.jurisdiction ?? "IN"}
            </span>
            <h2 className="font-editorial-heading mt-2 text-[24px] text-ink sm:text-[28px]">
              {sheet ? sheet.title : "Loading…"}
            </h2>
          </div>
          <button
            type="button"
            onClick={onClose}
            aria-label="Close action sheet"
            className="rounded-[8px] border border-ash px-3 py-1.5 text-[14px] text-ink hover:bg-sand"
          >
            Close ×
          </button>
        </div>

        {/* Segment Tab Control */}
        <div className="no-print mt-4 flex flex-wrap gap-2 border-b border-ash pb-4">
          {(
            [
              ["sheet", pickText(UI_COPY.actionSheet.tabSheet, activeLang)],
              ["deadline", pickText(UI_COPY.actionSheet.tabDeadline, activeLang)],
              ["notice", pickText(UI_COPY.actionSheet.tabNotice, activeLang)],
            ] as const
          ).map(([key, label]) => (
            <button
              key={key}
              type="button"
              onClick={() => setTab(key)}
              className={`rounded-[8px] px-4 py-2 text-[14px] font-medium transition ${
                tab === key ? "bg-sand text-ink" : "text-fossil hover:text-ink"
              }`}
            >
              {label}
            </button>
          ))}
        </div>

        {loading && <p className="py-8 text-[15px] text-fossil">Loading verified Action Sheet…</p>}
        {error && (
          <p className="mt-4 rounded-[8px] bg-alert-bg px-4 py-3 text-[14px] text-alert-ink">
            {error}
          </p>
        )}

        {!loading && sheet && tab === "sheet" && (
          <div className="mt-5 space-y-5">
            {/* Print-only header */}
            <div className="hidden print:block">
              <p className="text-[12px] uppercase tracking-wider text-fossil">
                NyayaSetu Citizen Action Sheet · {sheet.source_act} ({sheet.source_section})
              </p>
              <h1 className="font-editorial-heading mt-1 text-[26px] text-ink">{sheet.title}</h1>
            </div>

            {sheet.status.is_replaced_law_alert && sheet.status.replaces && (
              <div className="rounded-[8px] border border-saffron/40 bg-buttercream p-3.5 text-[13px] text-ink">
                <strong>Old-Law Guard:</strong> Replaces {sheet.status.replaces}
                {sheet.status.effective_from ? ` (Effective ${sheet.status.effective_from})` : ""}.
              </div>
            )}

            {sheet.extra_chip_note && (
              <div className="rounded-[8px] border border-ash bg-bone p-3.5 text-[14px] text-ink">
                <strong>Clarification Note:</strong> {sheet.extra_chip_note}
              </div>
            )}

            <p className="text-[15px] leading-relaxed text-ink">{sheet.plain}</p>

            {/* Evidence Checklist */}
            <div className="rounded-[12px] border border-ash bg-parchment p-4">
              <h3 className="text-[15px] font-semibold text-ink">
                {pickText(UI_COPY.actionSheet.evidenceTitle, activeLang)}
              </h3>
              <ul className="mt-3 space-y-2">
                {sheet.evidence.map((item, idx) => (
                  <li key={idx} className="flex items-start gap-2.5 text-[14px] text-ink">
                    <input
                      id={`evidence-item-${idx}`}
                      name={`evidence-${idx}`}
                      type="checkbox"
                      checked={Boolean(checkedEvidence[idx])}
                      onChange={(e) =>
                        setCheckedEvidence((prev) => ({ ...prev, [idx]: e.target.checked }))
                      }
                      className="mt-1 h-4 w-4 accent-ink"
                    />
                    <span className={checkedEvidence[idx] ? "line-through text-fossil" : ""}>
                      {item}
                    </span>
                  </li>
                ))}
              </ul>
            </div>

            {/* Next Steps */}
            <div className="rounded-[12px] border border-ash bg-paper p-4">
              <h3 className="text-[15px] font-semibold text-ink">
                {pickText(UI_COPY.actionSheet.stepsTitle, activeLang)}
              </h3>
              <ol className="mt-3 list-decimal space-y-2 pl-5 text-[14px] leading-relaxed text-ink">
                {sheet.steps.map((step, idx) => (
                  <li key={idx}>{step}</li>
                ))}
              </ol>
            </div>

            {/* Authority & Helpline */}
            <div className="rounded-[12px] border border-forest-ink/30 bg-meadow p-4 text-forest-ink">
              <h3 className="text-[14px] font-semibold uppercase tracking-[0.06em]">
                {pickText(UI_COPY.actionSheet.authorityTitle, activeLang)}
              </h3>
              <p className="mt-1.5 text-[15px] font-medium">{sheet.where_to_go.authority}</p>
              <p className="mt-1 text-[14px]">Helpline: {sheet.where_to_go.helpline}</p>
              {sheet.where_to_go.url && (
                <a
                  href={sheet.where_to_go.url}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="mt-1.5 inline-block text-[13px] font-medium underline underline-offset-4"
                >
                  {sheet.where_to_go.url} ↗
                </a>
              )}
            </div>

            {/* Source & Limits */}
            <div className="rounded-[8px] border border-ash bg-bone p-4 text-[13px] text-smoke">
              <p className="font-medium text-ink">
                {sheet.source_act} · {sheet.source_section} (Checked {sheet.status.checked_on})
              </p>
              <p className="mt-1">{sheet.source_passage}</p>
              <p className="mt-2 text-fossil">
                <strong>Limits:</strong> {sheet.limits}
              </p>
            </div>

            {/* Action Buttons: Print & WhatsApp Share */}
            <div className="no-print flex flex-wrap items-center gap-2.5 border-t border-ash pt-4">
              <button
                type="button"
                onClick={() => window.print()}
                className="rounded-[8px] bg-ink px-4 py-2.5 text-[14px] font-medium text-paper hover:bg-forest-ink"
              >
                {pickText(UI_COPY.actionSheet.printBtn, activeLang)}
              </button>
              <a
                href={`https://wa.me/?text=${encodeURIComponent(
                  `NyayaSetu Legal Card (${sheet.title}): ${shareUrl}`
                )}`}
                target="_blank"
                rel="noopener noreferrer"
                className="rounded-[8px] border border-ink px-4 py-2.5 text-[14px] font-medium text-ink hover:bg-sand"
              >
                {pickText(UI_COPY.actionSheet.whatsappBtn, activeLang)}
              </a>
              <button
                type="button"
                onClick={() => {
                  navigator.clipboard?.writeText(shareUrl);
                  setCopiedLink(true);
                  setTimeout(() => setCopiedLink(false), 2000);
                }}
                className="rounded-[8px] border border-ash px-3.5 py-2.5 text-[13px] text-smoke hover:border-ink"
              >
                {copiedLink
                  ? "Copied!"
                  : pickText(UI_COPY.actionSheet.copyLinkBtn, activeLang)}
              </button>
            </div>

            {/* Anonymous Feedback (F10) */}
            <div className="no-print flex flex-wrap items-center justify-between gap-3 rounded-[8px] border border-ash bg-parchment px-4 py-3 text-[13px]">
              <span className="font-medium text-ink">
                {feedbackSent !== null
                  ? pickText(UI_COPY.actionSheet.feedbackSaved, activeLang)
                  : pickText(UI_COPY.actionSheet.helpfulPrompt, activeLang)}
              </span>
              {feedbackSent === null && (
                <div className="flex gap-2">
                  <button
                    type="button"
                    onClick={() => handleFeedback(true)}
                    className="rounded-[6px] border border-ink bg-paper px-3 py-1 font-medium text-ink hover:bg-chartreuse"
                  >
                    {pickText(UI_COPY.actionSheet.yes, activeLang)}
                  </button>
                  <button
                    type="button"
                    onClick={() => handleFeedback(false)}
                    className="rounded-[6px] border border-ash bg-paper px-3 py-1 text-smoke hover:border-ink"
                  >
                    {pickText(UI_COPY.actionSheet.no, activeLang)}
                  </button>
                </div>
              )}
            </div>
          </div>
        )}

        {/* Tab 2: Deadline Check */}
        {!loading && sheet && tab === "deadline" && (
          <div className="no-print mt-5 space-y-4">
            <p className="text-[14px] text-smoke">
              Enter the date the problem occurred (e.g., last working day, bounced cheque Return Memo
              date, or defective purchase date) to check your statutory filing window.
            </p>
            <form onSubmit={handleRunDeadline} className="flex flex-wrap items-end gap-3">
              <div>
                <label
                  htmlFor="nyayasetu-incident-date"
                  className="block text-[12px] font-medium text-smoke"
                >
                  Incident / Notice Date
                </label>
                <input
                  id="nyayasetu-incident-date"
                  type="date"
                  required
                  value={incidentDate}
                  onChange={(e) => setIncidentDate(e.target.value)}
                  className="mt-1 rounded-[8px] border border-pebble bg-paper px-3 py-2 text-[14px] text-ink"
                />
              </div>
              <button
                type="submit"
                disabled={deadlineLoading || !incidentDate}
                className="rounded-[8px] bg-ink px-4 py-2.5 text-[14px] font-medium text-paper hover:bg-forest-ink disabled:opacity-50"
              >
                {deadlineLoading ? "Calculating…" : "Check Time Limit"}
              </button>
            </form>

            {deadlineRes && (
              <div className="rounded-[12px] border border-ash bg-parchment p-4">
                <div className="flex flex-wrap items-center justify-between gap-2">
                  <span
                    className={`rounded-[4px] px-2.5 py-1 text-[12px] font-medium ${
                      deadlineRes.urgency_status === "expired"
                        ? "bg-alert-bg text-alert-ink"
                        : deadlineRes.urgency_status === "urgent_under_90_days"
                        ? "bg-buttercream text-ink"
                        : "bg-meadow text-forest-ink"
                    }`}
                  >
                    {deadlineRes.urgency_status.replaceAll("_", " ").toUpperCase()}
                  </span>
                  {deadlineRes.deadline_date && (
                    <span className="text-[14px] font-medium text-ink">
                      Estimated Deadline: {deadlineRes.deadline_date} ({deadlineRes.days_remaining}{" "}
                      days)
                    </span>
                  )}
                </div>
                <p className="mt-2.5 text-[14px] text-ink">
                  {pickText(deadlineRes.rule_summary, activeLang)}
                </p>
                <p className="mt-2 text-[12px] text-fossil">
                  {pickText(deadlineRes.disclaimer, activeLang)}
                </p>
              </div>
            )}
          </div>
        )}

        {/* Tab 3: Fixed Template Draft Notice */}
        {!loading && sheet && tab === "notice" && (
          <div className="no-print mt-5 space-y-4">
            <p className="text-[14px] text-smoke">
              Pre-reviewed deterministic notice template (zero AI text generation). Fill the fields
              below and copy your starting letter:
            </p>
            {placeholderNames.length > 0 && (
              <form onSubmit={handleGenerateNotice} className="space-y-3">
                <div className="grid gap-3 sm:grid-cols-2">
                  {placeholderNames.map((field, idx) => (
                    <div key={field}>
                      <label
                        htmlFor={`notice-field-${idx}`}
                        className="block text-[12px] font-medium text-smoke"
                      >
                        {field}
                      </label>
                      <input
                        id={`notice-field-${idx}`}
                        name={`notice-field-${idx}`}
                        type="text"
                        value={noticeFields[field] ?? ""}
                        onChange={(e) =>
                          setNoticeFields((prev) => ({ ...prev, [field]: e.target.value }))
                        }
                        placeholder={`Enter ${field}`}
                        className="mt-1 w-full rounded-[8px] border border-pebble bg-paper px-3 py-2 text-[14px] text-ink focus:border-ink focus:outline-none"
                      />
                    </div>
                  ))}
                </div>
                <button
                  type="submit"
                  className="rounded-[8px] bg-ink px-4 py-2 text-[14px] font-medium text-paper hover:bg-forest-ink"
                >
                  Update Draft Preview
                </button>
              </form>
            )}

            {noticeRes && (
              <div className="rounded-[12px] border border-ash bg-bone p-4">
                <div className="mb-2 flex items-center justify-between">
                  <span className="text-[12px] font-medium text-smoke">Notice Draft Preview</span>
                  <button
                    type="button"
                    onClick={() => {
                      navigator.clipboard?.writeText(noticeRes.draft_text);
                      setCopiedNotice(true);
                      setTimeout(() => setCopiedNotice(false), 2000);
                    }}
                    className="rounded-[6px] border border-ink bg-paper px-3 py-1 text-[12px] font-medium text-ink hover:bg-sand"
                  >
                    {copiedNotice ? "Copied!" : "Copy Draft"}
                  </button>
                </div>
                <pre className="whitespace-pre-wrap font-sans text-[13px] leading-relaxed text-ink">
                  {noticeRes.draft_text}
                </pre>
              </div>
            )}
          </div>
        )}
      </div>
    </div>
  );
}
