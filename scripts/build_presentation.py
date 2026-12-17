"""Generate a formatted 10-slide 16:9 PowerPoint presentation for NyayaSetu."""

from __future__ import annotations

from pathlib import Path
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Pt

OUT_PATH = Path(__file__).resolve().parent.parent / "extra" / "NyayaSetu_Presentation.pptx"

# Brand Palette (Maze + Lattice Editorial System)
C_BONE = RGBColor(0xF5, 0xF4, 0xF0)
C_PAPER = RGBColor(0xFF, 0xFF, 0xFF)
C_FOREST = RGBColor(0x00, 0x1F, 0x1F)
C_INK = RGBColor(0x1C, 0x1C, 0x1C)
C_MUTED = RGBColor(0x5C, 0x70, 0x70)
C_RULE = RGBColor(0xD2, 0xCE, 0xC6)
C_CHARTREUSE = RGBColor(0xDB, 0xF5, 0x70)
C_MEADOW = RGBColor(0xCD, 0xFA, 0xCE)
C_MINT = RGBColor(0xE4, 0xF7, 0xF9)
C_LAVENDER = RGBColor(0xE1, 0xE1, 0xFA)
C_BUTTER = RGBColor(0xFF, 0xF3, 0xC2)
C_CRIMSON_BG = RGBColor(0xFE, 0xF2, 0xF2)
C_CRIMSON_INK = RGBColor(0x99, 0x1B, 0x1B)
C_TEAL_TEXT = RGBColor(0xCD, 0xE2, 0xE2)

FONT_HEAD = "Georgia"
FONT_BODY = "Calibri"


def set_bg(slide, color: RGBColor) -> None:
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_rect(
    slide,
    left: float,
    top: float,
    width: float,
    height: float,
    fill_color: RGBColor,
    border_color: RGBColor | None = None,
    border_pt: float = 1.0,
    rounded: bool = True,
):
    shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    shp = slide.shapes.add_shape(shape_type, Inches(left), Inches(top), Inches(width), Inches(height))
    if rounded and len(shp.adjustments) > 0:
        shp.adjustments[0] = 0.04
    shp.fill.solid()
    shp.fill.fore_color.rgb = fill_color
    if border_color is not None:
        shp.line.color.rgb = border_color
        shp.line.width = Pt(border_pt)
    else:
        shp.line.fill.background()
    return shp


def add_text(
    slide,
    left: float,
    top: float,
    width: float,
    height: float,
    text: str,
    size: int = 16,
    bold: bool = False,
    color: RGBColor = C_INK,
    font_name: str = FONT_BODY,
    align: PP_ALIGN = PP_ALIGN.LEFT,
):
    tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Pt(2)
    tf.margin_right = Pt(2)
    tf.margin_top = Pt(2)
    tf.margin_bottom = Pt(2)
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.name = font_name
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color
    return tb


def add_pill(
    slide,
    left: float,
    top: float,
    width: float,
    height: float,
    text: str,
    bg_color: RGBColor = C_CHARTREUSE,
    fg_color: RGBColor = C_FOREST,
    border_color: RGBColor | None = None,
    size: int = 11,
):
    shp = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height)
    )
    if len(shp.adjustments) > 0:
        shp.adjustments[0] = 0.5
    shp.fill.solid()
    shp.fill.fore_color.rgb = bg_color
    if border_color:
        shp.line.color.rgb = border_color
        shp.line.width = Pt(1.0)
    else:
        shp.line.fill.background()
    tf = shp.text_frame
    tf.word_wrap = False
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    run = p.add_run()
    run.text = text
    run.font.name = FONT_BODY
    run.font.size = Pt(size)
    run.font.bold = True
    run.font.color.rgb = fg_color
    return shp


def add_chrome(slide, section_label: str, title: str, subtitle: str, slide_num: int, total: int = 10) -> None:
    set_bg(slide, C_BONE)
    # Top header bar
    add_text(slide, 0.7, 0.35, 3.5, 0.35, "NyayaSetu  |  न्यायसेतु", size=14, bold=True, color=C_FOREST, font_name=FONT_HEAD)
    add_pill(slide, 9.6, 0.33, 3.03, 0.34, section_label.upper(), bg_color=C_CHARTREUSE, fg_color=C_FOREST, size=10)
    # Divider rule
    add_rect(slide, 0.7, 0.78, 11.93, 0.02, C_FOREST, rounded=False)
    # Slide Title & Subtitle
    add_text(slide, 0.7, 0.92, 11.9, 0.58, title, size=28, bold=True, color=C_FOREST, font_name=FONT_HEAD)
    add_text(slide, 0.7, 1.50, 11.9, 0.38, subtitle, size=14, bold=False, color=C_MUTED)
    # Footer
    add_rect(slide, 0.7, 6.95, 11.93, 0.015, C_RULE, rounded=False)
    add_text(slide, 0.7, 7.03, 6.0, 0.3, "BharatGen Embeddathon 2026  •  github.com/AbhimanRajCoder/NyayaSetu", size=10, color=C_MUTED)
    add_text(slide, 10.6, 7.03, 2.0, 0.3, f"Slide {slide_num:02d} / {total:02d}", size=10, bold=True, color=C_FOREST, align=PP_ALIGN.RIGHT)


def add_card(
    slide,
    left: float,
    top: float,
    width: float,
    height: float,
    tag: str,
    heading: str,
    body: str,
    bg_color: RGBColor = C_PAPER,
    border_color: RGBColor = C_FOREST,
    tag_bg: RGBColor = C_CHARTREUSE,
    tag_fg: RGBColor = C_FOREST,
    heading_color: RGBColor = C_FOREST,
    body_color: RGBColor = C_MUTED,
    heading_size: int = 17,
    body_size: int = 13,
) -> None:
    add_rect(slide, left, top, width, height, bg_color, border_color=border_color, border_pt=1.2)
    add_pill(slide, left + 0.22, top + 0.20, min(width - 0.44, 2.6), 0.30, tag, bg_color=tag_bg, fg_color=tag_fg, size=9)
    add_text(slide, left + 0.22, top + 0.60, width - 0.44, 0.50, heading, size=heading_size, bold=True, color=heading_color, font_name=FONT_HEAD)
    add_text(slide, left + 0.22, top + 1.12, width - 0.44, height - 1.28, body, size=body_size, color=body_color)


def build() -> None:
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    # =========================================================================
    # SLIDE 1: TITLE PAGE
    # =========================================================================
    s1 = prs.slides.add_slide(blank)
    set_bg(s1, C_FOREST)
    add_pill(s1, 0.85, 0.75, 3.3, 0.42, "BHARATGEN EMBEDDATHON 2026", bg_color=C_CHARTREUSE, fg_color=C_FOREST, size=11)
    add_text(s1, 0.85, 1.55, 11.6, 0.9, "NyayaSetu  ·  न्यायसेतु", size=48, bold=True, color=C_PAPER, font_name=FONT_HEAD)
    add_text(
        s1,
        0.85,
        2.55,
        11.2,
        1.15,
        "One Semantic Embedding Model. Verified Indian Law in Seconds.",
        size=30,
        bold=False,
        color=C_CHARTREUSE,
        font_name=FONT_HEAD,
    )
    add_text(
        s1,
        0.85,
        3.85,
        10.6,
        0.95,
        "A multilingual Indian legal information, safety-gate, and action-sheet platform powered solely by BharatGen Param 2 Embedding (2048-dim) — zero LLMs, zero hallucination.",
        size=17,
        color=C_TEAL_TEXT,
    )
    # 4 Key Metric Tiles on Title Slide
    metrics = [
        ("1 Model", "param2-embedding only"),
        ("22 Languages", "+ Hinglish native input"),
        ("90 Cards + 23 Acts", "2,766 unique sections"),
        ("90.9% / 100%", "Unseen Rank-1 / OOS refusal"),
    ]
    for i, (m_val, m_lbl) in enumerate(metrics):
        x = 0.85 + i * 2.95
        add_rect(s1, x, 5.25, 2.75, 1.25, RGBColor(0x0A, 0x33, 0x33), border_color=C_CHARTREUSE, border_pt=1.0)
        add_text(s1, x + 0.18, 5.38, 2.4, 0.5, m_val, size=22, bold=True, color=C_CHARTREUSE, font_name=FONT_HEAD)
        add_text(s1, x + 0.18, 5.90, 2.4, 0.45, m_lbl, size=12, color=C_PAPER)
    add_text(s1, 0.85, 6.85, 11.6, 0.35, "GitHub: github.com/AbhimanRajCoder/NyayaSetu   •   Team: Abhiman Raj", size=12, color=C_TEAL_TEXT)

    # =========================================================================
    # SLIDE 2: THE PROBLEM
    # =========================================================================
    s2 = prs.slides.add_slide(blank)
    add_chrome(
        s2,
        "01 · The Problem",
        "The Problem: Everyday Legal Distress vs. Complex Indian Law",
        "Citizens describe real emergencies in everyday regional language — not in statutory Act and section numbers.",
        2,
    )
    add_card(
        s2, 0.7, 2.1, 5.8, 2.25,
        "LANGUAGE BARRIER",
        "22 Scheduled Languages + Hinglish",
        "Over 90% of citizens cannot phrase problems in legal English. Simple keyword search fails completely across scripts (9.1% Top-3 recall across 22 languages).",
        bg_color=C_PAPER, tag_bg=C_MINT,
    )
    add_card(
        s2, 6.83, 2.1, 5.8, 2.25,
        "2024–2025 REFORMS",
        "Repealed Laws Trap (IPC / Labour Acts)",
        "IPC→BNS, CrPC→BNSS (2024) and legacy Labour Acts→2020 Codes (w.e.f. 21-11-2025). Outdated blogs and AI chatbots still cite repealed 1936–1972 Acts.",
        bg_color=C_BUTTER, tag_bg=C_FOREST, tag_fg=C_CHARTREUSE, body_color=C_INK,
    )
    add_card(
        s2, 0.7, 4.55, 5.8, 2.20,
        "CHATBOT HALLUCINATION",
        "Why Generic LLMs Fail in Law",
        "Generative chatbots invent plausible-sounding section numbers, omit statutory deadlines, and leak state-specific rent rules into wrong jurisdictions.",
        bg_color=C_LAVENDER, tag_bg=C_FOREST, tag_fg=C_PAPER, body_color=C_INK,
    )
    add_card(
        s2, 6.83, 4.55, 5.8, 2.20,
        "URGENT EMERGENCIES",
        "Golden-Hour Cyber & Physical Danger",
        "In UPI fraud or fake CBI 'digital arrest' scams, waiting through generic search delays dialing 1930 (Cyber Freeze) or 112/181/1098.",
        bg_color=C_CRIMSON_BG, border_color=C_CRIMSON_INK, tag_bg=C_CRIMSON_INK, tag_fg=C_PAPER, heading_color=C_CRIMSON_INK, body_color=C_CRIMSON_INK,
    )

    # =========================================================================
    # SLIDE 3: OUR SOLUTION
    # =========================================================================
    s3 = prs.slides.add_slide(blank)
    add_chrome(
        s3,
        "02 · Our Solution",
        "Our Solution: Single-Model Deterministic Legal Routing",
        "NyayaSetu pairs BharatGen Param 2 Embedding with 100% deterministic legal rules — zero LLMs, zero translation APIs.",
        3,
    )
    steps = [
        (
            "STEP 1 · INPUT & SAFETY GATE",
            "22 Languages + Safety First",
            "Deterministic Unicode script detection identifies all 22 languages.\n\nBefore any search runs, Safety Gates trigger 112, 181, 1098, or 1930 on danger, and Old-Law Guard flags repealed IPC/CrPC/Labour Acts.",
            C_FOREST, C_CHARTREUSE, C_FOREST, C_PAPER, C_TEAL_TEXT,
        ),
        (
            "STEP 2 · PARAM 2 HYBRID RETRIEVAL",
            "90 Cards + 23 Active Acts",
            "A single call to param2-embedding (2048-dim) scores 1,440 everyday situations (0.7 weight) + 90 summaries (0.3 weight).\n\nDomain-filtered Layer 2 verifies matches across 3,627 statutory chunks (2,766 unique active sections).",
            C_CHARTREUSE, C_FOREST, C_CHARTREUSE, C_FOREST, C_INK,
        ),
        (
            "STEP 3 · VERIFIED ACTION OUTPUT",
            "Action Sheet & Draft Notice",
            "Queries below T=0.59 honestly refuse and route to NALSA 15100.\n\nIn-scope matches render in reviewed EN/HI with evidence checklists, statutory deadlines, official portal links, and copyable legal notices.",
            C_PAPER, C_MEADOW, C_FOREST, C_FOREST, C_MUTED,
        ),
    ]
    for i, (tag, hd, bd, bg, tbg, tfg, hcol, bcol) in enumerate(steps):
        add_card(s3, 0.7 + i * 4.05, 2.15, 3.83, 4.55, tag, hd, bd, bg_color=bg, tag_bg=tbg, tag_fg=tfg, heading_color=hcol, body_color=bcol)

    # =========================================================================
    # SLIDE 4: USP (UNIQUE SELLING PROPOSITIONS)
    # =========================================================================
    s4 = prs.slides.add_slide(blank)
    add_chrome(
        s4,
        "03 · USP",
        "Our USP: Why NyayaSetu Stands Apart",
        "Built specifically to solve hackathon constraints and real-world Indian legal edge cases without generative risk.",
        4,
    )
    usps = [
        ("USP 1 · SINGLE MODEL", "Zero Hallucination by Design", "Uses only param2-embedding (max 1 AI call/query). Every legal right, section, and notice comes from human-verified data — never LLM guesswork.", C_CHARTREUSE, C_FOREST, C_INK),
        ("USP 2 · ALL 22 LANGUAGES", "22 Scripts In → Reviewed EN/HI Out", "Native cross-script retrieval (95.5% Rank-1) with zero translation APIs, while outputs stay strictly in reviewed English or Hindi for legal accuracy.", C_MINT, C_FOREST, C_INK),
        ("USP 3 · SAFETY & HONESTY", "Pre-Search Safety Gate + Refusal", "112 / 181 / 1098 / 1930 fire before search. Out-of-scope queries (tax, visas, recipes) refuse 100% cleanly with NALSA 15100 handoff.", C_MEADOW, C_FOREST, C_INK),
        ("USP 4 · LEGAL PRECISION", "State Isolation + 2025 Crosswalk", "Strict jurisdiction filtering (0 state leaks for Maharashtra Rent Act) plus deterministic IPC→BNS and old Labour Acts→2020 Codes mapping.", C_LAVENDER, C_FOREST, C_INK),
        ("USP 5 · ACTIONABLE UX", "Ready-to-Use Action Sheets", "Not a list of PDFs — delivers evidence checklists, limitation deadlines, official portal links (Samadhan, e-Daakhil), and bilingual notices.", C_PAPER, C_FOREST, C_MUTED),
        ("USP 6 · PRIVACY FIRST", "Zero Query Logs Stored", "User query text is never persisted to disk, logs, or databases. Safe for sensitive domestic, workplace, and police matters.", C_FOREST, C_CHARTREUSE, C_TEAL_TEXT),
    ]
    for idx, (tag, hd, bd, bg, hcol, bcol) in enumerate(usps):
        col = idx % 3
        row = idx // 3
        tbg = C_FOREST if bg == C_CHARTREUSE else (C_CHARTREUSE if bg == C_FOREST else C_CHARTREUSE)
        tfg = C_CHARTREUSE if tbg == C_FOREST else C_FOREST
        add_card(s4, 0.7 + col * 4.05, 2.10 + row * 2.38, 3.83, 2.20, tag, hd, bd, bg_color=bg, tag_bg=tbg, tag_fg=tfg, heading_color=hcol, body_color=bcol, heading_size=16, body_size=12)

    # =========================================================================
    # SLIDE 5: REAL-WORLD USE CASES
    # =========================================================================
    s5 = prs.slides.add_slide(blank)
    add_chrome(
        s5,
        "04 · Use Cases",
        "Real-World Use Cases Across India",
        "Four everyday citizen scenarios showing cross-script retrieval, Old-Law Guard, Golden-Hour safety, and state isolation.",
        5,
    )
    use_cases = [
        (
            "USE CASE 1 · HINGLISH WAGES",
            "Unpaid Salary (2 Months)",
            "Query: \"Boss pichle 2 mahine se tankhwah rok kar baithe hain\"\n\nOutput: Matches Code on Wages, 2019 Sec 17(1). Old-Law Guard warns 1936 Act was replaced. Generates Samadhan portal link + EN/HI demand notice.",
            C_PAPER, C_CHARTREUSE, C_FOREST, C_INK,
        ),
        (
            "USE CASE 2 · NATIVE TAMIL",
            "Defective Phone & Refund Refused",
            "Query: \"ஆன்லைனில் வாங்கிய போன் உடைந்து வந்தது, பணம் தர மறுக்கிறார்கள்.\"\n\nOutput: Script detector identifies Tamil → Param 2 scores 0.7633 on Consumer Protection Act, 2019 (Keyword baseline: 0.0). Opens e-Daakhil checklist.",
            C_MINT, C_FOREST, C_CHARTREUSE, C_INK,
        ),
        (
            "USE CASE 3 · CYBER EMERGENCY",
            "Fake CBI 'Digital Arrest' Scam",
            "Query: \"Fake CBI officer on Skype video call claiming digital arrest\"\n\nOutput: Safety Gate fires immediately with 1930 Cyber Helpline, clarifies 'digital arrest' does not exist in Indian law, and drafts an urgent bank freeze notice.",
            C_CRIMSON_BG, C_CRIMSON_INK, C_PAPER, C_CRIMSON_INK,
        ),
        (
            "USE CASE 4 · STATE ISOLATION",
            "Maharashtra Rent vs Delhi / KA",
            "Query: Landlord harassment / eviction threat with State = DL or KA vs MH.\n\nOutput: Maharashtra Rent Control Act cards remain strictly isolated to MH queries (0 state leaks), preventing wrong-state legal advice.",
            C_BUTTER, C_FOREST, C_CHARTREUSE, C_INK,
        ),
    ]
    for idx, (tag, hd, bd, bg, tbg, tfg, bcol) in enumerate(use_cases):
        col = idx % 2
        row = idx // 2
        hcol = C_CRIMSON_INK if bg == C_CRIMSON_BG else C_FOREST
        bc = C_CRIMSON_INK if bg == C_CRIMSON_BG else C_FOREST
        add_card(s5, 0.7 + col * 6.1, 2.10 + row * 2.38, 5.83, 2.22, tag, hd, bd, bg_color=bg, border_color=bc, tag_bg=tbg, tag_fg=tfg, heading_color=hcol, body_color=bcol, heading_size=17, body_size=12)

    # =========================================================================
    # SLIDE 6: SYSTEM ARCHITECTURE
    # =========================================================================
    s6 = prs.slides.add_slide(blank)
    add_chrome(
        s6,
        "05 · Architecture",
        "System Architecture: FastAPI + NumPy Vector Store + Next.js",
        "Lightweight, sub-second, deterministic pipeline running cleanly on CPU with a single BharatGen embedding endpoint.",
        6,
    )
    # 5 horizontal pipeline boxes
    pipe = [
        ("1. INPUT", "Next.js UI\n22 Languages\n+ State Filter", C_PAPER),
        ("2. PRE-GATE", "Safety Gate\n112/181/1930\nOld-Law Guard", C_CRIMSON_BG),
        ("3. EMBED", "Param 2 API\n2048-dim\n(1 Call Max)", C_CHARTREUSE),
        ("4. RETRIEVE", "90 Cards (L1)\n23 Acts (L2)\nT=0.59 Cutoff", C_MINT),
        ("5. ACTION", "Clarify Chips\nChecklists\nEN/HI Notice", C_MEADOW),
    ]
    for i, (ptag, pbody, pbg) in enumerate(pipe):
        x = 0.7 + i * 2.42
        add_rect(s6, x, 2.25, 2.22, 2.15, pbg, border_color=C_FOREST, border_pt=1.2)
        add_text(s6, x + 0.14, 2.40, 1.94, 0.35, ptag, size=12, bold=True, color=C_FOREST)
        add_text(s6, x + 0.14, 2.82, 1.94, 1.45, pbody, size=14, bold=True, color=C_INK, font_name=FONT_HEAD)

    add_card(
        s6, 0.7, 4.75, 5.8, 1.95,
        "FASTAPI BACKEND",
        "Precomputed NumPy Vector Index",
        "In-memory cosine similarity over L2-normalized float32 embeddings (data/embeddings.npz + statutes.npz). Zero external vector DB overhead.",
        bg_color=C_PAPER, body_size=13,
    )
    add_card(
        s6, 6.83, 4.75, 5.8, 1.95,
        "NEXT.JS SAAS FRONTEND",
        "5 Dedicated Workspace Routes",
        "/dashboard (Live Router), /dashboard/domains (90 Cards), /dashboard/crosswalk (IPC→BNS), /dashboard/helplines, /dashboard/benchmarks.",
        bg_color=C_FOREST, tag_bg=C_CHARTREUSE, heading_color=C_PAPER, body_color=C_TEAL_TEXT, body_size=13,
    )

    # =========================================================================
    # SLIDE 7: PRODUCT WORKSPACES & ACTION SHEETS
    # =========================================================================
    s7 = prs.slides.add_slide(blank)
    add_chrome(
        s7,
        "06 · Product Demo",
        "Dedicated SaaS Workspaces for Citizens & Legal-Aid Volunteers",
        "Every route is uncluttered, task-focused, and backed by verified statutory metadata.",
        7,
    )
    workspaces = [
        ("/dashboard", "Solve a Legal Problem", "Natural-language input in 22 languages + Hinglish, one-tap deterministic clarification chips, Action Sheet, and bilingual EN/HI demand notice.", C_CHARTREUSE),
        ("/dashboard/domains", "9 Legal Domains (90 Cards)", "Browse Wages, Consumer, Cyber, Police/FIR, Tenant, Family, RTI, Banking, and Traffic with strict MH/DL/KA state filtering.", C_MINT),
        ("/dashboard/crosswalk", "2024–2025 Law Crosswalk", "Instant lookup from repealed IPC, CrPC, Evidence Act & 1936–1972 Labour Acts to BNS, BNSS, BSA & 2020 Labour Codes.", C_BUTTER),
        ("/dashboard/helplines & /benchmarks", "Helplines & Transparency", "Verified 112/181/1098/1930/15100 directory plus live reproducible benchmark tables and mandatory AI call disclosure.", C_LAVENDER),
    ]
    for idx, (route, hd, bd, bg) in enumerate(workspaces):
        col = idx % 2
        row = idx // 2
        add_card(s7, 0.7 + col * 6.1, 2.10 + row * 2.38, 5.83, 2.22, route, hd, bd, bg_color=bg, tag_bg=C_FOREST, tag_fg=C_CHARTREUSE, body_color=C_INK, heading_size=18, body_size=13)

    # =========================================================================
    # SLIDE 8: EVALUATION & BENCHMARKS
    # =========================================================================
    s8 = prs.slides.add_slide(blank)
    add_chrome(
        s8,
        "07 · Evaluation",
        "Evaluation: Param 2 Embedding vs. Keyword Baseline",
        "Measured across 3 disjoint benchmark suites with frozen threshold T = 0.59 (no retuning on the unseen test set).",
        8,
    )
    # Table
    rows_data = [
        ["Benchmark Suite", "Keyword Baseline", "Param 2 Embedding", "Key Takeaway"],
        ["25 Unseen Held-Out (Rank-1 · T=0.59)", "90.9%", "90.9% (95.5% Top-3)", "Zero retuning on fresh queries"],
        ["25 Unseen Out-of-Scope Refusal (3 OOS)", "33.3% (1/3)", "100.0% (3/3)", "No false legal advice on OOS"],
        ["All 22 Scheduled Languages", "9.1% Top-3 (2/22)", "95.5% Rank-1 · 100% Top-3", "Cross-script semantic win"],
        ["70 Calibration Set (Acceptable Rank-1)", "74.1% · 0.7989 MRR", "100.0% · 1.0000 MRR", "Perfect calibration ranking"],
        ["70 Calibration OOS Refusal (12 OOS)", "58.3%", "100.0%", "Clean NALSA 15100 handoff"],
        ["State Isolation (MH vs DL/KA)", "0 leaks", "0 leaks", "Strict jurisdiction boundary"],
    ]
    tbl_shape = s8.shapes.add_table(len(rows_data), 4, Inches(0.7), Inches(2.15), Inches(11.93), Inches(4.55))
    tbl = tbl_shape.table
    col_widths = [4.0, 2.3, 2.8, 2.83]
    for ci, w in enumerate(col_widths):
        tbl.columns[ci].width = Inches(w)

    for r_idx, row_vals in enumerate(rows_data):
        for c_idx, val in enumerate(row_vals):
            cell = tbl.cell(r_idx, c_idx)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.fill.solid()
            if r_idx == 0:
                cell.fill.fore_color.rgb = C_FOREST
            elif r_idx in (2, 3):
                cell.fill.fore_color.rgb = C_MEADOW
            else:
                cell.fill.fore_color.rgb = C_PAPER
            p = cell.text_frame.paragraphs[0]
            run = p.add_run()
            run.text = val
            run.font.name = FONT_BODY
            run.font.size = Pt(13 if r_idx > 0 else 12)
            run.font.bold = r_idx == 0 or c_idx == 2
            run.font.color.rgb = C_PAPER if r_idx == 0 else C_FOREST

    # =========================================================================
    # SLIDE 9: MANDATORY MODEL DISCLOSURE & PRIVACY
    # =========================================================================
    s9 = prs.slides.add_slide(blank)
    add_chrome(
        s9,
        "08 · Disclosure & Privacy",
        "Mandatory Model Call Disclosure & Privacy by Design",
        "Every call to BharatGen Param 2 Embedding is explicitly documented; zero hidden AI models or query logs exist.",
        9,
    )
    add_card(
        s9, 0.7, 2.15, 3.83, 4.45,
        "OFFLINE INDEXING",
        "Precomputed Embeddings",
        "• 90 Legal Cards: 1,440 situations + 90 passages + 6 demo examples.\n\n• 23 Active Acts: 3,627 statutory chunks across 2,766 unique sections.\n\nEmbedded once via param2-embedding (2048-dim).",
        bg_color=C_PAPER, body_size=13,
    )
    add_card(
        s9, 4.75, 2.15, 3.83, 4.45,
        "RUNTIME SEARCH",
        "At Most 1 Call / Query",
        "• Live custom query: 1 call to param2-embedding.\n\n• Precomputed demo chips, one-tap clarification, and Action Sheets: 0 AI calls.\n\n• Evaluation: 70 calibration + 25 unseen + 22 language queries.",
        bg_color=C_MINT, body_color=C_INK, body_size=13,
    )
    add_card(
        s9, 8.80, 2.15, 3.83, 4.45,
        "CITIZEN PRIVACY",
        "0 Query Logs Stored",
        "• Raw user query text is never logged to stdout, files, or databases.\n\n• Only anonymous card-ID helpfulness counts are optionally saved.\n\n• Safe for sensitive legal emergencies.",
        bg_color=C_FOREST, tag_bg=C_CHARTREUSE, heading_color=C_CHARTREUSE, body_color=C_TEAL_TEXT, body_size=13,
    )

    # =========================================================================
    # SLIDE 10: FUTURE ROADMAP & THANK YOU
    # =========================================================================
    s10 = prs.slides.add_slide(blank)
    set_bg(s10, C_FOREST)
    add_pill(s10, 0.85, 0.75, 2.8, 0.40, "FUTURE ROADMAP & Q&A", bg_color=C_CHARTREUSE, fg_color=C_FOREST, size=11)
    add_text(s10, 0.85, 1.45, 11.6, 0.8, "Where NyayaSetu Goes Next", size=40, bold=True, color=C_PAPER, font_name=FONT_HEAD)
    roadmap = [
        ("PHASE 1 · ALL 28 STATES", "State-Specific Acts Expansion", "Add state-isolated Rent, Municipal, and Revenue modules for all 28 States & 8 UTs.", C_CHARTREUSE, C_FOREST, C_INK),
        ("PHASE 2 · VOICE ACCESS", "Regional Voice-to-Query", "Enable spoken queries in rural legal-aid clinics and CSCs for citizens who cannot type.", C_MEADOW, C_FOREST, C_INK),
        ("PHASE 3 · LEGAL AID", "NALSA & DLSA Integration", "Direct case-handoff packets for District Legal Services Authorities (15100) and law-school clinics.", C_MINT, C_FOREST, C_INK),
    ]
    for i, (rtag, rhd, rbd, rbg, rh, rb) in enumerate(roadmap):
        add_card(s10, 0.85 + i * 3.95, 2.55, 3.72, 2.65, rtag, rhd, rbd, bg_color=rbg, tag_bg=C_FOREST, tag_fg=C_CHARTREUSE, heading_color=rh, body_color=rb, heading_size=17, body_size=13)

    add_rect(s10, 0.85, 5.55, 11.63, 1.15, RGBColor(0x0A, 0x33, 0x33), border_color=C_CHARTREUSE, border_pt=1.2)
    add_text(s10, 1.1, 5.72, 11.1, 0.4, "Thank You!  —  NyayaSetu (न्यायसेतु)", size=22, bold=True, color=C_CHARTREUSE, font_name=FONT_HEAD)
    add_text(s10, 1.1, 6.18, 11.1, 0.35, "GitHub Repo: github.com/AbhimanRajCoder/NyayaSetu   •   Evaluation: evaluation/README.md   •   Demo Video: nyayasetu_saas_demo_final.mp4", size=13, color=C_PAPER)

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(OUT_PATH))
    print(f"Saved {OUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    build()
