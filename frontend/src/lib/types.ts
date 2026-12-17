export type CardCategory =
  | "wages"
  | "consumer"
  | "cyber"
  | "police"
  | "criminal"
  | "cheque_money"
  | "rti"
  | "family_women"
  | "rent";

export type UILanguage = "en" | "hi";
export type DetectedLanguage =
  | "en"
  | "hi"
  | "as"
  | "bn"
  | "brx"
  | "doi"
  | "gu"
  | "kn"
  | "ks"
  | "kok"
  | "mai"
  | "ml"
  | "mni"
  | "mr"
  | "ne"
  | "or"
  | "pa"
  | "sa"
  | "sat"
  | "sd"
  | "ta"
  | "te"
  | "ur";
export type QueryLanguage = "auto" | DetectedLanguage;

export interface LocalizedText {
  en: string;
  hi: string;
  mr?: string | null;
}

export interface LocalizedList {
  en: string[];
  hi: string[];
  mr?: string[] | null;
}

export interface AuthorityInfo {
  authority: string;
  helpline: string;
  url?: string | null;
}

export interface CardSource {
  act: string;
  section: string;
  passage: string;
  url: string;
}

export interface CardStatus {
  is_replaced_law_alert: boolean;
  replaces?: string | null;
  effective_from?: string | null;
  checked_on: string;
  reviewed_by: string;
  note?: LocalizedText | null;
}

export interface LegalCard {
  id: string;
  category: CardCategory;
  jurisdiction: string;
  title: LocalizedText;
  situations: LocalizedList;
  source: CardSource;
  plain: LocalizedText;
  limits: LocalizedText;
  status: CardStatus;
  evidence: LocalizedList;
  steps: LocalizedList;
  where_to_go: {
    en: AuthorityInfo;
    hi: AuthorityInfo;
    mr?: AuthorityInfo | null;
  };
  time_limit_years?: number | null;
  time_limit_days?: number | null;
  time_limit_note?: LocalizedText | null;
  clarify_chips: string[];
  notice_template?: LocalizedText | null;
}

export interface HealthResponse {
  status: string;
  model: string;
  api_key_configured: boolean;
  cards_loaded: number;
  situations_indexed: number;
  passages_indexed: number;
  statute_sections_indexed: number;
  examples_cached: number;
  vector_dim: number;
  raw_dim: number;
}

export interface ExampleQuery {
  id: string;
  text: string;
  lang: DetectedLanguage;
  state: string;
  expected_category: CardCategory;
  label: LocalizedText;
}

export interface MetaResponse {
  product: string;
  ai_model: string;
  languages: Array<{ code: QueryLanguage; label: string }>;
  states: Array<{ code: string; name: string }>;
  covered_topics: string[];
  example_queries: ExampleQuery[];
  emergency_helplines: Record<string, string>;
}

export interface SearchRequest {
  text: string;
  lang: QueryLanguage;
  state: string;
}

export interface SafetyAlert {
  triggered: boolean;
  kind: "immediate_danger" | "cyber_golden_hour";
  helplines: string[];
  message: LocalizedText;
}

export interface OldLawReference {
  legacy_citation: string;
  current_law: string;
  effective_from: string;
  note: LocalizedText;
}

export interface ClarifyChipOption {
  chip_id: string;
  group: string;
  label: LocalizedText;
}

export interface CardMatchSummary {
  card_id: string;
  category: CardCategory;
  jurisdiction: string;
  title: LocalizedText;
  strength: "strong" | "possible";
  matched_situation: string;
  plain: LocalizedText;
  limits: LocalizedText;
  source_act: string;
  source_section: string;
  source_passage: string;
  source_url: string;
  checked_on: string;
  is_replaced_law_alert: boolean;
  replaces?: string | null;
  replaced_law_note?: LocalizedText | null;
  clarify_chips: string[];
}

export interface StatuteReference {
  chunk_id: string;
  act_name: string;
  section: string;
  heading: string;
  jurisdiction: string;
  text: string;
  official_url: string;
  replaces?: string | null;
  effective_from?: string | null;
  strength: "strong" | "possible";
}

export interface NoMatchGuidance {
  message: LocalizedText;
  covered_topics: string[];
  legal_aid_helpline: string;
  legal_aid_name: string;
}

export interface SearchResponse {
  status: "matched" | "needs_clarification" | "statute_only" | "no_match";
  detected_lang: DetectedLanguage;
  state_applied: string;
  retrieval_mode: "param2_live" | "saved_example" | "keyword_fallback";
  is_saved_result: boolean;
  safety_alerts: SafetyAlert[];
  old_law_translations: OldLawReference[];
  results: CardMatchSummary[];
  statute_references: StatuteReference[];
  statute_only_notice?: LocalizedText | null;
  clarify_options: ClarifyChipOption[];
  no_match?: NoMatchGuidance | null;
}

export interface ClarifyRequest {
  candidate_card_ids: string[];
  selected_chip_id: string;
  lang: DetectedLanguage;
  state: string;
}

export interface ClarifyResponse {
  selected_chip_id: string;
  ordered_card_ids: string[];
  extra_note?: LocalizedText | null;
  extra_steps: string[];
  cards: CardMatchSummary[];
}

export interface DeadlineCheckRequest {
  card_id: string;
  incident_date: string;
}

export interface DeadlineCheckResponse {
  card_id: string;
  incident_date: string;
  deadline_date?: string | null;
  days_remaining?: number | null;
  urgency_status: "within_limit" | "urgent_under_90_days" | "expired" | "no_fixed_limit";
  rule_summary: LocalizedText;
  disclaimer: LocalizedText;
}

export interface NoticeDraftRequest {
  card_id: string;
  lang: DetectedLanguage;
  fields: Record<string, string>;
}

export interface NoticeDraftResponse {
  card_id: string;
  lang: DetectedLanguage;
  has_template: boolean;
  draft_text: string;
  unfilled_placeholders: string[];
}

export interface ActionSheetRequest {
  card_id: string;
  lang: DetectedLanguage;
  selected_chip_id?: string | null;
  incident_date?: string | null;
}

export interface ActionSheetResponse {
  card_id: string;
  category: CardCategory;
  jurisdiction: string;
  lang: DetectedLanguage;
  title: string;
  plain: string;
  limits: string;
  source_act: string;
  source_section: string;
  source_passage: string;
  source_url: string;
  status: CardStatus;
  evidence: string[];
  steps: string[];
  where_to_go: AuthorityInfo;
  extra_chip_note?: string | null;
  deadline_check?: DeadlineCheckResponse | null;
  has_notice_template: boolean;
  share_path: string;
}

export interface FeedbackRequest {
  card_id: string;
  helpful: boolean;
  lang?: DetectedLanguage | null;
}

export interface FeedbackResponse {
  recorded: boolean;
  card_id: string;
  helpful: boolean;
  recorded_at: string;
}

export interface CrosswalkItem {
  old_act: string;
  old_section: string;
  new_act: string;
  new_section: string;
  effective_from: string;
  topic: string;
  related_card_id: string;
}

export interface CrosswalkResponse {
  count: number;
  items: CrosswalkItem[];
}
