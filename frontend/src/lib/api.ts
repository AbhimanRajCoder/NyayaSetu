import type {
  ActionSheetRequest,
  ActionSheetResponse,
  CardCategory,
  ClarifyRequest,
  ClarifyResponse,
  CrosswalkResponse,
  DeadlineCheckRequest,
  DeadlineCheckResponse,
  FeedbackRequest,
  FeedbackResponse,
  HealthResponse,
  LegalCard,
  LocalizedText,
  MetaResponse,
  NoticeDraftRequest,
  NoticeDraftResponse,
  SearchRequest,
  SearchResponse,
} from "./types";

export class ApiClientError extends Error {
  status: number;
  code?: string;
  bilingualMessage?: LocalizedText;

  constructor(
    message: string,
    status: number,
    code?: string,
    bilingualMessage?: LocalizedText
  ) {
    super(message);
    this.name = "ApiClientError";
    this.status = status;
    this.code = code;
    this.bilingualMessage = bilingualMessage;
  }
}

async function requestJson<T>(url: string, init?: RequestInit): Promise<T> {
  const res = await fetch(url, {
    ...init,
    headers: {
      "Content-Type": "application/json",
      ...(init?.headers ?? {}),
    },
  });

  if (!res.ok) {
    let code: string | undefined;
    let bilingual: LocalizedText | undefined;
    let message = `Request failed (${res.status})`;
    try {
      const errBody = await res.json();
      const detail = errBody?.detail;
      if (detail && typeof detail === "object" && !Array.isArray(detail)) {
        code = typeof detail.code === "string" ? detail.code : undefined;
        if (detail.message?.en && detail.message?.hi) {
          bilingual = detail.message as LocalizedText;
          message = detail.message.en;
        }
      } else if (typeof detail === "string") {
        message = detail;
      }
    } catch {
      // keep default status message
    }
    throw new ApiClientError(message, res.status, code, bilingual);
  }

  return (await res.json()) as T;
}

export function fetchHealth(): Promise<HealthResponse> {
  return requestJson<HealthResponse>("/health", { method: "GET" });
}

export function fetchMeta(): Promise<MetaResponse> {
  return requestJson<MetaResponse>("/api/v1/meta", { method: "GET" });
}

export function searchLaw(payload: SearchRequest): Promise<SearchResponse> {
  return requestJson<SearchResponse>("/api/v1/search", {
    method: "POST",
    body: JSON.stringify(payload),
  });
}

export function clarifyResults(payload: ClarifyRequest): Promise<ClarifyResponse> {
  return requestJson<ClarifyResponse>("/api/v1/clarify", {
    method: "POST",
    body: JSON.stringify(payload),
  });
}

export function listCards(params?: {
  category?: CardCategory;
  state?: string;
}): Promise<LegalCard[]> {
  const qs = new URLSearchParams();
  if (params?.category) qs.set("category", params.category);
  if (params?.state) qs.set("state", params.state);
  const query = qs.toString();
  return requestJson<LegalCard[]>(`/api/v1/cards${query ? `?${query}` : ""}`, {
    method: "GET",
  });
}

export function fetchCard(cardId: string): Promise<LegalCard> {
  return requestJson<LegalCard>(`/api/v1/cards/${encodeURIComponent(cardId)}`, {
    method: "GET",
  });
}

export function fetchCrosswalk(q?: string): Promise<CrosswalkResponse> {
  const qs = q && q.trim() ? `?q=${encodeURIComponent(q.trim())}` : "";
  return requestJson<CrosswalkResponse>(`/api/v1/crosswalk${qs}`, {
    method: "GET",
  });
}

export function fetchActionSheet(
  payload: ActionSheetRequest
): Promise<ActionSheetResponse> {
  return requestJson<ActionSheetResponse>("/api/v1/action-sheet", {
    method: "POST",
    body: JSON.stringify(payload),
  });
}

export function checkDeadline(
  payload: DeadlineCheckRequest
): Promise<DeadlineCheckResponse> {
  return requestJson<DeadlineCheckResponse>("/api/v1/deadline-check", {
    method: "POST",
    body: JSON.stringify(payload),
  });
}

export function draftNotice(payload: NoticeDraftRequest): Promise<NoticeDraftResponse> {
  return requestJson<NoticeDraftResponse>("/api/v1/notice-draft", {
    method: "POST",
    body: JSON.stringify(payload),
  });
}

export function submitFeedback(payload: FeedbackRequest): Promise<FeedbackResponse> {
  return requestJson<FeedbackResponse>("/api/v1/feedback", {
    method: "POST",
    body: JSON.stringify(payload),
  });
}
