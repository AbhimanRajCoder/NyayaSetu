import type { CardCategory, DetectedLanguage, LocalizedText, UILanguage } from "./types";

const DEVANAGARI_SET = new Set<string>(["hi", "mr", "brx", "doi", "kok", "mai", "ne", "sa"]);

export const LANGUAGE_DISPLAY_NAMES: Record<DetectedLanguage, string> = {
  en: "English / Hinglish",
  hi: "Hindi (हिन्दी)",
  as: "Assamese (অসমীয়া)",
  bn: "Bengali (বাংলা)",
  brx: "Bodo (बर')",
  doi: "Dogri (डोगरी)",
  gu: "Gujarati (ગુજરાતી)",
  kn: "Kannada (ಕನ್ನಡ)",
  ks: "Kashmiri (کٲشُر)",
  kok: "Konkani (कोंकणी)",
  mai: "Maithili (मैथिली)",
  ml: "Malayalam (മലയാളം)",
  mni: "Manipuri / Meitei (ꯃꯤꯇꯩ ꯂꯣꯟ)",
  mr: "Marathi (मराठी)",
  ne: "Nepali (नेपाली)",
  or: "Odia (ଓଡ଼ିଆ)",
  pa: "Punjabi (ਪੰਜਾਬੀ)",
  sa: "Sanskrit (संस्कृतम्)",
  sat: "Santali (ᱥᱟᱱᱛᱟᱲᱤ)",
  sd: "Sindhi (سنڌي)",
  ta: "Tamil (தமிழ்)",
  te: "Telugu (తెలుగు)",
  ur: "Urdu (اردو)",
};

export function pickText(text: LocalizedText, lang: UILanguage | DetectedLanguage): string {
  if (lang === "mr" && text.mr) return text.mr;
  if (DEVANAGARI_SET.has(lang)) return text.hi;
  return text.en;
}

export interface DomainSpec {
  id: CardCategory;
  pastelClass: string;
  jurisdictionBadge: LocalizedText;
  title: LocalizedText;
  statute: string;
  description: LocalizedText;
  cardCount: number;
}

export const DOMAIN_SPECS: DomainSpec[] = [
  {
    id: "wages",
    pastelClass: "bg-lime-surface",
    jurisdictionBadge: { en: "Pan-India · IN", hi: "अखिल भारतीय · IN" },
    title: { en: "Wages & Salary", hi: "वेतन व मजदूरी" },
    statute: "Code on Wages, 2019",
    description: {
      en: "Delayed pay, 2-working-day exit FnF dues, illegal deductions (>50% cap), minimum wage & overtime.",
      hi: "सैलरी में देरी, नौकरी छोड़ने पर 2 कार्यदिवस में FnF, अवैध कटौती व ओवरटाइम।",
    },
    cardCount: 10,
  },
  {
    id: "consumer",
    pastelClass: "bg-mint-surface",
    jurisdictionBadge: { en: "Pan-India · IN", hi: "अखिल भारतीय · IN" },
    title: { en: "Consumer & E-Commerce", hi: "उपभोक्ता व ई-कॉमर्स" },
    statute: "Consumer Protection Act, 2019",
    description: {
      en: "Paid undelivered items, defective goods, refused refunds, dark patterns, NCH 1915 & e-Jagriti.",
      hi: "पैसे के बाद डिलीवरी न मिलना, खराब सामान, रिफंड से इनकार, 1915 व ई-जागृति।",
    },
    cardCount: 10,
  },
  {
    id: "cyber",
    pastelClass: "bg-buttercream",
    jurisdictionBadge: { en: "Pan-India · IN", hi: "अखिल भारतीय · IN" },
    title: { en: "Cyber & UPI Fraud", hi: "साइबर व यूपीआई ठगी" },
    statute: "IT Act 2000 & RBI Zero Liability",
    description: {
      en: "Unauthorized UPI debits (3-day zero liability), OTP/phishing scams, 1930 golden hour & Ombudsman.",
      hi: "बिना ओटीपी पैसे कटना (3-दिन नियम), ऑनलाइन ठगी, 1930 व आरबीआई लोकपाल।",
    },
    cardCount: 10,
  },
  {
    id: "police",
    pastelClass: "bg-lavender-surface",
    jurisdictionBadge: { en: "Pan-India · IN", hi: "अखिल भारतीय · IN" },
    title: { en: "Police & FIR Rights", hi: "पुलिस व एफआईआर अधिकार" },
    statute: "BNSS, 2023 (Replaces CrPC)",
    description: {
      en: "Zero FIR & e-FIR right, FIR refusal remedies (SP/Magistrate), Sec 35(3) notice & 24-hr rule.",
      hi: "जीरो व ई-एफआईआर, थाना इनकार पर एसपी/मजिस्ट्रेट उपाय, गिरफ्तारी नियम।",
    },
    cardCount: 10,
  },
  {
    id: "criminal",
    pastelClass: "bg-blush-surface",
    jurisdictionBadge: { en: "Pan-India · IN", hi: "अखिल भारतीय · IN" },
    title: { en: "Criminal Offences", hi: "आपराधिक मामले व सुरक्षा" },
    statute: "BNS, 2023 (Replaces IPC)",
    description: {
      en: "Cheating (BNS 318), breach of trust (316), snatching (304), stalking (78), threats (351) & assault.",
      hi: "धोखाधड़ी (BNS 318), अमानत में खयानत, झपटमारी, पीछा करना व धमकी।",
    },
    cardCount: 10,
  },
  {
    id: "cheque_money",
    pastelClass: "bg-meadow",
    jurisdictionBadge: { en: "Pan-India · IN", hi: "अखिल भारतीय · IN" },
    title: { en: "Cheque Bounce & Money", hi: "चेक बाउंस व लेन-देन" },
    statute: "NI Act Sec 138 & Contract Act",
    description: {
      en: "30-day cheque notice, 1-month court window, UPI friendly loans, MSME invoices & agent abuse.",
      hi: "30-दिन चेक बाउंस नोटिस, कोर्ट समयसीमा, उधार वसूली व रिकवरी एजेंट नियम।",
    },
    cardCount: 10,
  },
  {
    id: "rti",
    pastelClass: "bg-mint-surface",
    jurisdictionBadge: { en: "Pan-India · IN", hi: "अखिल भारतीय · IN" },
    title: { en: "RTI & Public Services", hi: "आरटीआई व सरकारी सेवाएं" },
    statute: "RTI Act, 2005",
    description: {
      en: "Rs 10 filing & BPL waiver, 30-day PIO timeout, 48-hr life/liberty, 1st/2nd Appeals & inspection.",
      hi: "आरटीआई आवेदन, 30 दिन में जवाब न मिलना, प्रथम/द्वितीय अपील व निरीक्षण।",
    },
    cardCount: 10,
  },
  {
    id: "family_women",
    pastelClass: "bg-lavender-surface",
    jurisdictionBadge: { en: "Pan-India · IN", hi: "अखिल भारतीय · IN" },
    title: { en: "Family, Women & Seniors", hi: "परिवार, महिला व वरिष्ठ नागरिक" },
    statute: "PWDVA 2005 · BNSS 144 · POSH",
    description: {
      en: "Domestic violence protection (181), maintenance, BNS 85 cruelty, senior citizens (14567) & 1098.",
      hi: "घरेलू हिंसा सुरक्षा (181), गुजारा भत्ता (BNSS 144), वरिष्ठ नागरिक व 1098।",
    },
    cardCount: 10,
  },
  {
    id: "rent",
    pastelClass: "bg-buttercream",
    jurisdictionBadge: { en: "Maharashtra Only · MH", hi: "केवल महाराष्ट्र · MH" },
    title: { en: "Rent & Housing (MH)", hi: "किराया व आवास (महाराष्ट्र)" },
    statute: "Maharashtra Rent Control Act, 1999",
    description: {
      en: "Security deposit return, forced lock-out, water/power cut (Sec 29) & Leave & Licence Sec 24.",
      hi: "डिपॉजिट वापसी, जबरन बेदखली, पानी-बिजली बंद (धारा 29) व लीव एंड लाइसेंस।",
    },
    cardCount: 10,
  },
];

export const UI_COPY = {
  announcement: {
    en: "NyayaSetu · Powered solely by BharatGen Param 2 Embedding · 90 Citizen Legal Cards + 23 Active Central Acts ·",
    hi: "न्यायसेतु · केवल BharatGen Param 2 Embedding द्वारा संचालित · 90 नागरिक कानूनी कार्ड व 23 केंद्रीय अधिनियम ·",
  },
  announcementLink: {
    en: "Explore Benchmarks →",
    hi: "बेंचमार्क देखें →",
  },
  nav: {
    search: { en: "Search Law", hi: "कानून खोजें" },
    domains: { en: "9 Legal Domains", hi: "9 कानूनी क्षेत्र" },
    crosswalk: { en: "Law Crosswalk", hi: "पुराना-नया कानून" },
    benchmarks: { en: "Benchmarks & Privacy", hi: "मूल्यांकन व गोपनीयता" },
    emergency: { en: "Emergency 112", hi: "आपातकाल 112" },
    cta: { en: "Start Searching", hi: "खोज शुरू करें" },
  },
  hero: {
    pill: {
      en: "Param 2 Only · Zero LLM · 100% Verified Sources →",
      hi: "केवल Param 2 · बिना LLM · 100% सत्यापित स्रोत →",
    },
    titleStart: {
      en: "Describe your problem. Find the",
      hi: "अपनी समस्या लिखें। सटीक",
    },
    titleAccent: {
      en: "exact Indian law.",
      hi: "भारतीय कानून जानें।",
    },
    subtitle: {
      en: "Write in English, Hinglish, Hindi, Tamil, Bengali, Marathi, or any of India's 22 scheduled languages—no Act or section numbers needed. Get verified provisions, old-law alerts, checklists, deadlines, and draft notices without AI hallucination.",
      hi: "हिंदी, हिंग्लिश, अंग्रेजी, मराठी, तमिल, बांग्ला या भारत की सभी 22 अनुसूचित भाषाओं में लिखें—कानूनी धारा जानने की जरूरत नहीं। सत्यापित कानून, पुराने कानून की चेतावनी, समयसीमा और नोटिस ड्राफ्ट पाएं।",
    },
    primaryCta: { en: "Find Your Law →", hi: "कानून खोजें →" },
    secondaryCta: { en: "Browse 9 Domains", hi: "9 विषय देखें" },
    trustLine: {
      en: "90 Action Cards · 23 Active Central Acts (3,627 chunks) · Tested on All 22 Indian Languages",
      hi: "90 एक्शन कार्ड · 23 सक्रिय केंद्रीय अधिनियम · सभी 22 भारतीय भाषाओं पर परीक्षित",
    },
  },
  console: {
    headerLabel: {
      en: "LIVE LEGAL ROUTER · PARAM 2 EMBEDDING",
      hi: "लाइव लीगल राउटर · PARAM 2 EMBEDDING",
    },
    placeholder: {
      en: "Example: Mere employer ne 3 mahine se salary nahi di, or write in Hindi, Tamil, Bengali, Marathi, Telugu, Urdu...",
      hi: "उदाहरण: मेरी कंपनी ने 3 महीने से वेतन नहीं दिया है, या किसी भी भारतीय भाषा में लिखें...",
    },
    langLabel: { en: "Language / Script", hi: "भाषा / लिपि" },
    stateLabel: { en: "State / Jurisdiction", hi: "राज्य / क्षेत्राधिकार" },
    mhNote: {
      en: "Maharashtra selected: unlocks Maharashtra Rent Control Act, 1999 cards.",
      hi: "महाराष्ट्र चयनित: महाराष्ट्र किराया नियंत्रण अधिनियम, 1999 के कार्ड सक्रिय।",
    },
    nonMhNote: {
      en: "State isolation active: Maharashtra-only Rent Act cards are filtered out.",
      hi: "राज्य फ़िल्टर सक्रिय: केवल महाराष्ट्र के किराया कार्ड अन्य राज्यों में नहीं दिखेंगे।",
    },
    examplesLabel: { en: "Try an everyday example:", hi: "एक उदाहरण आज़माएं:" },
    submit: { en: "Search Verified Law →", hi: "सत्यापित कानून खोजें →" },
    searching: { en: "Matching with Param 2…", hi: "Param 2 से मिलान जारी…" },
    clear: { en: "Clear", hi: "साफ़ करें" },
    minCharsHint: { en: "Min 10 characters", hi: "न्यूनतम 10 अक्षर" },
  },
  results: {
    strongMatch: { en: "Strong match", hi: "मज़बूत मिलान" },
    possibleMatch: { en: "Possible match", hi: "संभावित मिलान" },
    whyMatched: { en: "Why this matched", hi: "यह क्यों मिला" },
    oldLawPrefix: { en: "Old-Law Guard · Replaces", hi: "पुराने कानून की चेतावनी · प्रतिस्थापित" },
    officialLink: { en: "Official Source ↗", hi: "आधिकारिक स्रोत ↗" },
    checkedOn: { en: "Checked", hi: "सत्यापित" },
    limitsLabel: { en: "What this does not decide", hi: "सीमाएं (कानूनी सलाह नहीं)" },
    openActionSheet: { en: "Open Action Sheet & Tools →", hi: "एक्शन शीट व टूल्स खोलें →" },
    clarifyTitle: {
      en: "One-tap clarification (deterministic rules, zero extra AI call):",
      hi: "एक टैप में स्पष्ट करें (बिना किसी अतिरिक्त AI कॉल के):",
    },
    statutesTitle: {
      en: "Related Official Indian Statute Sections (Layer 2 Index)",
      hi: "संबंधित आधिकारिक भारतीय कानूनी धाराएं (Layer 2)",
    },
    noMatchTitle: {
      en: "I could not find a reliable match",
      hi: "इस प्रश्न के लिए सटीक मिलान नहीं मिला",
    },
  },
  actionSheet: {
    tabSheet: { en: "Action Sheet", hi: "एक्शन शीट" },
    tabDeadline: { en: "Deadline Check", hi: "समयसीमा जांच" },
    tabNotice: { en: "Draft Notice", hi: "नोटिस ड्राफ्ट" },
    evidenceTitle: { en: "Evidence Checklist to Collect", hi: "एकत्र करने योग्य सबूत" },
    stepsTitle: { en: "Recommended Next Steps", hi: "आगे के कदम" },
    authorityTitle: { en: "Where to Go & Helpline", hi: "कहां शिकायत करें व हेल्पलाइन" },
    printBtn: { en: "Print Action Sheet", hi: "प्रिंट करें" },
    whatsappBtn: { en: "Share on WhatsApp", hi: "व्हाट्सएप पर साझा करें" },
    copyLinkBtn: { en: "Copy Share Link", hi: "लिंक कॉपी करें" },
    helpfulPrompt: { en: "Was this card helpful?", hi: "क्या यह जानकारी उपयोगी थी?" },
    yes: { en: "Yes, helpful", hi: "हाँ, उपयोगी थी" },
    no: { en: "Needs improvement", hi: "सुधार चाहिए" },
    feedbackSaved: {
      en: "Recorded anonymously (card ID only — query text is never saved).",
      hi: "अनाम प्रतिक्रिया सहेजी गई (केवल कार्ड ID, आपका प्रश्न नहीं)।",
    },
  },
} as const;
