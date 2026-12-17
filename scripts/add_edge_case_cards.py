"""Add 36 detailed edge-case Legal Cards (4 per domain -> 90 total cards) to data/domains/.

Idempotent: skips any card_id already present in its target domain file.
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOMAINS_DIR = ROOT / "data" / "domains"


def make_card(
    *,
    card_id: str,
    category: str,
    jurisdiction: str,
    title_en: str,
    title_hi: str,
    sit_en: list[str],
    sit_hi: list[str],
    act: str,
    section: str,
    passage: str,
    url: str,
    plain_en: str,
    plain_hi: str,
    limits_en: str,
    limits_hi: str,
    replaced: bool = False,
    replaces: str | None = None,
    effective_from: str | None = None,
    status_note_en: str | None = None,
    status_note_hi: str | None = None,
    ev_en: list[str],
    ev_hi: list[str],
    steps_en: list[str],
    steps_hi: list[str],
    auth_en: str,
    auth_hi: str,
    helpline: str,
    helpline_hi: str | None = None,
    auth_url: str,
    time_years: float | None = None,
    time_days: int | None = None,
    time_note_en: str | None = None,
    time_note_hi: str | None = None,
    chips: list[str],
    notice_en: str,
    notice_hi: str,
) -> dict:
    status: dict = {
        "is_replaced_law_alert": replaced,
        "replaces": replaces,
        "effective_from": effective_from,
        "checked_on": "2026-12-17",
        "reviewed_by": "NyayaSetu Team",
    }
    if status_note_en and status_note_hi:
        status["note"] = {"en": status_note_en, "hi": status_note_hi}
    card: dict = {
        "id": card_id,
        "category": category,
        "jurisdiction": jurisdiction,
        "title": {"en": title_en, "hi": title_hi},
        "situations": {"en": sit_en, "hi": sit_hi},
        "source": {"act": act, "section": section, "passage": passage, "url": url},
        "plain": {"en": plain_en, "hi": plain_hi},
        "limits": {"en": limits_en, "hi": limits_hi},
        "status": status,
        "evidence": {"en": ev_en, "hi": ev_hi},
        "steps": {"en": steps_en, "hi": steps_hi},
        "where_to_go": {
            "en": {"authority": auth_en, "helpline": helpline, "url": auth_url},
            "hi": {"authority": auth_hi, "helpline": helpline_hi or helpline, "url": auth_url},
        },
        "clarify_chips": chips,
        "notice_template": {"en": notice_en, "hi": notice_hi},
    }
    if time_years is not None:
        card["time_limit_years"] = time_years
    if time_days is not None:
        card["time_limit_days"] = time_days
    if time_note_en and time_note_hi:
        card["time_limit_note"] = {"en": time_note_en, "hi": time_note_hi}
    return card


NEW_CARDS_BY_FILE: dict[str, list[dict]] = {
    "01_wages.json": [
        make_card(
            card_id="wage-pf-epf-non-deposit",
            category="wages",
            jurisdiction="IN",
            title_en="PF Deducted From Salary But Not Deposited in EPFO",
            title_hi="सैलरी से PF कटने के बाद भी EPFO खाते में जमा न होना",
            sit_en=[
                "Company is deducting PF on my payslip every month but EPFO passbook shows zero deposit",
                "Employer has not deposited my provident fund contribution for several months",
                "HR is refusing to share my UAN or blocking my PF withdrawal KYC approval",
                "Boss deducted EPF from salary without paying it to EPFO",
                "My EPF passbook has missing employer contributions for a year",
                "Former company is not approving my PF transfer or exit date on UAN portal",
                "Employer refuses to link Aadhaar or update date of exit in EPFO",
                "PF money cut from salary slip is missing from my passbook",
            ],
            sit_hi=[
                "मेरी सैलरी स्लिप से हर महीने पीएफ कटता है लेकिन EPFO पासबुक में पैसा जमा नहीं हुआ",
                "कंपनी ने मेरा प्रॉविडेंट फंड कई महीनों से जमा नहीं किया है",
                "एचआर मेरा यूएएन नंबर नहीं दे रहा और पीएफ निकासी की केवाईसी रोक रखी है",
                "company ne salary se PF kaat liya par EPFO account me jama nahi kiya",
                "employer PF withdrawal aur date of exit approve nahi kar raha hai",
                "नौकरी छोड़ने के बाद कंपनी EPFO में एग्जिट डेट अपडेट नहीं कर रही",
                "पीएफ का पैसा वेतन से कटा पर खाते में नहीं आया",
                "meri PF passbook me pichle 6 mahine ka contribution missing hai",
            ],
            act="Employees' Provident Funds and Miscellaneous Provisions Act, 1952",
            section="Section 14 & Para 38 EPF Scheme",
            passage=(
                "The employer shall, before paying the member his wages in respect of any period, "
                "deduct his contribution from his wages and pay the same together with his own "
                "contribution to the Fund within fifteen days of the close of every month; default "
                "or non-payment after deduction constitutes criminal breach of trust."
            ),
            url="https://www.epfindia.gov.in/",
            plain_en=(
                "Deducting EPF from an employee's wages and failing to deposit it with EPFO within "
                "15 days of month-end is both a statutory default under the EPF Act and criminal "
                "breach of trust under BNS Section 316. You can file an online grievance on EPFiGMS."
            ),
            plain_hi=(
                "वेतन से पीएफ काटकर महीने के अंत के 15 दिनों के भीतर EPFO में जमा न करना EPF "
                "अधिनियम के तहत उल्लंघन और BNS धारा 316 के तहत अमानत में खयानत है। आप EPFiGMS "
                "पोर्टल पर ऑनलाइन शिकायत दर्ज कर सकते हैं।"
            ),
            limits_en=(
                "Applies to establishments covered under the EPF Act (generally 20+ employees or "
                "voluntarily covered). Does not compute exact interest or penal damages."
            ),
            limits_hi=(
                "यह EPF अधिनियम के दायरे में आने वाले संस्थानों पर लागू होता है और सटीक ब्याज या "
                "जुर्माने की गणना नहीं करता।"
            ),
            ev_en=[
                "Monthly payslips showing PF deduction lines",
                "EPFO Member Passbook screenshot showing missing months",
                "UAN number, offer letter, and bank salary credit statements",
                "Emails sent to HR requesting UAN, KYC, or date-of-exit approval",
            ],
            ev_hi=[
                "मासिक सैलरी स्लिप जिसमें पीएफ कटौती दिख रही हो",
                "EPFO मेंबर पासबुक का स्क्रीनशॉट जिसमें बकाया महीने दिखें",
                "UAN नंबर, अपॉइंटमेंट लेटर और बैंक स्टेटमेंट",
                "एचआर को केवाईसी या एग्जिट डेट अपडेट के लिए भेजे गए ईमेल",
            ],
            steps_en=[
                "Download your EPF Member Passbook from passbook.epfindia.gov.in to confirm missing months.",
                "Lodge a complaint on EPFiGMS (epfigms.gov.in) attaching payslips and passbook proof.",
                "If employer deducted PF without depositing, escalate to the Regional PF Commissioner (Section 7A inquiry) or file a police complaint.",
            ],
            steps_hi=[
                "passbook.epfindia.gov.in से अपनी EPF पासबुक डाउनलोड करके बकाया महीने जांचें।",
                "epfigms.gov.in (EPFiGMS) पर सैलरी स्लिप और पासबुक के साथ ऑनलाइन शिकायत दर्ज करें।",
                "पीएफ काटकर जमा न करने पर क्षेत्रीय भविष्य निधि आयुक्त (RPFC) या पुलिस में शिकायत करें।",
            ],
            auth_en="Employees' Provident Fund Organisation (EPFiGMS) / Regional PF Commissioner",
            auth_hi="कर्मचारी भविष्य निधि संगठन (EPFiGMS) / क्षेत्रीय पीएफ आयुक्त",
            helpline="1800-118-005 / 15100",
            auth_url="https://epfigms.gov.in/",
            time_years=3.0,
            chips=["still_employed", "left_or_removed"],
            notice_en=(
                "Subject: Demand for Deposit of Deducted EPF Contributions / UAN Exit Update\n\n"
                "To [Employer / HR Name],\n\n"
                "My monthly EPF contributions were deducted from my wages for [Month(s) & Year] under UAN [UAN Number], "
                "but the same have not been credited to my EPFO Member Passbook within the statutory 15-day period. "
                "Kindly deposit the pending dues / update my KYC or exit date within 7 days, failing which I will file "
                "a formal complaint on EPFiGMS and before the Regional PF Commissioner.\n\n"
                "Sincerely,\n[Your Name]\n[Phone / Date]"
            ),
            notice_hi=(
                "विषय: वेतन से काटे गए EPF अंशदान को जमा करने / UAN अपडेट करने की मांग\n\n"
                "सेवा में [नियोक्ता / एचआर का नाम],\n\n"
                "मेरे UAN [UAN नंबर] के अंतर्गत [महीना व वर्ष] की सैलरी से पीएफ काटा गया, लेकिन अभी तक EPFO "
                "पासबुक में जमा नहीं हुआ है। कृपया 7 दिनों के भीतर बकाया राशि जमा करें / एग्जिट डेट अपडेट करें, "
                "अन्यथा मैं EPFiGMS और क्षेत्रीय पीएफ आयुक्त के समक्ष शिकायत दर्ज करूंगा।\n\n"
                "भवदीय,\n[आपका नाम]\n[मोबाइल / दिनांक]"
            ),
        ),
        make_card(
            card_id="wage-gratuity-denial",
            category="wages",
            jurisdiction="IN",
            title_en="Gratuity Denied After 5 Years (or 4 Years 240 Days) Service",
            title_hi="5 वर्ष (या 4 वर्ष 240 दिन) सेवा के बाद ग्रेच्युटी न मिलना",
            sit_en=[
                "Company is refusing to pay gratuity after I worked there for over 5 years",
                "I worked 4 years and 8 months and employer says I am not eligible for gratuity",
                "Employer has not paid my gratuity within 30 days of resignation",
                "HR says resignation disqualifies me from gratuity payout",
                "Company did not pay gratuity on retirement or resignation after 6 years",
                "Employer is delaying gratuity payment for months after leaving job",
                "Boss claims only terminated staff get gratuity, not people who resign",
                "Gratuity amount calculated by employer is far lower than statutory formula",
            ],
            sit_hi=[
                "मैंने कंपनी में 5 साल से ज्यादा काम किया फिर भी ग्रेच्युटी देने से मना कर रहे हैं",
                "मेरी नौकरी को 4 साल 8 महीने हुए हैं और कंपनी ग्रेच्युटी नहीं दे रही",
                "इस्तीफा देने के 30 दिन बाद भी कंपनी ने ग्रेच्युटी का भुगतान नहीं किया",
                "5 saal kaam karne ke baad bhi company gratuity nahi de rahi hai",
                "HR bol raha hai resignation par gratuity nahi milti",
                "रिटायरमेंट या नौकरी छोड़ने के महीनों बाद भी ग्रेच्युटी अटका रखी है",
                "कंपनी ने ग्रेच्युटी का हिसाब बहुत कम लगाया है",
                "4 years 240 days service poori hone par bhi gratuity refuse kar rahe hain",
            ],
            act="Payment of Gratuity Act, 1972",
            section="Sections 4 & 7",
            passage=(
                "Gratuity shall be payable to an employee on the termination of his employment after "
                "he has rendered continuous service for not less than five years, on superannuation, "
                "retirement or resignation. The employer shall arrange to pay the amount of gratuity "
                "within thirty days from the date it becomes payable."
            ),
            url="https://www.indiacode.nic.in/",
            plain_en=(
                "If your establishment had 10 or more employees and you completed 5 years of continuous "
                "service (courts also treat 4 years + 240 days in the 5th year as continuous service under "
                "Section 2A), gratuity is payable even on resignation within 30 days, with interest on delay."
            ),
            plain_hi=(
                "यदि संस्थान में 10 या अधिक कर्मचारी रहे हैं और आपने 5 वर्ष की निरंतर सेवा पूरी की है "
                "(धारा 2A के तहत 5वें वर्ष में 240 दिन पूरे होने पर भी पात्रता मानी जाती है), तो इस्तीफे पर भी "
                "30 दिनों के भीतर ग्रेच्युटी मिलनी चाहिए, अन्यथा ब्याज सहित भुगतान देय होता है।"
            ),
            limits_en=(
                "Applies to establishments with 10+ employees; forfeiture is restricted to specific "
                "misconduct cases under Section 4(6). Does not compute exact last-drawn wage formula."
            ),
            limits_hi=(
                "यह 10 या अधिक कर्मचारियों वाले संस्थानों पर लागू होता है और सटीक राशि की गणना नहीं करता।"
            ),
            ev_en=[
                "Appointment letter and relieving/experience letter showing joining and exit dates",
                "Last 3 months' payslips showing Basic + Dearness Allowance",
                "Form I (written application for gratuity) with email or post proof",
                "Resignation acceptance and 30-day non-payment bank statement",
            ],
            ev_hi=[
                "जॉइनिंग और रिलीविंग लेटर जिसमें कार्यकाल की तारीखें हों",
                "अंतिम 3 महीनों की सैलरी स्लिप (Basic + DA)",
                "ग्रेच्युटी आवेदन (Form I) और भेजने का ईमेल/डाक प्रमाण",
                "इस्तीफा स्वीकृति और भुगतान न होने का बैंक स्टेटमेंट",
            ],
            steps_en=[
                "Submit Form I in writing to your employer by email and registered post within 30 days of exit.",
                "Wait 30 days; if unpaid or disputed, apply in Form N before the Controlling Authority (Assistant Labour Commissioner).",
                "Claim simple interest on delayed gratuity under Section 7(3A).",
            ],
            steps_hi=[
                "नौकरी छोड़ने के बाद लिखित रूप में (Form I) नियोक्ता को ईमेल/पंजीकृत डाक से ग्रेच्युटी मांग भेजें।",
                "30 दिन में भुगतान न होने पर नियंत्रक प्राधिकारी (सहायक श्रम आयुक्त) के समक्ष Form N दायर करें।",
                "धारा 7(3A) के अंतर्गत देरी पर ब्याज की मांग भी करें।",
            ],
            auth_en="Controlling Authority under Payment of Gratuity Act (Assistant Labour Commissioner) / Samadhan",
            auth_hi="नियंत्रक प्राधिकारी (सहायक श्रम आयुक्त) / समाधान पोर्टल",
            helpline="15100 (NALSA Free Legal Aid)",
            auth_url="https://samadhan.labour.gov.in/",
            time_years=1.0,
            time_note_en="Apply in Form I within 30 days; Form N claim before Controlling Authority ordinarily within 90 days of dispute (delay condonable).",
            time_note_hi="30 दिनों में Form I भेजें और विवाद पर 90 दिनों के भीतर Form N दायर करें।",
            chips=["left_or_removed", "still_employed"],
            notice_en=(
                "Subject: Application (Form I Notice) for Payment of Gratuity under Section 7, Payment of Gratuity Act, 1972\n\n"
                "To [Employer / HR Name],\n\n"
                "I, [Your Name], joined on [Joining Date] and separated on [Exit Date] after completing [Years] years of continuous service. "
                "My last drawn Basic + DA was INR [Amount]. Kindly arrange payment of my statutory gratuity within 30 days along with "
                "applicable interest for any delay under Section 7(3A).\n\n"
                "Sincerely,\n[Your Name]\n[Phone / Date]"
            ),
            notice_hi=(
                "विषय: ग्रेच्युटी भुगतान अधिनियम, 1972 की धारा 7 के तहत ग्रेच्युटी भुगतान की मांग\n\n"
                "सेवा में [नियोक्ता / एचआर का नाम],\n\n"
                "मैं [आपका नाम], दिनांक [जॉइनिंग तारीख] से [छोड़ने की तारीख] तक निरंतर सेवा में रहा/रही हूं। "
                "मेरा अंतिम Basic + DA रुपये [राशि] था। कृपया 30 दिनों के भीतर मेरी वैधानिक ग्रेच्युटी का भुगतान करें।\n\n"
                "भवदीय,\n[आपका नाम]\n[मोबाइल / दिनांक]"
            ),
        ),
        make_card(
            card_id="wage-maternity-benefit-termination",
            category="wages",
            jurisdiction="IN",
            title_en="Fired While Pregnant or Denied 26-Week Paid Maternity Leave",
            title_hi="गर्भावस्था के दौरान नौकरी से निकालना या 26 सप्ताह का मातृत्व अवकाश रोकना",
            sit_en=[
                "Company fired me as soon as I informed HR about my pregnancy",
                "Employer is forcing me to resign instead of giving paid maternity leave",
                "HR says my firm only gives 12 weeks unpaid leave instead of 26 weeks paid maternity leave",
                "Boss terminated my contract during maternity leave period",
                "Employer refused maternity benefit salary and medical bonus",
                "Company demoted or cut my salary after I applied for maternity leave",
                "HR claims probation employees cannot get maternity leave",
                "Pregnant woman dismissed after submitting medical certificate",
            ],
            sit_hi=[
                "प्रेग्नेंसी की जानकारी देने पर कंपनी ने मुझे नौकरी से निकाल दिया",
                "एचआर पेड मैटरनिटी लीव देने के बजाय इस्तीफा देने का दबाव बना रहा है",
                "कंपनी 26 हफ्ते के पेड मातृत्व अवकाश से मना कर रही है",
                "pregnancy batane par company ne mujhe fire kar diya",
                "maternity leave ke dauran HR ne salary rok di ya terminate kar diya",
                "मातृत्व अवकाश मांगने पर मेरा वेतन काट दिया या पद घटा दिया",
                "प्रसूति अवकाश के दौरान महिला कर्मचारी को नौकरी से हटाना",
                "company 26 week paid maternity leave dene se inkaar kar rahi hai",
            ],
            act="Maternity Benefit Act, 1961 (as amended 2017)",
            section="Sections 5 & 12",
            passage=(
                "Every woman who has worked in an establishment for at least eighty days in the twelve months "
                "immediately preceding the expected delivery date is entitled to 26 weeks of paid maternity "
                "benefit; when a woman absents herself in accordance with the Act, it shall be unlawful for her "
                "employer to discharge or dismiss her during or on account of such absence."
            ),
            url="https://www.indiacode.nic.in/",
            plain_en=(
                "Women employees who worked at least 80 days in the preceding 12 months at an eligible "
                "establishment (10+ employees) are entitled to 26 weeks paid maternity leave (12 weeks for "
                "a third or subsequent child). Dismissal or adverse service changes during pregnancy/leave are illegal under Section 12."
            ),
            plain_hi=(
                "पिछले 12 महीनों में कम से कम 80 दिन काम करने वाली महिला कर्मचारी (10+ कर्मचारियों वाले संस्थान में) "
                "26 सप्ताह के सवेतन मातृत्व अवकाश की हकदार हैं। धारा 12 के तहत गर्भावस्था या मातृत्व अवकाश के कारण "
                "नौकरी से निकालना गैरकानूनी है।"
            ),
            limits_en=(
                "Applies to establishments covered under the Maternity Benefit Act (10+ employees) or ESIC-covered "
                "establishments. Does not adjudicate disputed misconduct grounds."
            ),
            limits_hi=(
                "यह 10+ कर्मचारियों वाले संस्थानों या ESIC दायरे में लागू होता है।"
            ),
            ev_en=[
                "Offer letter, appointment proof, and 80+ days attendance or payslips",
                "Doctor's certificate / expected delivery date note submitted to HR",
                "Written maternity leave email and any termination/forced-resignation message",
                "Bank statements showing non-payment of maternity salary",
            ],
            ev_hi=[
                "नियुक्ति पत्र और पिछले 80+ दिनों की हाजिरी या सैलरी स्लिप",
                "डॉक्टर का प्रमाण पत्र / डिलीवरी की संभावित तिथि का नोट",
                "मातृत्व अवकाश का ईमेल और नौकरी से निकालने या दबाव का मैसेज",
                "मातृत्व वेतन न आने का बैंक स्टेटमेंट",
            ],
            steps_en=[
                "Send a formal written notice citing Sections 5 and 12 of the Maternity Benefit Act via email; do not sign a forced resignation.",
                "File a complaint before the Inspector appointed under the Maternity Benefit Act / Labour Commissioner and on SHe-Box or NCW if harassed.",
                "If covered under ESIC, check ESIC maternity benefit claim status at esic.gov.in.",
            ],
            steps_hi=[
                "धारा 5 व 12 का हवाला देते हुए ईमेल से लिखित मांग भेजें और दबाव में इस्तीफा न दें।",
                "श्रम आयुक्त / मातृत्व लाभ निरीक्षक तथा राष्ट्रीय महिला आयोग (NCW) में शिकायत दर्ज करें।",
                "यदि ESIC लागू है, तो esic.gov.in पर मातृत्व लाभ क्लेम जांचें।",
            ],
            auth_en="Labour Commissioner / Maternity Benefit Inspector / NCW (7827170170)",
            auth_hi="श्रम आयुक्त / मातृत्व लाभ निरीक्षक / राष्ट्रीय महिला आयोग (7827170170)",
            helpline="181 / 7827170170 / 15100",
            auth_url="https://samadhan.labour.gov.in/",
            time_years=1.0,
            chips=["still_employed", "left_or_removed"],
            notice_en=(
                "Subject: Unlawful Dismissal / Denial of Paid Maternity Benefit under Sections 5 & 12, Maternity Benefit Act, 1961\n\n"
                "To [Employer / HR Name],\n\n"
                "I have worked for more than 80 days in the preceding 12 months and duly notified the company of my pregnancy/maternity leave. "
                "Under Section 12 of the Maternity Benefit Act, 1961, dismissal or discharge on account of pregnancy or maternity absence is unlawful, "
                "and Section 5 entitles me to 26 weeks of paid maternity benefit. Kindly revoke the termination and release due benefits within 7 days.\n\n"
                "Sincerely,\n[Your Name]\n[Phone / Date]"
            ),
            notice_hi=(
                "विषय: मातृत्व लाभ अधिनियम, 1961 की धारा 5 व 12 के तहत अवैध बर्खास्तगी / सवेतन अवकाश की मांग\n\n"
                "सेवा में [नियोक्ता / एचआर का नाम],\n\n"
                "मैंने पिछले 12 महीनों में 80 से अधिक दिन कार्य किया है और गर्भावस्था की सूचना दी थी। धारा 12 के अनुसार "
                "इस आधार पर नौकरी से निकालना अवैध है और धारा 5 के तहत मुझे 26 सप्ताह का सवेतन मातृत्व अवकाश देय है। "
                "कृपया 7 दिनों में निर्णय वापस लें व भुगतान जारी करें।\n\n"
                "भवदीय,\n[आपका नाम]\n[मोबाइल / दिनांक]"
            ),
        ),
        make_card(
            card_id="wage-wrongful-termination-retrenchment",
            category="wages",
            jurisdiction="IN",
            title_en="Sudden Firing Without Notice Pay or Forced Resignation",
            title_hi="बिना नोटिस वेतन के अचानक नौकरी से निकालना या जबरन इस्तीफा लेना",
            sit_en=[
                "Company fired me overnight without giving 1 month notice or notice pay",
                "HR locked me into a room and forced me to sign a resignation email",
                "Employer terminated me after 2 years without retrenchment compensation",
                "Boss fired me verbally on WhatsApp and refused notice period salary",
                "Company laid off staff without notice pay or written termination letter",
                "HR says if I don't resign today they will ruin my relieving letter",
                "Terminated abruptly without any disciplinary inquiry or notice",
                "Employer removed me in layoff and refuses notice pay compensation",
            ],
            sit_hi=[
                "कंपनी ने बिना एक महीने का नोटिस या नोटिस पे दिए अचानक नौकरी से निकाल दिया",
                "एचआर ने दबाव डालकर जबरन इस्तीफा लिखवा लिया",
                "बिना किसी जांच या कारण के अचानक व्हाट्सएप पर नौकरी से हटा दिया",
                "company ne bina notice pay diye overnight terminate kar diya",
                "HR bol raha hai resign karo warna relieving letter kharab kar denge",
                "लेऑफ में बिना छंटनी मुआवजे और नोटिस सैलरी के बाहर कर दिया",
                "दो साल काम करने के बाद बिना नोटिस वेतन के हटाया गया",
                "forced resignation ke baad company notice pay dene se mana kar rahi hai",
            ],
            act="Industrial Disputes Act, 1947 (Sec 25F) & State Shops & Establishments Acts",
            section="Section 25F / Contract Notice Clause",
            passage=(
                "No workman employed in any industry who has been in continuous service for not less than one year "
                "shall be retrenched by that employer until the workman has been given one month's notice in writing "
                "or wages in lieu of such notice, and retrenchment compensation equivalent to fifteen days' average pay "
                "for every completed year of continuous service."
            ),
            url="https://samadhan.labour.gov.in/",
            plain_en=(
                "Whether you are protected as a 'workman' under Section 25F of the Industrial Disputes Act "
                "(1+ year continuous service -> 1 month notice/pay + 15 days pay per year) or governed by your "
                "State Shops & Establishments Act and appointment contract, sudden firing without contractual/statutory "
                "notice pay or coerced resignation can be challenged before the Labour Commissioner."
            ),
            plain_hi=(
                "यदि आपने 1+ वर्ष निरंतर कार्य किया है (Industrial Disputes Act धारा 25F) या राज्य के Shops & Establishments "
                "कानून के अंतर्गत आते हैं, तो बिना नोटिस अवधि के वेतन या जबरन इस्तीफे के खिलाफ श्रम आयुक्त या "
                "सिविल न्यायालय में दावा किया जा सकता है।"
            ),
            limits_en=(
                "Statutory 'workman' classification depends on actual job duties rather than designation alone; "
                "this tool does not evaluate individual contract clauses or misconduct inquiries."
            ),
            limits_hi=(
                "कर्मचारी श्रेणी ('workman') वास्तविक कार्य की प्रकृति पर निर्भर करती है; यह अनुबंध की जांच नहीं करता।"
            ),
            ev_en=[
                "Offer/appointment letter showing notice period and termination clauses",
                "Emails, WhatsApp messages, or recordings showing coercion or sudden removal",
                "Last 3 payslips, relieving status, and company laptop handover proof",
                "Immediate protest email stating resignation was coerced (if forced to sign)",
            ],
            ev_hi=[
                "नियुक्ति पत्र जिसमें नोटिस अवधि और सेवा शर्तें लिखी हों",
                "जबरन इस्तीफे या अचानक हटाने के ईमेल/व्हाट्सएप सबूत",
                "अंतिम 3 महीनों की सैलरी स्लिप और काम के प्रमाण",
                "यदि दबाव में इस्तीफा लिया गया तो तुरंत भेजा गया विरोध ईमेल",
            ],
            steps_en=[
                "If forced to resign, send an immediate email on the same day stating the resignation was obtained under coercion.",
                "Demand unpaid notice pay, earned leave encashment, and statutory retrenchment/dues in writing.",
                "File a conciliation/industrial dispute or Shops & Establishments claim on samadhan.labour.gov.in or before the Labour Commissioner.",
            ],
            steps_hi=[
                "यदि जबरन इस्तीफा लिया गया है, तो उसी दिन ईमेल भेजकर लिखें कि इस्तीफा दबाव में लिया गया था।",
                "लिखित में बकाया नोटिस वेतन, अर्जित अवकाश और वैधानिक मुआवजे की मांग करें।",
                "samadhan.labour.gov.in या स्थानीय श्रम आयुक्त के समक्ष शिकायत दर्ज करें।",
            ],
            auth_en="Assistant Labour Commissioner / Labour Court / Samadhan Portal",
            auth_hi="सहायक श्रम आयुक्त / श्रम न्यायालय / समाधान पोर्टल",
            helpline="15100 (NALSA Free Legal Aid)",
            auth_url="https://samadhan.labour.gov.in/",
            time_years=3.0,
            chips=["left_or_removed", "still_employed"],
            notice_en=(
                "Subject: Protest Against Unlawful Termination / Claim for Notice Pay and Statutory Compensation\n\n"
                "To [Employer / HR Name],\n\n"
                "My services were abruptly terminated on [Date] without the mandatory notice / notice pay and without following due procedure "
                "[or: my resignation dated [Date] was obtained under coercion]. Kindly release my notice pay of INR [Amount], pending wages, "
                "and relieving letter within 7 days, failing which I will initiate proceedings before the Labour Commissioner.\n\n"
                "Sincerely,\n[Your Name]\n[Phone / Date]"
            ),
            notice_hi=(
                "विषय: अवैध बर्खास्तगी का विरोध व नोटिस वेतन / मुआवजे की मांग\n\n"
                "सेवा में [नियोक्ता / एचआर का नाम],\n\n"
                "दिनांक [तारीख] को बिना अनिवार्य नोटिस वेतन या वैधानिक प्रक्रिया के मेरी सेवाएं समाप्त कर दी गईं "
                "[अथवा दबाव में इस्तीफा लिया गया]। कृपया 7 दिनों के भीतर नोटिस वेतन रुपये [राशि] व सभी बकाया राशि जारी करें।\n\n"
                "भवदीय,\n[आपका नाम]\n[मोबाइल / दिनांक]"
            ),
        ),
    ],
    "02_consumer.json": [
        make_card(
            card_id="consumer-airline-flight-delay-refund",
            category="consumer",
            jurisdiction="IN",
            title_en="Airline Cancelled Flight, Denied Boarding, or Forced Credit Shell",
            title_hi="फ्लाइट रद्द होने, बोर्डिंग रोकने या रिफंड की जगह क्रेडिट वाउचर थोपने पर अधिकार",
            sit_en=[
                "Airline cancelled my flight and refuses full refund, offering only travel voucher",
                "I was denied boarding despite reaching airport on time because flight was overbooked",
                "Airline lost or damaged my checked luggage and is ignoring my claim",
                "Flight delayed by over 6 hours and airline gave no meals or alternate refund",
                "Travel portal and airline blame each other for cancelled ticket refund",
                "Airline refuses refund even though they cancelled the flight themselves",
                "Domestic flight rescheduled without consent and refund denied",
                "Baggage missing at airport and airline refuses compensation",
            ],
            sit_hi=[
                "एयरलाइन ने खुद फ्लाइट कैंसिल कर दी और पैसे वापस करने के बजाय वाउचर दे रही है",
                "समय पर एयरपोर्ट पहुंचने के बाद भी ओवरबुकिंग बताकर बोर्डिंग से रोक दिया",
                "फ्लाइट में मेरा चेक-इन बैग खो गया या टूट गया और मुआवजा नहीं मिल रहा",
                "flight cancel hone par airline refund nahi de rahi aur credit shell de rahi hai",
                "6 ghante se zyada flight delay par bhi na khana diya na refund",
                "एयरलाइन और बुकिंग ऐप एक दूसरे पर टालकर टिकट रिफंड रोक रहे हैं",
                "सहमति के बिना फ्लाइट का समय बदल दिया और अब रिफंड नहीं दे रहे",
                "airport par baggage missing hai aur airline claim reject kar rahi hai",
            ],
            act="DGCA Civil Aviation Requirements (CAR Section 3, Series M, Part IV) & Consumer Protection Act, 2019",
            section="DGCA CAR Para 3.2–3.5 & CPA Sec 2(47)",
            passage=(
                "When an airline cancels a flight or denies boarding due to overbooking without adequate prior "
                "notice, the passenger is entitled to choose between an alternate flight or a full refund of the "
                "ticket amount to the original payment mode, plus statutory compensation and meals/accommodation as prescribed."
            ),
            url="https://airsewa.gov.in/",
            plain_en=(
                "Under DGCA rules, if an airline cancels a flight or denies boarding, you cannot be forced into a "
                "credit shell/voucher—you can demand a full refund to your original payment method plus statutory "
                "compensation depending on notice timing and block hours. File on AirSewa and NCH 1915."
            ),
            plain_hi=(
                "DGCA नियमों के अनुसार, एयरलाइन द्वारा फ्लाइट रद्द करने या ओवरबुकिंग पर बोर्डिंग रोकने की स्थिति में "
                "आप पर क्रेडिट वाउचर थोपा नहीं जा सकता—आप मूल भुगतान माध्यम में पूरा रिफंड व मुआवजा मांग सकते हैं। "
                "AirSewa और 1915 पर शिकायत करें।"
            ),
            limits_en=(
                "Force majeure exceptions (severe weather, ATC closures) exempt monetary compensation but still require "
                "refund/re-routing options. Does not compute international Montreal Convention SDR caps."
            ),
            limits_hi=(
                "खराब मौसम जैसी अपरिहार्य स्थिति में अतिरिक्त मुआवजा लागू नहीं होता, लेकिन रिफंड/री-रूटिंग विकल्प देय रहते हैं।"
            ),
            replaced=True,
            replaces="Consumer Protection Act, 1986",
            effective_from="2020-07-20",
            status_note_en="Consumer Protection Act, 2019 replaced the 1986 Act and empowers e-Jagriti / CCPA alongside DGCA AirSewa.",
            status_note_hi="उपभोक्ता संरक्षण अधिनियम, 2019 ने 1986 अधिनियम का स्थान लिया है और एयरसेवा के साथ e-Jagriti लागू है।",
            ev_en=[
                "E-ticket, PNR number, and boarding pass / Property Irregularity Report (for lost baggage)",
                "SMS or email from airline showing flight cancellation or reschedule timestamp",
                "Bank/card payment receipt and booking portal invoice",
                "Screenshots of airline refusal or forced credit-shell offer",
            ],
            ev_hi=[
                "ई-टिकट, PNR नंबर और बोर्डिंग पास / बैग खोने की PIR रिपोर्ट",
                "एयरलाइन से आया फ्लाइट रद्द या समय बदलने का ईमेल/एसएमएस",
                "टिकट भुगतान की रसीद और बुकिंग इनवॉइस",
                "एयरलाइन द्वारा रिफंड मना करने या वाउचर थोपने का स्क्रीनशॉट",
            ],
            steps_en=[
                "Write to the airline's Nodal Officer and Appellate Authority demanding a cash/source-account refund (not credit voucher).",
                "Lodge a complaint on the Ministry of Civil Aviation's AirSewa portal (airsewa.gov.in) and National Consumer Helpline (1915).",
                "If unresolved after 30 days, file on e-Jagriti Consumer Commission for refund, compensation, and litigation costs.",
            ],
            steps_hi=[
                "एयरलाइन के नोडल ऑफिसर को ईमेल कर वाउचर के बजाय मूल खाते में पूरा रिफंड मांगें।",
                "नागरिक उड्डयन मंत्रालय के AirSewa पोर्टल (airsewa.gov.in) और राष्ट्रीय उपभोक्ता हेल्पलाइन 1915 पर शिकायत करें।",
                "समाधान न होने पर e-Jagriti पोर्टल पर उपभोक्ता आयोग में दावा दायर करें।",
            ],
            auth_en="DGCA AirSewa Portal / National Consumer Helpline / e-Jagriti",
            auth_hi="DGCA एयरसेवा पोर्टल / राष्ट्रीय उपभोक्ता हेल्पलाइन / ई-जागृति",
            helpline="1915 / 1800-11-4000",
            auth_url="https://airsewa.gov.in/",
            time_years=2.0,
            chips=["consumer_defective_refund", "consumer_paid_undelivered"],
            notice_en=(
                "Subject: Demand for Full Ticket Refund & DGCA Compensation — PNR [PNR Number]\n\n"
                "To [Airline / Travel Portal Nodal Officer],\n\n"
                "My flight [Flight No.] scheduled on [Date] under PNR [PNR] was cancelled / I was denied boarding. "
                "Under DGCA CAR rules, I decline any credit voucher and request a full refund of INR [Amount] to my original payment mode "
                "within 7 days along with applicable statutory compensation.\n\n"
                "Sincerely,\n[Your Name]\n[Phone / Date]"
            ),
            notice_hi=(
                "विषय: फ्लाइट रद्द / बोर्डिंग रोकने पर पूर्ण रिफंड व DGCA मुआवजे की मांग — PNR [PNR नंबर]\n\n"
                "सेवा में [एयरलाइन नोडल ऑफिसर],\n\n"
                "मेरी फ्लाइट [फ्लाइट नंबर], दिनांक [तारीख], PNR [PNR] रद्द कर दी गई / मुझे बोर्डिंग से रोका गया। "
                "DGCA नियमों के तहत मुझे वाउचर स्वीकार नहीं है; कृपया 7 दिनों में रुपये [राशि] मूल भुगतान माध्यम में वापस करें।\n\n"
                "भवदीय,\n[आपका नाम]\n[मोबाइल / दिनांक]"
            ),
        ),
        make_card(
            card_id="consumer-hospital-medical-negligence",
            category="consumer",
            jurisdiction="IN",
            title_en="Hospital Detaining Patient/Body for Bill or Medical Negligence",
            title_hi="अस्पताल द्वारा बिल के लिए मरीज/शव रोकना या चिकित्सकीय लापरवाही",
            sit_en=[
                "Private hospital is refusing to discharge my father or release dead body until full bill is paid",
                "Doctor performed wrong surgery or gave wrong injection causing serious harm",
                "Hospital is overcharging far above agreed package and holding patient hostage",
                "Clinic refuses to give copies of indoor medical records and treatment bills",
                "Medical negligence during delivery or operation at private hospital",
                "Hospital asking lakhs over estimate and blocking discharge",
                "Doctor left surgical item inside or misdiagnosed critical emergency",
                "Hospital denying patient case papers and discharge summary",
            ],
            sit_hi=[
                "अस्पताल पूरा बिल चुकाने तक मरीज को छुट्टी देने या शव सौंपने से मना कर रहा है",
                "डॉक्टर की गलत सर्जरी या लापरवाही से मरीज की हालत बिगड़ गई",
                "अस्पताल तय पैकेज से दोगुना बिल मांगकर मरीज को बंधक बनाए हुए है",
                "hospital dead body ya patient ko bill ke liye rok raha hai",
                "doctor ki laparwahi se galat operation ya ilaj hua hai",
                "अस्पताल इलाज के पूरे कागजात, केस शीट और बिल देने से मना कर रहा है",
                "प्राइवेट अस्पताल में मेडिकल नेग्लिजेंस और मनमाना बिल",
                "hospital medical records aur discharge summary nahi de raha",
            ],
            act="Consumer Protection Act, 2019 & Charter of Patients' Rights (MoHFW / Clinical Establishments)",
            section="CPA Sec 2(11) Deficiency & Patients' Rights Charter",
            passage=(
                "Medical services rendered for consideration fall under 'service' in the Consumer Protection Act, 2019; "
                "wrongful detention of a patient or deceased body for unpaid bills violates fundamental liberty and "
                "Patients' Rights Charter, and patients have a right to complete medical records within 72 hours."
            ),
            url="https://e-jagriti.gov.in/",
            plain_en=(
                "A hospital cannot legally detain a living patient or withhold a deceased person's body over unpaid "
                "bills—that is wrongful confinement (call 112 immediately). Patients also have the right to all "
                "medical records within 72 hours and can claim compensation for medical negligence before Consumer Commissions or State Medical Council."
            ),
            plain_hi=(
                "कोई भी अस्पताल बकाया बिल के नाम पर किसी मरीज या शव को बंधक नहीं रख सकता—ऐसी स्थिति में तुरंत 112 पर कॉल करें। "
                "मरीज को 72 घंटे में मेडिकल रिकॉर्ड पाने का अधिकार है और चिकित्सकीय लापरवाही पर उपभोक्ता आयोग व राज्य मेडिकल काउंसिल में शिकायत की जा सकती है।"
            ),
            limits_en=(
                "Purely free government hospital services without any fee may fall outside CPA 'consumer' scope, though "
                "writ/human-rights remedies and medical council complaints still apply."
            ),
            limits_hi=(
                "पूर्णतः निःशुल्क सरकारी अस्पताल की सेवाएं CPA के दायरे से बाहर हो सकती हैं, लेकिन मेडिकल काउंसिल व अन्य कानूनी उपाय उपलब्ध रहते हैं।"
            ),
            replaced=True,
            replaces="Consumer Protection Act, 1986",
            effective_from="2020-07-20",
            status_note_en="Consumer Protection Act, 2019 covers paid healthcare services under Section 2(42).",
            status_note_hi="उपभोक्ता संरक्षण अधिनियम, 2019 की धारा 2(42) के तहत सशुल्क चिकित्सा सेवाएं शामिल हैं।",
            ev_en=[
                "Admission form, initial package estimate, and itemized final hospital bill",
                "Discharge summary, lab reports, prescriptions, and surgical notes",
                "Written request for full indoor case papers (send by email/WhatsApp)",
                "Independent second medical opinion (for medical negligence claims)",
            ],
            ev_hi=[
                "भर्ती फॉर्म, शुरुआती पैकेज एस्टीमेट और विस्तृत अस्पताल बिल",
                "डिस्चार्ज समरी, लैब रिपोर्ट, पर्चा और सर्जरी नोट्स",
                "मेडिकल रिकॉर्ड मांगने का लिखित ईमेल/व्हाट्सएप",
                "लापरवाही साबित करने के लिए किसी अन्य विशेषज्ञ डॉक्टर की दूसरी राय",
            ],
            steps_en=[
                "If a patient or body is detained for bills, call 112 immediately and show written readiness to settle undisputed/verified dues lawfully.",
                "Demand complete indoor medical records and itemized bills in writing (hospitals must supply within 72 hours under IMC Ethics Regulations).",
                "File complaints with the District CMO / Clinical Establishments Authority, State Medical Council (for negligence), and e-Jagriti Consumer Commission.",
            ],
            steps_hi=[
                "यदि मरीज या शव को बिल के लिए रोका जा रहा है, तो तुरंत 112 पर पुलिस सहायता बुलाएं।",
                "लिखित ईमेल से पूरे मेडिकल रिकॉर्ड और विस्तृत बिल की कॉपी मांगें (72 घंटे का नियम)।",
                "चिकित्सकीय लापरवाही पर राज्य मेडिकल काउंसिल, जिला CMO और e-Jagriti उपभोक्ता आयोग में शिकायत दर्ज करें।",
            ],
            auth_en="Police 112 (detention) / State Medical Council / e-Jagriti Consumer Commission",
            auth_hi="पुलिस 112 (रोकने पर) / राज्य मेडिकल काउंसिल / ई-जागृति उपभोक्ता आयोग",
            helpline="112 / 1915 / 15100",
            auth_url="https://e-jagriti.gov.in/",
            time_years=2.0,
            chips=["consumer_defective_refund", "criminal_money_or_threat"],
            notice_en=(
                "Subject: Demand for Complete Medical Records & Objection to Unlawful Detention / Overbilling\n\n"
                "To [Hospital Medical Superintendent],\n\n"
                "Regarding patient [Patient Name] (IPD No. [IPD No.]), kindly provide complete copies of all indoor case papers, "
                "diagnostic reports, and itemized bills within 72 hours under IMC Professional Conduct Regulations. Any detention of the "
                "patient or deceased body over disputed billing is unlawful.\n\n"
                "Sincerely,\n[Your Name]\n[Phone / Date]"
            ),
            notice_hi=(
                "विषय: पूर्ण मेडिकल रिकॉर्ड उपलब्ध कराने व अवैध रोक / अधिक बिल पर आपत्ति\n\n"
                "सेवा में [अस्पताल चिकित्सा अधीक्षक],\n\n"
                "मरीज [मरीज का नाम] (IPD नं. [नंबर]) की सभी इंडोर केस शीट, जांच रिपोर्ट व विस्तृत बिल 72 घंटे के भीतर उपलब्ध कराएं। "
                "बिल विवाद के नाम पर मरीज या शव को रोकना गैरकानूनी है।\n\n"
                "भवदीय,\n[आपका नाम]\n[मोबाइल / दिनांक]"
            ),
        ),
        make_card(
            card_id="consumer-insurance-claim-rejected",
            category="consumer",
            jurisdiction="IN",
            title_en="Health, Motor, or Life Insurance Claim Arbitrarily Rejected",
            title_hi="स्वास्थ्य, मोटर या जीवन बीमा क्लेम का मनमाने ढंग से रिजेक्ट होना",
            sit_en=[
                "Health insurance company rejected my hospitalization claim citing pre-existing disease",
                "Motor insurance surveyor cut half my car repair claim without valid reason",
                "Insurer is sitting on my claim for months without approving or rejecting",
                "Health policy cashless denied at hospital even after 4 years of renewals",
                "Life insurance claim repudiated unfairly by insurance company",
                "Insurance company rejected claim for minor technicality or missing document already submitted",
                "Insurer deducted disproportionate amount claiming proportionate room rent clause",
                "Insurance grievance team is not responding to my claim appeal",
            ],
            sit_hi=[
                "मेरा हेल्थ इंश्योरेंस क्लेम पुरानी बीमारी बताकर मनमाने ढंग से रिजेक्ट कर दिया गया",
                "गाड़ी के एक्सीडेंट क्लेम में बीमा कंपनी ने आधे पैसे काट लिए",
                "इंश्योरेंस कंपनी महीनों से मेरा क्लेम पास नहीं कर रही और टाल रही है",
                "health insurance claim bina thos wajah ke reject kar diya gaya",
                "cashless claim hospital me deny kar diya aur reimbursement bhi rok liya",
                "जीवन बीमा या मोटर बीमा क्लेम पर कोई जवाब नहीं मिल रहा",
                "इंश्योरेंस कंपनी ने रूम रेंट के नाम पर भारी कटौती कर दी",
                "IRDAI ya Insurance Ombudsman me claim appeal kaise karein",
            ],
            act="Insurance Ombudsman Rules, 2017 & IRDAI (Protection of Policyholders' Interests) Regulations",
            section="Ombudsman Rule 13 & IRDAI Bima Bharosa",
            passage=(
                "Any person having a grievance against an insurer regarding partial or total repudiation of claims, "
                "delay in settlement, or policy terms may approach the Insurance Ombudsman (for claims up to INR 50 lakh) "
                "free of cost without needing a lawyer, after filing a complaint with the insurer's Grievance Redressal Officer."
            ),
            url="https://cioins.co.in/",
            plain_en=(
                "If an insurer rejects or delays your health, motor, or life insurance claim, first write to the "
                "insurer's Grievance Redressal Officer (GRO). If unresolved within 30 days (or rejected), you can file "
                "free online before the IRDAI Bima Bharosa portal and the Insurance Ombudsman (claims up to Rs 50 lakh) or e-Jagriti."
            ),
            plain_hi=(
                "यदि बीमा कंपनी आपका हेल्थ, मोटर या जीवन बीमा क्लेम अटकाती या खारिज करती है, तो पहले कंपनी के Grievance "
                "Redressal Officer (GRO) को लिखें। 30 दिन में समाधान न होने पर आप IRDAI Bima Bharosa और Insurance "
                "Ombudsman (50 लाख रुपये तक मुफ्त शिकायत) या e-Jagriti में जा सकते हैं।"
            ),
            limits_en=(
                "Insurance Ombudsman jurisdiction is capped at INR 50 lakh and requires first approaching the insurer's "
                "GRO and filing within 1 year of final rejection."
            ),
            limits_hi=(
                "Insurance Ombudsman में 50 लाख रुपये तक के क्लेम की सुनवाई होती है और अस्वीकृति के 1 वर्ष के भीतर आवेदन करना होता है।"
            ),
            ev_en=[
                "Insurance policy schedule, wording, and renewal history",
                "Claim form, hospital bills/garage invoice, and rejection/repudiation letter",
                "Written complaint to the insurer's Grievance Redressal Officer (GRO) + 30-day wait proof",
                "Treating doctor's certificate clarifying no undisclosed pre-existing link (if applicable)",
            ],
            ev_hi=[
                "बीमा पॉलिसी की कॉपी और पिछली रिन्यूअल रसीदें",
                "क्लेम फॉर्म, अस्पताल/गैराज के बिल और रिजेक्शन लेटर",
                "बीमा कंपनी के GRO को की गई शिकायत की कॉपी",
                "डॉक्टर का प्रमाण पत्र कि बीमारी पुरानी या छिपाई गई नहीं थी (यदि लागू हो)",
            ],
            steps_en=[
                "Submit a formal representation to the insurer's Grievance Redressal Officer (GRO) attaching the doctor's/surveyor's clarification.",
                "Simultaneously log the grievance on IRDAI's Bima Bharosa portal (bimabharosa.irdai.gov.in).",
                "If rejected or unanswered after 30 days, file free online with the Insurance Ombudsman (cioins.co.in) or on e-Jagriti.",
            ],
            steps_hi=[
                "बीमा कंपनी के Grievance Redressal Officer (GRO) को सभी सबूतों सहित लिखित अपील भेजें।",
                "साथ ही IRDAI के Bima Bharosa पोर्टल (bimabharosa.irdai.gov.in) पर शिकायत दर्ज करें।",
                "30 दिन में समाधान न होने पर cioins.co.in (Insurance Ombudsman) या e-Jagriti पर दावा करें।",
            ],
            auth_en="IRDAI Bima Bharosa / Insurance Ombudsman (cioins.co.in) / e-Jagriti",
            auth_hi="IRDAI बीमा भरोसा / बीमा लोकपाल (cioins.co.in) / ई-जागृति",
            helpline="155255 / 1800-4254-732",
            auth_url="https://cioins.co.in/",
            time_years=1.0,
            time_note_en="Approach Insurance Ombudsman within 1 year of the insurer's final rejection (2 years for Consumer Commission).",
            time_note_hi="बीमा कंपनी के अंतिम अस्वीकृति पत्र के 1 वर्ष के भीतर बीमा लोकपाल में शिकायत करें।",
            chips=["consumer_defective_refund"],
            notice_en=(
                "Subject: Grievance Representation Against Claim Repudiation — Policy [Policy No.] / Claim [Claim No.]\n\n"
                "To [Grievance Redressal Officer, Insurer Name],\n\n"
                "My claim under Policy [Policy No.] for INR [Amount] was unfairly rejected/short-settled on [Date]. "
                "Attached are the supporting medical/survey records establishing coverage. Kindly review and settle the claim within 15 days, "
                "failing which I will escalate to IRDAI Bima Bharosa and the Insurance Ombudsman.\n\n"
                "Sincerely,\n[Your Name]\n[Phone / Date]"
            ),
            notice_hi=(
                "विषय: बीमा क्लेम अस्वीकृति के विरुद्ध शिकायत — पॉलिसी [नंबर] / क्लेम [नंबर]\n\n"
                "सेवा में [शिकायत निवारण अधिकारी (GRO), बीमा कंपनी],\n\n"
                "मेरा रुपये [राशि] का क्लेम दिनांक [तारीख] को अनुचित रूप से अस्वीकार/कम कर दिया गया। संलग्न दस्तावेजों के आधार पर "
                "कृपया 15 दिनों के भीतर क्लेम का पुनर्विचार कर भुगतान करें, अन्यथा मैं IRDAI बीमा भरोसा व बीमा लोकपाल में शिकायत करूंगा।\n\n"
                "भवदीय,\n[आपका नाम]\n[मोबाइल / दिनांक]"
            ),
        ),
        make_card(
            card_id="consumer-coaching-edtech-fee-refund",
            category="consumer",
            jurisdiction="IN",
            title_en="Coaching Institute or EdTech Refusing Fee Refund / Trapping in Loan",
            title_hi="कोचिंग संस्थान या एडटेक ऐप द्वारा फीस रिफंड से इनकार या लोन फंसाव",
            sit_en=[
                "Coaching institute refuses to refund unused fees after student withdrew in first month",
                "EdTech salesperson signed me up for an auto-debit EMI loan calling it a free trial",
                "Coaching class took full annual fee and closed batch or changed all teachers",
                "Online course app promised 100% job guarantee and now refuses refund",
                "Institute has a no-refund clause printed on receipt and refuses pro-rata refund",
                "EdTech company refuses to cancel NACH EMI mandate after course cancellation",
                "Coaching centre keeps original marksheets or refuses fee refund on withdrawal",
                "Misleading coaching advertisement promised selection and refused fee back",
            ],
            sit_hi=[
                "कोचिंग सेंटर पहले ही महीने पढ़ाई छोड़ने पर बाकी फीस वापस करने से मना कर रहा है",
                "एडटेक कंपनी ने फ्री ट्रायल बताकर मेरे नाम पर ऑटो-डेबिट लोन ईएमआई चालू कर दी",
                "कोचिंग ने पूरे साल की फीस लेकर बैच बंद कर दिया और पैसे नहीं लौटा रहे",
                "coaching institute fee refund karne se mana kar raha hai",
                "edtech app ne bina bataye loan EMI chalu kar di aur cancel nahi kar raha",
                "रसीद पर 'no refund' लिखकर कोचिंग वाले आनुपातिक फीस भी नहीं लौटा रहे",
                "ऑनलाइन कोर्स में जॉब गारंटी का झूठा वादा करके अब रिफंड नहीं दे रहे",
                "coaching wale original marksheet ya fees rok rahe hain",
            ],
            act="Consumer Protection Act, 2019 & CCPA Guidelines for Prevention of Misleading Advertisements in Coaching Sector, 2024",
            section="CPA Sec 2(46) Unfair Contract & CCPA 2024 Guidelines",
            passage=(
                "A one-sided 'fees once paid will not be refunded under any circumstances' clause for unavailed "
                "educational/coaching services is an unfair trade practice and unfair contract under the Consumer "
                "Protection Act, 2019; coaching entities must provide pro-rata refunds and avoid misleading claims."
            ),
            url="https://consumerhelpline.gov.in/",
            plain_en=(
                "Blanket 'no-refund' clauses for classes not attended or services not delivered have repeatedly been "
                "held an unfair trade practice by Consumer Commissions and CCPA. You can demand a pro-rata refund (after "
                "reasonable administrative deduction) and dispute unauthorized NBFC/EdTech loans via RBI Ombudsman."
            ),
            plain_hi=(
                "बिना पढ़ी कक्षाओं के लिए 'फीस वापस नहीं होगी' जैसी एकतरफा शर्त को उपभोक्ता आयोगों और CCPA ने अनुचित "
                "व्यापार प्रथा माना है। आप उपयोग न किए गए महीनों की आनुपातिक फीस वापस मांग सकते हैं और गलत एडटेक लोन "
                "के विरुद्ध 1915 व RBI लोकपाल में शिकायत कर सकते हैं।"
            ),
            limits_en=(
                "Pro-rata refund amounts depend on duration attended and actual verifiable material/seat cost; "
                "this card does not compute exact deductions."
            ),
            limits_hi=(
                "आनुपातिक रिफंड की राशि उपयोग किए गए समय और वास्तविक सामग्री लागत पर निर्भर करती है।"
            ),
            replaced=True,
            replaces="Consumer Protection Act, 1986",
            effective_from="2020-07-20",
            status_note_en="Consumer Protection Act, 2019 introduced Unfair Contract (Sec 2(46)) and CCPA enforcement.",
            status_note_hi="उपभोक्ता संरक्षण अधिनियम, 2019 में अनुचित अनुबंध (धारा 2(46)) और CCPA का प्रावधान जोड़ा गया।",
            ev_en=[
                "Fee receipt, admission form, and loan/EMI sanction agreement (if EdTech)",
                "Written withdrawal / cancellation email sent within the cooling-off or early period",
                "Screenshots of misleading ads, job-guarantee promises, or WhatsApp sales chats",
                "Bank statement showing fee payment or NACH EMI debits",
            ],
            ev_hi=[
                "फीस रसीद, एडमिशन फॉर्म और लोन/ईएमआई एग्रीमेंट",
                "कोर्स छोड़ने या रद्द करने का लिखित ईमेल",
                "भ्रामक विज्ञापन, जॉब गारंटी या सेल्स चैट के स्क्रीनशॉट",
                "फीस भुगतान या NACH EMI कटौती का बैंक स्टेटमेंट",
            ],
            steps_en=[
                "Send a written cancellation and pro-rata refund demand to the institute/EdTech and NBFC lender (if loan-linked).",
                "Lodge a complaint on National Consumer Helpline (1915 / consumerhelpline.gov.in) and CCPA for misleading coaching practices.",
                "If unresolved, file on e-Jagriti (e-jagriti.gov.in) and complain against the NBFC on RBI CMS (cms.rbi.org.in) if loan consent was deceptive.",
            ],
            steps_hi=[
                "संस्थान/एडटेक (और लोन जुड़ा हो तो NBFC) को लिखित में रद्दीकरण व आनुपातिक रिफंड की मांग भेजें।",
                "राष्ट्रीय उपभोक्ता हेल्पलाइन 1915 (consumerhelpline.gov.in) पर शिकायत दर्ज करें।",
                "समाधान न होने पर e-Jagriti पर दावा करें और धोखे से बने लोन के लिए cms.rbi.org.in पर शिकायत करें।",
            ],
            auth_en="National Consumer Helpline (1915) / e-Jagriti / RBI CMS (for EdTech NBFC loans)",
            auth_hi="राष्ट्रीय उपभोक्ता हेल्पलाइन (1915) / ई-जागृति / RBI CMS (लोन हेतु)",
            helpline="1915 / 14448",
            auth_url="https://consumerhelpline.gov.in/",
            time_years=2.0,
            chips=["consumer_defective_refund", "consumer_paid_undelivered"],
            notice_en=(
                "Subject: Demand for Pro-Rata Fee Refund & Cancellation of Service/Loan — Enrollment [ID]\n\n"
                "To [Institute / EdTech Grievance Officer],\n\n"
                "I enrolled in [Course Name] on [Date] and formally requested withdrawal/cancellation on [Date]. "
                "Retention of fees for unavailed coaching period is an unfair trade practice under the Consumer Protection Act, 2019. "
                "Kindly process a pro-rata refund of INR [Amount] and cancel any linked EMI mandate within 7 days.\n\n"
                "Sincerely,\n[Your Name]\n[Phone / Date]"
            ),
            notice_hi=(
                "विषय: कोर्स रद्द करने व अनुपयोगी अवधि की आनुपातिक फीस रिफंड की मांग — एनरोलमेंट [ID]\n\n"
                "सेवा में [कोचिंग / एडटेक शिकायत अधिकारी],\n\n"
                "मैंने दिनांक [तारीख] को [कोर्स] में प्रवेश लिया था और [तारीख] को लिखित में कोर्स रद्द करने का अनुरोध किया। "
                "अप्रयुक्त अवधि की फीस रोकना उपभोक्ता संरक्षण अधिनियम, 2019 के तहत अनुचित प्रथा है। कृपया 7 दिनों में रुपये [राशि] वापस करें।\n\n"
                "भवदीय,\n[आपका नाम]\n[मोबाइल / दिनांक]"
            ),
        ),
    ],
    "03_cyber.json": [
        make_card(
            card_id="cyber-digital-arrest-scam",
            category="cyber",
            jurisdiction="IN",
            title_en="Fake CBI/Police 'Digital Arrest' Video Call Extortion Scam",
            title_hi="नकली सीबीआई/पुलिस 'डिजिटल अरेस्ट' वीडियो कॉल वसूली ठगी",
            sit_en=[
                "Caller pretending to be CBI or Mumbai Police put me on Skype video call claiming digital arrest",
                "Someone called saying a FedEx parcel in my name has drugs and asked me to transfer money to verify",
                "Fake customs or TRAI officer threatening arrest on WhatsApp video unless I stay on camera",
                "Scammer in police uniform on video call forced me to transfer savings to RBI verification account",
                "They told me I am under digital arrest and cannot disconnect video or tell family",
                "Fake cyber police sent forged arrest warrant on WhatsApp demanding money",
                "Threatened with money laundering FIR via video call to extort RTGS transfer",
                "Fake TRAI call warning SIM will be blocked in 2 hours and transferring to fake police",
            ],
            sit_hi=[
                "सीबीआई या मुंबई पुलिस बनकर वीडियो कॉल पर मुझे डिजिटल अरेस्ट करने की धमकी दी जा रही है",
                "फेडएक्स पार्सल में ड्रग्स होने का डर दिखाकर वेरिफिकेशन के नाम पर पैसे मांग रहे हैं",
                "व्हाट्सएप वीडियो कॉल पर पुलिस की वर्दी में नकली अधिकारी पैसे ट्रांसफर करने को कह रहा है",
                "digital arrest bolkar video call par paise maang rahe hain",
                "fake CBI / TRAI officer call karke arrest warrant bhej raha hai",
                "कॉल पर डराकर कहा कि परिवार को मत बताओ और बैंक खाते से पैसे भेजो",
                "नकली कस्टम या साइबर पुलिस बनकर वीडियो कॉल से वसूली की जा रही है",
                "parcel scam aur digital arrest ke naam par dhamki dekar paise maange",
            ],
            act="Information Technology Act, 2000 & Bharatiya Nyaya Sanhita (BNS), 2023",
            section="IT Act Sec 66D & BNS Sec 204, 308, 318, 319",
            passage=(
                "Indian law has NO concept of 'digital arrest'. Police, CBI, ED, or Customs never conduct "
                "arrests or demand 'verification money' over Skype/WhatsApp video calls. Impersonating a public "
                "servant (BNS 204), cheating by personation (IT Act 66D / BNS 319), and extortion (BNS 308) are serious offences."
            ),
            url="https://cybercrime.gov.in/",
            plain_en=(
                "Hang up immediately—'digital arrest' does not exist in Indian law. No government agency ever demands "
                "money transfer for 'RBI verification' or conducts arrests on video calls. If you already transferred "
                "money, call 1930 immediately to freeze the recipient's bank account."
            ),
            plain_hi=(
                "तुरंत कॉल काट दें—भारतीय कानून में 'डिजिटल अरेस्ट' जैसा कोई प्रावधान नहीं है। कोई भी पुलिस, CBI या "
                "कस्टम अधिकारी वीडियो कॉल पर गिरफ्तारी या 'वेरिफिकेशन' के लिए पैसे नहीं मांगता। यदि पैसे भेज दिए हैं, तो "
                "तुरंत 1930 पर कॉल करें।"
            ),
            limits_en=(
                "Provides urgent citizen protection guidance; recovery depends on how quickly 1930 freezes funds before withdrawal."
            ),
            limits_hi=(
                "यह तत्काल सुरक्षा मार्गदर्शन है; धनराशि की वापसी 1930 पर तुरंत रिपोर्ट करने की गति पर निर्भर करती है।"
            ),
            replaced=True,
            replaces="IPC Sections 170, 383, 419, 420",
            effective_from="2024-07-01",
            status_note_en="BNS 2023 replaced IPC impersonation, extortion, and cheating provisions from 1 July 2024.",
            status_note_hi="1 जुलाई 2024 से BNS, 2023 ने IPC की धोखाधड़ी, वसूली व प्रतिरूपण धाराओं का स्थान लिया है।",
            ev_en=[
                "Screenshots of fake arrest warrant, caller ID, Skype/WhatsApp handles, and chat logs",
                "Bank UTR / RTGS / IMPS / UPI transaction reference numbers",
                "Call recordings or screen recordings if captured",
                "Complaint acknowledgement number from 1930 / cybercrime.gov.in",
            ],
            ev_hi=[
                "नकली वारंट, कॉलर नंबर और व्हाट्सएप/स्काइप चैट के स्क्रीनशॉट",
                "बैंक ट्रांसफर का UTR / IMPS / UPI ट्रांजैक्शन नंबर",
                "कॉल या स्क्रीन रिकॉर्डिंग (यदि उपलब्ध हो)",
                "1930 या cybercrime.gov.in का शिकायत नंबर",
            ],
            steps_en=[
                "Disconnect the call immediately and tell a trusted family member—do NOT transfer any further money.",
                "If money was sent, call 1930 immediately (within minutes/hours) and file on cybercrime.gov.in under 'Report Cyber Crime'.",
                "Notify your bank branch in writing to flag the fraudulent beneficiary account and file a Zero FIR / Cyber Police Station FIR.",
            ],
            steps_hi=[
                "तुरंत वीडियो कॉल काटें, परिवार को बताएं और कोई भी पैसा ट्रांसफर न करें।",
                "यदि पैसे कट चुके हैं, तो तुरंत 1930 पर कॉल करें और cybercrime.gov.in पर शिकायत दर्ज करें।",
                "अपने बैंक को लिखित सूचना दें और नजदीकी साइबर थाने में FIR दर्ज कराएं।",
            ],
            auth_en="National Cyber Crime Helpline (1930) / cybercrime.gov.in / Local Police (112)",
            auth_hi="राष्ट्रीय साइबर अपराध हेल्पलाइन (1930) / cybercrime.gov.in / पुलिस (112)",
            helpline="1930 / 112",
            auth_url="https://cybercrime.gov.in/",
            time_days=1,
            time_note_en="Golden Hour: call 1930 immediately (ideally within minutes to 2 hours) before scammers layer or withdraw funds.",
            time_note_hi="गोल्डन आवर: ठगी के तुरंत बाद 1930 पर कॉल करें ताकि पैसा फ्रीज हो सके।",
            chips=["cyber_blackmail_or_fraud", "cyber_shared_otp_or_not"],
            notice_en=(
                "Subject: Urgent Cyber Fraud Freeze Request — 'Digital Arrest' Impersonation Scam (UTR [UTR No.])\n\n"
                "To [Bank Branch Manager / Cyber Crime Nodal Officer],\n\n"
                "I was defrauded on [Date & Time] by impersonators posing as law enforcement ('digital arrest' scam) and transferred INR [Amount] "
                "via [UPI/RTGS/IMPS] (Ref: [UTR No.]) to Account [Beneficiary Account]. I have reported this on 1930 (Ack No. [Ack No.]). "
                "Kindly mark an immediate debit freeze/lien on the beneficiary funds and preserve all KYC/IP logs.\n\n"
                "Sincerely,\n[Your Name]\n[Phone / Date]"
            ),
            notice_hi=(
                "विषय: 'डिजिटल अरेस्ट' साइबर ठगी राशि फ्रीज कराने का अनुरोध — UTR [UTR नंबर]\n\n"
                "सेवा में [बैंक शाखा प्रबंधक / साइबर नोडल अधिकारी],\n\n"
                "दिनांक [तारीख व समय] को नकली पुलिस बनकर 'डिजिटल अरेस्ट' ठगी के जरिए मुझसे रुपये [राशि] (Ref: [UTR नंबर]) ट्रांसफर कराए गए। "
                "मैंने 1930 पर शिकायत (नं. [नंबर]) दर्ज कर दी है। कृपया लाभार्थी खाते में राशि तुरंत फ्रीज करें।\n\n"
                "भवदीय,\n[आपका नाम]\n[मोबाइल / दिनांक]"
            ),
        ),
        make_card(
            card_id="cyber-bank-account-lien-freeze",
            category="cyber",
            jurisdiction="IN",
            title_en="Bank Account Frozen or Lien-Marked Due to Cyber Complaint",
            title_hi="साइबर शिकायत के कारण बैंक खाता फ्रीज या लियन (Lien) लगने पर उपाय",
            sit_en=[
                "My bank froze my entire bank account due to a cyber cell lien from another state",
                "I sold goods or did P2P crypto/business trade and now my account has a cyber hold",
                "Bank put a lien of Rs 5000 on my account blocking my whole salary account",
                "Police cyber cell marked debit freeze without telling me which FIR or state",
                "Account frozen in layer-3 cyber complaint even though I am innocent seller",
                "Bank refuses to lift hold unless cyber police sends NOC",
                "Entire bank balance blocked because of one small disputed UPI payment",
                "How to unfreeze bank account after cyber crime lien mark",
            ],
            sit_hi=[
                "किसी दूसरे राज्य की साइबर पुलिस की शिकायत पर मेरा पूरा बैंक खाता फ्रीज कर दिया गया है",
                "मैंने पी2पी या सामान बेचकर पेमेंट लिया था और अब खाते पर साइबर लियन लग गया है",
                "सिर्फ 5000 रुपये के विवाद में मेरा पूरा सैलरी अकाउंट होल्ड पर डाल दिया गया",
                "mera bank account cyber cell ne freeze / lien mark kar diya hai",
                "bina galti ke layer-2/3 cyber complaint me account block ho gaya hai",
                "बैंक कह रहा है कि साइबर पुलिस के एनओसी के बिना खाता नहीं खुलेगा",
                "बैंक फ्रीज की वजह और पुलिस स्टेशन का नाम भी नहीं बता रहा",
                "cyber complaint se bank account unfreeze kaise karwayein",
            ],
            act="Bharatiya Nagarik Suraksha Sanhita (BNSS), 2023 & RBI Customer Account Freeze Directives",
            section="BNSS Sec 106 & 497 (replaces CrPC 102 & 451)",
            passage=(
                "Any seizure/freeze of a bank account by police under BNSS Section 106 must be reported to the "
                "concerned Magistrate; courts have repeatedly held that only the disputed amount—not the entire "
                "innocent account balance—should ordinarily be lien-marked, and the account holder may seek de-freeze before the IO or Magistrate."
            ),
            url="https://cybercrime.gov.in/",
            plain_en=(
                "First obtain the exact Cyber Crime Acknowledgement/FIR number, Investigating Officer (IO) details, "
                "and disputed amount in writing from your bank. Innocent recipients can submit trade/invoice proof to "
                "the IO for an NOC or petition the concerned Judicial Magistrate under BNSS Section 497/503 to release the rest of the balance."
            ),
            plain_hi=(
                "सबसे पहले बैंक से लिखित में साइबर शिकायत नंबर, संबंधित पुलिस स्टेशन/जांच अधिकारी (IO) और विवादित राशि की "
                "जानकारी लें। निर्दोष प्राप्तकर्ता अपने लेन-देन के सबूत IO को देकर NOC मांग सकते हैं या संबंधित मजिस्ट्रेट "
                "के समक्ष BNSS धारा 497/503 के तहत खाता खोलने का आवेदन दे सकते हैं।"
            ),
            limits_en=(
                "De-freezing depends on the Investigating Officer's verification or a Magistrate's judicial order; "
                "this tool cannot verify whether a transaction is free from investigation."
            ),
            limits_hi=(
                "खाता खोलना जांच अधिकारी के सत्यापन या मजिस्ट्रेट के आदेश पर निर्भर करता है।"
            ),
            replaced=True,
            replaces="CrPC Sections 102 & 451/457",
            effective_from="2024-07-01",
            status_note_en="BNSS Sections 106 and 497/503 replaced CrPC Sections 102 and 451/457 from 1 July 2024.",
            status_note_hi="1 जुलाई 2024 से BNSS की धारा 106 व 497/503 ने CrPC की धारा 102 व 451/457 का स्थान लिया है।",
            ev_en=[
                "Bank's written letter/email stating the Cyber Acknowledgement No., Police Station, and disputed amount",
                "Legitimate invoice, delivery receipt, or P2P trade chat proving bona fide consideration",
                "Your KYC (PAN/Aadhaar) and bank statement covering the disputed credit",
                "Written representation sent to the Investigating Officer & Bank Nodal Officer",
            ],
            ev_hi=[
                "बैंक से प्राप्त लिखित विवरण (साइबर शिकायत नंबर, थाना व विवादित राशि)",
                "वैध बिल, डिलीवरी रसीद या व्यापार का सबूत",
                "अपना KYC (पैन/आधार) और उस तारीख का बैंक स्टेटमेंट",
                "जांच अधिकारी (IO) व बैंक नोडल ऑफिसर को भेजा गया लिखित आवेदन",
            ],
            steps_en=[
                "Demand the written freeze order, Cyber Crime Acknowledgement number, State Police Station email, and exact lien amount from your bank.",
                "If your entire account was frozen instead of just the disputed sum, complain to the Bank Nodal Officer & RBI Ombudsman (cms.rbi.org.in).",
                "Email your invoice/trade proof + KYC to the Investigating Officer requesting an NOC, or file a release application under BNSS Sec 497/503 before the concerned Magistrate.",
            ],
            steps_hi=[
                "बैंक से लिखित में साइबर शिकायत नंबर, संबंधित पुलिस थाना और सटीक विवादित राशि का विवरण मांगें।",
                "यदि विवादित राशि से अधिक पूरा खाता फ्रीज है, तो बैंक नोडल ऑफिसर व RBI CMS पर शिकायत करें।",
                "संबंधित पुलिस IO को लेन-देन के सबूत भेजकर NOC मांगें, या मजिस्ट्रेट के समक्ष BNSS 497/503 में आवेदन दें।",
            ],
            auth_en="Bank Nodal Officer / Concerned Cyber Police IO / Judicial Magistrate / RBI CMS",
            auth_hi="बैंक नोडल अधिकारी / संबंधित साइबर पुलिस IO / मजिस्ट्रेट / RBI CMS",
            helpline="1930 / 14448 / 15100",
            auth_url="https://cms.rbi.org.in/",
            time_days=30,
            chips=["cyber_blackmail_or_fraud", "police_arrest_questioning"],
            notice_en=(
                "Subject: Request for Freeze Order Details & Restriction of Lien Only to Disputed Amount — A/c [Account No.]\n\n"
                "To [Bank Branch Manager / Nodal Officer],\n\n"
                "My bank account [Account No.] has been placed under debit freeze/lien without prior notice. Kindly provide within 3 working days "
                "the exact Cyber Acknowledgement/FIR number, issuing Police Station contact, and disputed sum, and restrict any hold strictly to the "
                "disputed amount rather than freezing my entire legitimate balance.\n\n"
                "Sincerely,\n[Your Name]\n[Phone / Date]"
            ),
            notice_hi=(
                "विषय: साइबर फ्रीज आदेश का विवरण देने व केवल विवादित राशि तक होल्ड सीमित रखने का अनुरोध — खाता [नंबर]\n\n"
                "सेवा में [बैंक शाखा प्रबंधक / नोडल अधिकारी],\n\n"
                "मेरा खाता [खाता नंबर] बिना पूर्व सूचना के फ्रीज/लियन किया गया है। कृपया 3 कार्यदिवसों में साइबर शिकायत/FIR नंबर, "
                "संबंधित पुलिस थाने का पता व विवादित राशि बताएं और पूरे खाते के बजाय केवल विवादित राशि को ही होल्ड पर रखें।\n\n"
                "भवदीय,\n[आपका नाम]\n[मोबाइल / दिनांक]"
            ),
        ),
        make_card(
            card_id="cyber-sim-swap-aadhaar-fraud",
            category="cyber",
            jurisdiction="IN",
            title_en="SIM Swap Fraud or Unauthorized Aadhaar AePS Bank Withdrawal",
            title_hi="सिम स्वैप फ्रॉड या आधार बायोमेट्रिक (AePS) से बिना बताए पैसे निकलना",
            sit_en=[
                "My mobile SIM suddenly lost network and money was stolen from my bank via SIM swap",
                "Money withdrawn from my account using Aadhaar AePS fingerprint without my knowledge",
                "Someone issued a duplicate SIM in my name and emptied my bank account",
                "Biometric Aadhaar money transfer fraud happened without any OTP",
                "Unknown SIM cards are active on my Aadhaar causing cyber fraud",
                "Phone showed no service and bank OTPs went to fraudster's duplicate SIM",
                "AePS cash withdrawal SMS came even though I never visited any kiosk",
                "Unauthorized Aadhaar biometric transaction from rural bank account",
            ],
            sit_hi=[
                "मेरे मोबाइल का सिम अचानक बंद हो गया और किसी ने डुप्लीकेट सिम निकालकर बैंक से पैसे उड़ा लिए",
                "बिना मेरी जानकारी के आधार बायोमेट्रिक (AePS) के जरिए खाते से पैसे निकाल लिए गए",
                "बिना किसी ओटीपी के अंगूठे के निशान से बैंक खाते से पैसा कट गया",
                "mera mobile SIM suddenly no service ho gaya aur bank se paise kat gaye",
                "Aadhaar AePS fingerprint se bina bataye paise nikal gaye",
                "मेरे आधार पर किसी ने फर्जी सिम कार्ड ले लिया है",
                "सिम स्वैप करके बैंक ओटीपी चोरी कर लिया गया",
                "AePS biometric fraud ke baad paisa wapas kaise milega",
            ],
            act="Information Technology Act, 2000 & RBI Zero Liability Circular + UIDAI / Sanchar Saathi",
            section="IT Act Sec 43 & 66C + RBI 3-Day Zero Liability",
            passage=(
                "Dishonestly making use of the electronic signature, password, or unique identification feature "
                "of any other person is punishable under IT Act Section 66C; under RBI rules, third-party breach "
                "reported within 3 working days entitles the customer to zero liability."
            ),
            url="https://sancharsaathi.gov.in/",
            plain_en=(
                "If your SIM suddenly goes 'No Service' or you get an AePS biometric debit alert, act immediately: "
                "call 1930, notify your bank within 3 working days for RBI zero liability, block/check SIMs on "
                "Sanchar Saathi (TAFCOP), and lock your Aadhaar biometrics on myAadhaar."
            ),
            plain_hi=(
                "यदि आपका सिम अचानक बंद हो जाए या AePS से बिना अनुमति पैसे कटें, तो तुरंत 1930 पर कॉल करें, "
                "3 कार्यदिवसों के भीतर बैंक को सूचित कर RBI शून्य दायित्व (Zero Liability) का दावा करें, Sanchar Saathi "
                "पर सिम जांचें और myAadhaar पर बायोमेट्रिक लॉक करें।"
            ),
            limits_en=(
                "Zero-liability protection under RBI Circular requires prompt reporting within 3 working days and absence of customer negligence."
            ),
            limits_hi=(
                "RBI की शून्य दायित्व सुरक्षा के लिए 3 कार्यदिवसों में रिपोर्ट करना आवश्यक है।"
            ),
            ev_en=[
                "SMS/email alerts of unauthorized AePS/banking debits and timestamp of SIM loss",
                "Telecom operator complaint ticket regarding unauthorized duplicate SIM issuance",
                "1930 / cybercrime.gov.in acknowledgement and bank dispute reference number",
                "Screenshot of Aadhaar biometric lock & Sanchar Saathi TAFCOP check",
            ],
            ev_hi=[
                "अवैध AePS/बैंक कटौती के एसएमएस अलर्ट और सिम बंद होने का समय",
                "टेलीकॉम कंपनी में की गई डुप्लीकेट सिम की शिकायत का टिकट नंबर",
                "1930 / cybercrime.gov.in की पावती और बैंक शिकायत नंबर",
                "myAadhaar बायोमेट्रिक लॉक व Sanchar Saathi का स्क्रीनशॉट",
            ],
            steps_en=[
                "Call 1930 immediately and report to your bank in writing within 3 working days claiming RBI Zero Liability for third-party breach.",
                "Lock your Aadhaar biometrics immediately at myaadhaar.uidai.gov.in and audit all mobile numbers linked to your ID on sancharsaathi.gov.in.",
                "Disable AePS in your bank app if not needed, and escalate to RBI Ombudsman (cms.rbi.org.in) if bank refuses refund after 30 days.",
            ],
            steps_hi=[
                "तुरंत 1930 पर कॉल करें और 3 कार्यदिवसों के भीतर बैंक को लिखित शिकायत देकर RBI शून्य दायित्व की मांग करें।",
                "myaadhaar.uidai.gov.in पर तुरंत आधार बायोमेट्रिक लॉक करें और sancharsaathi.gov.in पर अपने नाम के सभी सिम जांचें।",
                "यदि 30 दिनों में बैंक पैसे वापस न करे, तो cms.rbi.org.in पर RBI लोकपाल में शिकायत करें।",
            ],
            auth_en="Cyber Helpline (1930) / Bank & RBI Ombudsman / Sanchar Saathi",
            auth_hi="साइबर हेल्पलाइन (1930) / बैंक व RBI लोकपाल / संचार साथी",
            helpline="1930 / 14448 / 1947",
            auth_url="https://sancharsaathi.gov.in/",
            time_days=3,
            time_note_en="Notify bank within 3 working days for RBI Zero Liability; escalate to RBI Ombudsman after 30 days.",
            time_note_hi="RBI शून्य दायित्व हेतु 3 कार्यदिवसों में बैंक को सूचित करें।",
            chips=["cyber_shared_otp_or_not", "cyber_blackmail_or_fraud"],
            notice_en=(
                "Subject: Zero-Liability Dispute for Unauthorized SIM-Swap / AePS Biometric Debit — A/c [Account No.]\n\n"
                "To [Bank Branch Manager],\n\n"
                "An unauthorized debit of INR [Amount] occurred on [Date] via SIM-swap/AePS without my consent or OTP. "
                "I am reporting this within 3 working days under RBI Zero Liability norms (1930 Ack: [Ack No.]). "
                "Kindly shadow-credit and refund the amount while blocking further AePS transactions.\n\n"
                "Sincerely,\n[Your Name]\n[Phone / Date]"
            ),
            notice_hi=(
                "विषय: सिम-स्वैप / AePS बायोमेट्रिक अवैध निकासी पर शून्य-दायित्व विवाद — खाता [नंबर]\n\n"
                "सेवा में [बैंक शाखा प्रबंधक],\n\n"
                "दिनांक [तारीख] को बिना मेरी सहमति के सिम-स्वैप/AePS द्वारा रुपये [राशि] की अवैध निकासी हुई है। "
                "मैं 3 कार्यदिवसों के भीतर RBI नियमों के तहत रिपोर्ट कर रहा हूं (1930 नं.: [नंबर])। कृपया राशि वापस करें और AePS बंद करें।\n\n"
                "भवदीय,\n[आपका नाम]\n[मोबाइल / दिनांक]"
            ),
        ),
        make_card(
            card_id="cyber-loan-app-morphed-harassment",
            category="cyber",
            jurisdiction="IN",
            title_en="Instant Loan App Sending Morphed Photos & Contact Harassment",
            title_hi="तत्काल लोन ऐप द्वारा मॉर्फ्ड फोटो भेजकर और कॉन्टैक्ट्स को कॉल कर ब्लैकमेल करना",
            sit_en=[
                "Chinese or instant loan app agents are sending my morphed nude photos to my phone contacts",
                "Even after repaying the 7-day loan app, agents are blackmailing me for double money",
                "Loan app stole my contact list and gallery and is threatening to defame me on WhatsApp",
                "Fake loan app harassment forcing me to pay huge interest every week",
                "Recovery agents from an unverified loan app are calling my boss and relatives",
                "App deposited Rs 3000 without consent and now demands Rs 8000 with abusive threats",
                "Blackmail with edited vulgar pictures by illegal digital lending app",
                "Instant cash app harassing family with abusive WhatsApp groups",
            ],
            sit_hi=[
                "इंस्टेंट लोन ऐप वाले मेरी मॉर्फ्ड/गंदी फोटो बनाकर मेरे सभी कॉन्टैक्ट्स को भेज रहे हैं",
                "7-दिन वाले लोन ऐप के पैसे चुकाने के बाद भी एजेंट डबल पैसे मांगकर ब्लैकमेल कर रहे हैं",
                "लोन ऐप ने मेरे फोन की कॉन्टैक्ट लिस्ट और गैलरी चुराकर बदनामी की धमकी दी है",
                "loan app wale morphed photo contacts ko bhej kar blackmail kar rahe hain",
                "7-day loan app repay karne ke baad bhi paise maang rahe aur dhamki de rahe hain",
                "बिना मांगे खाते में 3000 डालकर अब 8000 मांग रहे हैं और गालियां दे रहे हैं",
                "अवैध लोन ऐप एजेंट मेरे रिश्तेदारों और ऑफिस में कॉल कर बदनाम कर रहे हैं",
                "illegal loan app harassment aur blackmail ki complaint kahan karein",
            ],
            act="Information Technology Act, 2000, BNS 2023 & RBI Digital Lending Directions",
            section="IT Act Sec 66E & 67 + BNS Sec 308 (Extortion) & 356",
            passage=(
                "Accessing personal contacts/gallery without lawful authority and publishing morphed intimate or "
                "obscene images to extort money violates IT Act Sections 66E, 67/67A and BNS Section 308 (extortion); "
                "illegal 7-day lending apps operating without RBI registration are criminal syndicates."
            ),
            url="https://sachet.rbi.org.in/",
            plain_en=(
                "Stop paying illegal 7-day loan-app extortionists—paying once almost always leads to more demands. "
                "File immediately on cybercrime.gov.in (and 1930 if money was extorted), report the app on RBI Sachet, "
                "and send one brief advisory message to close contacts stating your phone data was compromised by a cyber scam."
            ),
            plain_hi=(
                "अवैध 7-दिन वाले लोन ऐप ब्लैकमेलरों को और पैसे न भेजें—पैसे देने से उनकी मांग बंद नहीं होती। "
                "तुरंत 1930 व cybercrime.gov.in पर शिकायत दर्ज करें, ऐप को RBI Sachet पर रिपोर्ट करें और अपने नजदीकी "
                "लोगों को संक्षिप्त सूचना दें कि एक साइबर ठगी ऐप ने आपका डेटा चुराया है।"
            ),
            limits_en=(
                "Does not verify whether a lender is RBI-registered; verify legitimate NBFCs at rbi.org.in."
            ),
            limits_hi=(
                "यह ऐप के RBI पंजीकरण की लाइव जांच नहीं करता; वैध NBFC की जांच rbi.org.in पर करें।"
            ),
            replaced=True,
            replaces="IPC Sections 383, 500, 506",
            effective_from="2024-07-01",
            status_note_en="BNS 2023 criminal extortion, defamation, and intimidation sections apply from 1 July 2024.",
            status_note_hi="1 जुलाई 2024 से BNS, 2023 की वसूली, मानहानि व धमकी संबंधी धाराएं लागू हैं।",
            ev_en=[
                "Screenshots of morphed photos, abusive WhatsApp messages, and UPI IDs/accounts used by extortionists",
                "App APK / Play Store link, permissions screen, and loan repayment receipts",
                "Call logs and phone numbers used by agents",
                "1930 / cybercrime.gov.in acknowledgement receipt",
            ],
            ev_hi=[
                "मॉर्फ्ड फोटो, गाली-गलौज वाले व्हाट्सएप चैट व ठगों की UPI ID के स्क्रीनशॉट",
                "ऐप का नाम/लिंक और पहले किए गए भुगतान की रसीदें",
                "एजेंटों के कॉल लॉग व फोन नंबर",
                "1930 व cybercrime.gov.in की शिकायत रसीद",
            ],
            steps_en=[
                "Do NOT pay further extortion money; preserve screenshots and revoke app permissions / uninstall only after saving evidence.",
                "Report immediately on cybercrime.gov.in and call 1930 (or 112/181 if feeling threatened or distressed).",
                "Report the illegal app on RBI Sachet (sachet.rbi.org.in) and alert close contacts briefly so blackmail loses leverage.",
            ],
            steps_hi=[
                "ब्लैकमेलरों को और पैसे न दें; सभी स्क्रीनशॉट सहेजकर ऐप की परमिशन हटाएं और अनइंस्टॉल करें।",
                "तुरंत cybercrime.gov.in व 1930 पर रिपोर्ट करें (तनाव या खतरे में 112/181/14416 पर कॉल करें)।",
                "अवैध ऐप की रिपोर्ट RBI Sachet (sachet.rbi.org.in) पर करें और नजदीकी लोगों को साइबर हमले की सूचना दें।",
            ],
            auth_en="National Cyber Crime Portal (1930) / RBI Sachet / Police (112)",
            auth_hi="राष्ट्रीय साइबर अपराध पोर्टल (1930) / RBI सचेत / पुलिस (112)",
            helpline="1930 / 112 / 181",
            auth_url="https://sachet.rbi.org.in/",
            time_days=1,
            chips=["cyber_blackmail_or_fraud"],
            notice_en=(
                "Subject: Criminal Complaint Against Illegal Loan App Extortion & Morphed Image Circulation\n\n"
                "To [Station House Officer / Cyber Crime Police Station],\n\n"
                "Operators of the unverified loan app [App Name] have illegally harvested my contacts and are circulating morphed/defamatory "
                "images to extort money using phone numbers [Numbers] and UPI IDs [UPI IDs]. Attached are screenshots and payment proofs. "
                "Kindly register an FIR under IT Act Sec 66E/67 and BNS Sec 308/356 and block the extortionist handles.\n\n"
                "Sincerely,\n[Your Name]\n[Phone / Date]"
            ),
            notice_hi=(
                "विषय: अवैध लोन ऐप द्वारा मॉर्फ्ड फोटो प्रसारित कर ब्लैकमेल करने की शिकायत\n\n"
                "सेवा में [थाना प्रभारी / साइबर क्राइम पुलिस स्टेशन],\n\n"
                "अवैध लोन ऐप [ऐप का नाम] के संचालकों ने मेरे फोन कॉन्टैक्ट्स चुराकर मेरी मॉर्फ्ड फोटो भेजकर पैसे वसूलने के लिए "
                "ब्लैकमेल शुरू किया है (फोन नं.: [नंबर], UPI ID: [ID])। कृपया IT Act 66E/67 व BNS 308 के तहत FIR दर्ज कर कार्रवाई करें।\n\n"
                "भवदीय,\n[आपका नाम]\n[मोबाइल / दिनांक]"
            ),
        ),
    ],
    "04_police.json": [
        make_card(
            card_id="police-anticipatory-bail-guide",
            category="police",
            jurisdiction="IN",
            title_en="Fear of False FIR or Arrest — Anticipatory Bail Rights",
            title_hi="झूठी FIR या गिरफ्तारी की आशंका होने पर अग्रिम जमानत (Anticipatory Bail)",
            sit_en=[
                "Someone filed a false criminal case against me and I fear police arrest",
                "In-laws or business rival threatened to put me in jail with a false non-bailable FIR",
                "How do I apply for anticipatory bail before police arrest me",
                "Police are calling me repeatedly without notice in a non-bailable allegation",
                "Can I get transit anticipatory bail if FIR is registered in another state",
                "Family member fears immediate arrest in a false property or cheating FIR",
                "Need protection from arrest while cooperating with investigation",
                "What is the new BNSS section replacing CrPC 438 anticipatory bail",
            ],
            sit_hi=[
                "मेरे खिलाफ झूठी एफआईआर दर्ज कराई गई है और मुझे गिरफ्तारी का डर है",
                "बिजनेस या पारिवारिक विवाद में झूठे केस में जेल भिजवाने की धमकी मिल रही है",
                "गिरफ्तारी से पहले अग्रिम जमानत (Anticipatory Bail) कैसे मिलेगी",
                "jhoothi FIR me giraftari se bachne ke liye anticipatory bail kaise lein",
                "doosre rajya me FIR hui hai toh transit anticipatory bail mil sakti hai kya",
                "पुलिस बिना नोटिस के बार-बार बुला रही है और गिरफ्तारी की आशंका है",
                "CrPC 438 की जगह नए कानून BNSS में अग्रिम जमानत की धारा क्या है",
                "non-bailable case me arrest protection ke liye kahan apply karein",
            ],
            act="Bharatiya Nagarik Suraksha Sanhita (BNSS), 2023",
            section="Section 482 (replaces CrPC Section 438)",
            passage=(
                "When any person has reason to believe that he may be arrested on an accusation of having committed "
                "a non-bailable offence, he may apply to the High Court or the Court of Session for a direction "
                "that in the event of such arrest he shall be released on bail."
            ),
            url="https://www.indiacode.nic.in/",
            plain_en=(
                "If you reasonably fear arrest in a non-bailable offence, you can move the Sessions Court or High Court "
                "for Anticipatory Bail under BNSS Section 482 (which replaced CrPC 438). For offences carrying up to "
                "7 years, police must also first issue a BNSS Section 35(3) notice before arrest."
            ),
            plain_hi=(
                "यदि आपको किसी गैर-जमानती अपराध में गिरफ्तारी की ठोस आशंका है, तो आप सत्र न्यायालय (Sessions Court) या "
                "उच्च न्यायालय में BNSS धारा 482 (पहले CrPC 438) के तहत अग्रिम जमानत की अर्जी दे सकते हैं। 7 साल तक की सजा "
                "वाले मामलों में पुलिस को पहले धारा 35(3) का नोटिस देना अनिवार्य है।"
            ),
            limits_en=(
                "Statutory bars apply under certain special Acts (such as SC/ST Act prima facie cases or NDPS commercial "
                "thresholds); consult an advocate or DLSA duty counsel immediately."
            ),
            limits_hi=(
                "कुछ विशेष अधिनियमों में अग्रिम जमानत पर कानूनी प्रतिबंध हो सकते हैं; तुरंत वकील या DLSA से परामर्श लें।"
            ),
            replaced=True,
            replaces="CrPC Section 438",
            effective_from="2024-07-01",
            status_note_en="BNSS Section 482 replaced CrPC Section 438 from 1 July 2024.",
            status_note_hi="1 जुलाई 2024 से BNSS धारा 482 ने CrPC धारा 438 का स्थान लिया है।",
            ev_en=[
                "Copy of FIR (if registered on state police/CCTNS portal) or threat/complaint notice",
                "Proof of innocence/alibi, chats, invoices, or civil dispute documents",
                "Identity and permanent residence proof for surety readiness",
                "Any BNSS Sec 35(3) / CrPC 41A notice received from police",
            ],
            ev_hi=[
                "FIR की कॉपी (यदि दर्ज हो) या मिली हुई शिकायत/धमकी का सबूत",
                "बेगुनाही, लोकेशन, चैट, बिल या सिविल विवाद के दस्तावेज",
                "पहचान पत्र व स्थायी पते का प्रमाण (जमानतदार हेतु)",
                "पुलिस से प्राप्त कोई BNSS 35(3) नोटिस",
            ],
            steps_en=[
                "Check if an FIR is already filed on your State Police Citizen Portal / CCTNS and consult an advocate or District Legal Services Authority (15100).",
                "Do not abscond; file a BNSS Section 482 Anticipatory Bail petition in the Sessions Court (or High Court) offering full cooperation.",
                "If the FIR is in another state, seek Transit Anticipatory Bail as permitted by Supreme Court precedent (Priya Indoria).",
            ],
            steps_hi=[
                "राज्य पुलिस पोर्टल पर जांचें कि FIR दर्ज है या नहीं, और तुरंत वकील या DLSA (15100) से संपर्क करें।",
                "जांच से भागें नहीं; सत्र न्यायालय या हाई कोर्ट में BNSS धारा 482 के तहत अग्रिम जमानत की अर्जी दायर करें।",
                "यदि FIR दूसरे राज्य में है, तो ट्रांजिट अग्रिम जमानत के लिए आवेदन करें।",
            ],
            auth_en="Sessions Court / High Court / District Legal Services Authority (DLSA)",
            auth_hi="सत्र न्यायालय / उच्च न्यायालय / जिला विधिक सेवा प्राधिकरण (DLSA)",
            helpline="15100 (NALSA Free Legal Aid)",
            auth_url="https://nalsa.gov.in/",
            chips=["police_arrest_questioning", "police_fir_refused"],
            notice_en=(
                "Subject: Written Undertaking to Cooperate with Investigation — Reference [FIR/Complaint No.]\n\n"
                "To [Station House Officer / Investigating Officer],\n\n"
                "I have come to know of a complaint/FIR against me. I am a law-abiding citizen residing at [Address] and undertake "
                "to appear and cooperate fully with the investigation upon formal written notice under BNSS Section 35(3), while "
                "seeking appropriate legal remedies before the Court.\n\n"
                "Sincerely,\n[Your Name]\n[Phone / Date]"
            ),
            notice_hi=(
                "विषय: जांच में पूर्ण सहयोग का लिखित आश्वासन — संदर्भ [FIR/शिकायत नं.]\n\n"
                "सेवा में [थाना प्रभारी / जांच अधिकारी],\n\n"
                "मुझे अपने विरुद्ध शिकायत/FIR की जानकारी मिली है। मैं [पता] का निवासी हूं और जांच में पूर्ण सहयोग करने के लिए तैयार हूं। "
                "कृपया BNSS धारा 35(3) के तहत विधिवत लिखित नोटिस जारी करें।\n\n"
                "भवदीय,\n[आपका नाम]\n[मोबाइल / दिनांक]"
            ),
        ),
        make_card(
            card_id="police-seized-vehicle-phone-release",
            category="police",
            jurisdiction="IN",
            title_en="Releasing Vehicle, Mobile Phone, or Laptop Seized by Police",
            title_hi="पुलिस द्वारा जब्त गाड़ी, मोबाइल फोन या लैपटॉप वापस छुड़ाने (सुपुर्दगी) की प्रक्रिया",
            sit_en=[
                "Police seized my bike or car in an accident or case and refuse to return it",
                "Police took my mobile phone or laptop during investigation and are keeping it for months",
                "How to get superdari release order from Magistrate for seized vehicle",
                "Traffic police or local thana seized vehicle and is delaying release",
                "My phone was taken as witness evidence and police won't give it back",
                "What is the BNSS section replacing CrPC 451 and 457 for property release",
                "Police keeping seized scooter in open rain ruining it",
                "How to apply in court to release seized bike or phone",
            ],
            sit_hi=[
                "एक्सीडेंट या किसी केस में पुलिस ने मेरी बाइक/कार जब्त कर ली है और वापस नहीं दे रही",
                "पुलिस ने जांच के नाम पर मेरा मोबाइल फोन या लैपटॉप महीनों से थाने में रख लिया है",
                "थाने में जब्त गाड़ी को कोर्ट से सुपुर्दगी (Superdari) पर कैसे छुड़ाएं",
                "police ne bike / car / mobile seize kar liya hai, wapas kaise milega",
                "thana wale vehicle release nahi kar rahe hain, court me application kaise dein",
                "गवाह के तौर पर पुलिस ने फोन ले लिया और अब लौटा नहीं रही",
                "CrPC 451/457 की जगह नए कानून BNSS में जब्त संपत्ति छुड़ाने की धारा क्या है",
                "police seized property release order from magistrate",
            ],
            act="Bharatiya Nagarik Suraksha Sanhita (BNSS), 2023",
            section="Sections 497 & 503 (replaces CrPC 451 & 457)",
            passage=(
                "When any property is produced before or seized by police during investigation, the Court may make "
                "such order as it thinks fit for the proper custody or delivery of such property to the person "
                "entitled to the possession thereof upon executing a bond (superdari)."
            ),
            url="https://www.indiacode.nic.in/",
            plain_en=(
                "Police cannot keep your vehicle, phone, or laptop indefinitely at the police station—Supreme Court "
                "(Sunderbhai Ambalal Desai) directs prompt release so vehicles don't rot in custody. File a Superdari "
                "application before the jurisdictional Magistrate under BNSS Section 497 (if produced in court) or 503 (if not yet produced)."
            ),
            plain_hi=(
                "पुलिस आपकी गाड़ी, फोन या लैपटॉप को अनिश्चितकाल तक थाने में सड़ाने के लिए नहीं रख सकती। आप संबंधित "
                "मजिस्ट्रेट की अदालत में BNSS धारा 497 या 503 (पहले CrPC 451/457) के तहत सुपुर्दगी (Superdari) का "
                "आवेदन देकर अपनी संपत्ति छुड़ा सकते हैं।"
            ),
            limits_en=(
                "Release conditions (indemnity bond, photographs, or forensic imaging copy for phones) are decided by the Magistrate."
            ),
            limits_hi=(
                "सुपुर्दगी की शर्तें (मुचलका, फोटो या फॉरेंसिक कॉपी) मजिस्ट्रेट द्वारा तय की जाती हैं।"
            ),
            replaced=True,
            replaces="CrPC Sections 451 & 457",
            effective_from="2024-07-01",
            status_note_en="BNSS Sections 497 and 503 replaced CrPC Sections 451 and 457 from 1 July 2024.",
            status_note_hi="1 जुलाई 2024 से BNSS धारा 497 व 503 ने CrPC धारा 451 व 457 का स्थान लिया है।",
            ev_en=[
                "Police seizure memo (Panchnama) copy",
                "Vehicle RC, insurance, Driving Licence (for vehicles) or IMEI invoice (for phone/laptop)",
                "FIR number and Police Station details",
                "ID proof for furnishing Superdari bond",
            ],
            ev_hi=[
                "पुलिस जब्ती मेमो (पंचनामा) की कॉपी",
                "गाड़ी की RC, बीमा, लाइसेंस या फोन/लैपटॉप का IMEI बिल",
                "FIR नंबर और संबंधित थाने का नाम",
                "सुपुर्दगी बॉन्ड के लिए पहचान पत्र",
            ],
            steps_en=[
                "Collect the seizure memo (Panchnama) and FIR/Station Diary number from the police station.",
                "File a Superdari application before the jurisdictional Judicial Magistrate under BNSS Sec 497 / 503 with RC or purchase bill.",
                "Once the Magistrate issues the release order (Robkar) and bond is verified, present it at the police station to collect your item.",
            ],
            steps_hi=[
                "थाने से जब्ती मेमो (पंचनामा) और FIR/रोजनामचा नंबर प्राप्त करें।",
                "संबंधित मजिस्ट्रेट की अदालत में RC या बिल के साथ BNSS धारा 497/503 के तहत सुपुर्दगी आवेदन दें।",
                "कोर्ट का रिलीज ऑर्डर (रोबकार) मिलने पर थाने में दिखाकर गाड़ी या फोन वापस प्राप्त करें।",
            ],
            auth_en="Jurisdictional Judicial Magistrate Court / DLSA Legal Aid",
            auth_hi="संबंधित न्यायिक मजिस्ट्रेट न्यायालय / DLSA विधिक सहायता",
            helpline="15100 (NALSA Free Legal Aid)",
            auth_url="https://services.ecourts.gov.in/",
            chips=["police_arrest_questioning"],
            notice_en=(
                "Subject: Request for Seizure Memo Copy & Forensic Imaging Status — [FIR / DD No.]\n\n"
                "To [Station House Officer, Police Station],\n\n"
                "My [Vehicle Reg No. / Mobile IMEI] was seized on [Date] under [FIR/DD No.]. Kindly provide a copy of the seizure memo "
                "and submit your status report promptly to the Hon'ble Magistrate Court so I may seek release on Superdari under BNSS Sec 497/503.\n\n"
                "Sincerely,\n[Your Name]\n[Phone / Date]"
            ),
            notice_hi=(
                "विषय: जब्ती मेमो (पंचनामा) की प्रति व कोर्ट रिपोर्ट भेजने का अनुरोध — [FIR/DD नं.]\n\n"
                "सेवा में [थाना प्रभारी, पुलिस स्टेशन],\n\n"
                "दिनांक [तारीख] को मेरा [वाहन नंबर / मोबाइल IMEI] जब्त किया गया। कृपया मुझे जब्ती मेमो की प्रति दें और माननीय मजिस्ट्रेट "
                "न्यायालय में रिपोर्ट प्रेषित करें ताकि BNSS धारा 497/503 के तहत सुपुर्दगी पर इसे छुड़ाया जा सके।\n\n"
                "भवदीय,\n[आपका नाम]\n[मोबाइल / दिनांक]"
            ),
        ),
        make_card(
            card_id="police-women-night-arrest-rule",
            category="police",
            jurisdiction="IN",
            title_en="Women's Protection Against Night Arrest & Questioning Rights",
            title_hi="महिलाओं को सूर्यास्त के बाद गिरफ्तारी से सुरक्षा व पूछताछ के अधिकार",
            sit_en=[
                "Police came at 10 PM at night to arrest a woman without a lady officer or Magistrate order",
                "Can police call a woman to police station late at night for questioning",
                "Male policemen tried to detain a woman after sunset",
                "Police calling my wife or sister to thana for witness questioning",
                "What are women's legal rights during police arrest or search in India",
                "Lady constable not present while police tried to arrest woman",
                "Can police arrest a woman after sunset without exceptional Magistrate permission",
                "Police harassing female family member at night at home",
            ],
            sit_hi=[
                "रात 10 बजे पुलिस बिना महिला सिपाही या मजिस्ट्रेट के आदेश के महिला को गिरफ्तार करने आ गई",
                "क्या पुलिस किसी महिला को रात में पूछताछ के लिए थाने बुला सकती है",
                "सूर्यास्त के बाद पुरुष पुलिसकर्मी महिला को हिरासत में लेने की कोशिश कर रहे हैं",
                "raat me police mahila ko giraftar karne aayi hai bina magistrate order ke",
                "kya police mahila ko thane bula sakti hai ya ghar par hi poochtach hogi",
                "बिना महिला पुलिस अधिकारी के महिला की तलाशी या गिरफ्तारी की जा रही है",
                "सूर्यास्त के बाद और सूर्योदय से पहले महिला की गिरफ्तारी पर रोक का कानून",
                "mahila gawah ko poochtach ke liye thane bulana mana hai kya",
            ],
            act="Bharatiya Nagarik Suraksha Sanhita (BNSS), 2023",
            section="Sections 43(5), 49 & 179(1) (replaces CrPC 46(4) & 160(1))",
            passage=(
                "Save in exceptional circumstances, no woman shall be arrested after sunset and before sunrise, and "
                "where such exceptional circumstances exist, the woman police officer shall, by making a written "
                "report, obtain the prior permission of the Magistrate. Further, no woman shall be required to attend "
                "at any place other than the place in which she resides for witness questioning."
            ),
            url="https://www.indiacode.nic.in/",
            plain_en=(
                "Under BNSS Section 43(5) (formerly CrPC 46(4)), a woman cannot normally be arrested between sunset and "
                "sunrise unless a woman police officer obtains prior written permission from a Judicial Magistrate in "
                "exceptional circumstances. Also, under BNSS 179(1), women witnesses cannot be forced to visit a police station."
            ),
            plain_hi=(
                "BNSS धारा 43(5) (पहले CrPC 46(4)) के तहत, विशेष परिस्थितियों में मजिस्ट्रेट की पूर्व लिखित अनुमति और "
                "महिला पुलिस अधिकारी के बिना किसी महिला को सूर्यास्त के बाद और सूर्योदय से पहले गिरफ्तार नहीं किया जा सकता। "
                "साथ ही धारा 179(1) के अनुसार महिला को गवाही के लिए थाने नहीं बुलाया जा सकता।"
            ),
            limits_en=(
                "Magistrates may grant prior written permission in exceptional urgent cases; call 112/181 immediately if "
                "unlawful night detention is attempted."
            ),
            limits_hi=(
                "असाधारण मामलों में मजिस्ट्रेट लिखित अनुमति दे सकते हैं; अवैध रात्रि गिरफ्तारी की स्थिति में तुरंत 112/181 पर कॉल करें।"
            ),
            replaced=True,
            replaces="CrPC Sections 46(4) & 160(1)",
            effective_from="2024-07-01",
            status_note_en="BNSS Sections 43(5) and 179(1) replaced CrPC Sections 46(4) and 160(1) from 1 July 2024.",
            status_note_hi="1 जुलाई 2024 से BNSS धारा 43(5) व 179(1) ने CrPC धारा 46(4) व 160(1) का स्थान लिया है।",
            ev_en=[
                "Time-stamped video/CCTV or witness record if police arrive at night",
                "Badge numbers/names of officers and copy of any notice or Magistrate permission",
                "112 / 181 call log if emergency helpline was contacted",
                "Written complaint to SP/DCP and State Women's Commission",
            ],
            ev_hi=[
                "यदि पुलिस रात में आए तो समय सहित वीडियो/CCTV या गवाहों का विवरण",
                "पुलिसकर्मियों के नाम/बैज नंबर और किसी लिखित आदेश की कॉपी",
                "112 या 181 पर की गई कॉल का विवरण",
                "SP/DCP और महिला आयोग को भेजी गई लिखित शिकायत",
            ],
            steps_en=[
                "Politely ask whether a woman officer is present and ask to inspect the Magistrate's prior written permission under BNSS Sec 43(5).",
                "If unlawful night arrest or harassment is attempted, call 112 and 181 (Women Helpline) immediately so a record is logged.",
                "If a woman is summoned merely for questioning as a witness, cite BNSS Sec 179(1) in writing requesting questioning at her residence.",
            ],
            steps_hi=[
                "विनम्रता से महिला पुलिस अधिकारी की मौजूदगी व BNSS धारा 43(5) के तहत मजिस्ट्रेट की लिखित अनुमति दिखाने को कहें।",
                "अवैध गिरफ्तारी या दबाव होने पर तुरंत 112 व 181 (महिला हेल्पलाइन) पर कॉल करें।",
                "यदि गवाही के लिए थाने बुलाया जाए, तो BNSS धारा 179(1) का हवाला देकर घर पर ही बयान दर्ज करने का लिखित अनुरोध करें।",
            ],
            auth_en="Emergency 112 / Women Helpline 181 / SP or DCP / National Commission for Women",
            auth_hi="आपातकाल 112 / महिला हेल्पलाइन 181 / SP-DCP / राष्ट्रीय महिला आयोग",
            helpline="181 / 112 / 7827170170",
            auth_url="https://ncw.nic.in/",
            chips=["police_arrest_questioning"],
            notice_en=(
                "Subject: Request for Questioning at Residence under BNSS Sec 179(1) / Compliance with BNSS Sec 43(5)\n\n"
                "To [Station House Officer / Investigating Officer],\n\n"
                "With reference to notice/call dated [Date], [Name] is a woman residing at [Address]. Under Section 179(1) of BNSS, 2023, "
                "no woman shall be required to attend at any place other than her residence for questioning. Further, Section 43(5) prohibits night "
                "arrest without exceptional prior Magistrate order. Kindly record any statement at her residence during daytime in presence of family.\n\n"
                "Sincerely,\n[Your Name]\n[Phone / Date]"
            ),
            notice_hi=(
                "विषय: BNSS धारा 179(1) के अंतर्गत निवास स्थान पर ही बयान दर्ज करने का अनुरोध\n\n"
                "सेवा में [थाना प्रभारी / जांच अधिकारी],\n\n"
                "दिनांक [तारीख] के संदर्भ में, [महिला का नाम] निवासी [पता] हैं। BNSS, 2023 की धारा 179(1) के तहत किसी महिला को "
                "गवाही/पूछताछ के लिए निवास स्थान से बाहर नहीं बुलाया जा सकता। कृपया दिन के समय घर पर ही बयान दर्ज करें।\n\n"
                "भवदीय,\n[आपका नाम]\n[मोबाइल / दिनांक]"
            ),
        ),
        make_card(
            card_id="police-passport-police-verification-delay",
            category="police",
            jurisdiction="IN",
            title_en="Passport Police Verification Stuck, Delayed, or Bribe Demanded",
            title_hi="पासपोर्ट पुलिस वेरिफिकेशन अटकने, देरी होने या रिश्वत मांगने पर शिकायत",
            sit_en=[
                "Local constable is delaying my passport police verification and hinting for bribe",
                "Passport status shows pending for police verification for over 2 months",
                "Police submitted adverse report arbitrarily even though I live at that address",
                "Constable asking for illegal money to clear passport verification",
                "Passport stuck at SP office after police verification completed",
                "Where to complain if passport police verification is delayed beyond 21 days",
                "Police demanding irrelevant documents or bribe for passport report",
                "My job visa is getting delayed because police verification is pending",
            ],
            sit_hi=[
                "लोकल पुलिस वाला पासपोर्ट वेरिफिकेशन रोककर रिश्वत का इशारा कर रहा है",
                "दो महीने से मेरा पासपोर्ट पुलिस वेरिफिकेशन पर अटका हुआ है",
                "सही पते पर रहने के बाद भी पुलिस ने गलत एडवर्स रिपोर्ट लगा दी",
                "passport police verification me constable paise maang raha hai",
                "2 mahine se passport verification pending hai, kahan complain karein",
                "पुलिस वेरिफिकेशन पूरा होने के बाद भी SP ऑफिस से रिपोर्ट आगे नहीं बढ़ रही",
                "वीजा/नौकरी में देरी हो रही है क्योंकि पासपोर्ट वेरिफिकेशन लटका है",
                "passport adverse police report ko kaise challenge karein",
            ],
            act="Passports Act, 1967 & Prevention of Corruption Act, 1988 + CPGRAMS Citizen Charter",
            section="MEA Citizen Charter (21-Day Verification) & Sec 7 PC Act",
            passage=(
                "Under the Ministry of External Affairs Passport Seva Citizen Charter, police verification reports "
                "are targeted within 21 days; demanding any gratification for performing official duty is an offence "
                "under Section 7 of the Prevention of Corruption Act, 1988."
            ),
            url="https://passportindia.gov.in/",
            plain_en=(
                "Passport police verification should ordinarily be completed within 21 days. Never pay a bribe—if "
                "delayed or if an arbitrary adverse report is filed, escalate to the District SP/DCP Passport Cell, "
                "Regional Passport Office (RPO), CPGRAMS (pgportal.gov.in), or State Anti-Corruption Bureau if bribed."
            ),
            plain_hi=(
                "पासपोर्ट पुलिस वेरिफिकेशन सामान्यतः 21 दिनों में पूरा होना चाहिए। कभी भी रिश्वत न दें—देरी या गलत "
                "रिपोर्ट पर जिला SP/DCP पासपोर्ट सेल, क्षेत्रीय पासपोर्ट कार्यालय (RPO) और CPGRAMS (pgportal.gov.in) "
                "पर शिकायत दर्ज करें; रिश्वत मांगने पर एंटी-करप्शन ब्यूरो (1064) को सूचित करें।"
            ),
            limits_en=(
                "Pending criminal court cases require court permission (NOC) under Passports Act Section 6(2)(f) / GSR 570(E)."
            ),
            limits_hi=(
                "यदि कोई आपराधिक मामला न्यायालय में लंबित है, तो पासपोर्ट के लिए कोर्ट की अनुमति (NOC) आवश्यक होती है।"
            ),
            ev_en=[
                "Passport File Number and submission receipt from Passport Seva Kendra",
                "Online status tracker screenshots showing dates of police dispatch/pending days",
                "Address proof (Aadhaar, utility bill, registered rent agreement) shown during verification",
                "Call/audio/message proof if any bribe was demanded",
            ],
            ev_hi=[
                "पासपोर्ट फाइल नंबर और पासपोर्ट सेवा केंद्र की रसीद",
                "ऑनलाइन स्टेटस ट्रैकर का स्क्रीनशॉट जिसमें देरी के दिन दिखें",
                "पते का प्रमाण (आधार, बिजली बिल या रजिस्टर्ड रेंट एग्रीमेंट)",
                "रिश्वत मांगने पर कॉल/मैसेज का कोई प्रमाण",
            ],
            steps_en=[
                "Visit or email the District SP/DCP Passport Verification Cell with your File Number and address proof.",
                "File a grievance on CPGRAMS (pgportal.gov.in -> Ministry of External Affairs / State Home Dept) and Passport Seva Grievance.",
                "If a bribe is demanded, report to the State Anti-Corruption Bureau / Vigilance helpline (1064 in most states) or CBI ACB.",
            ],
            steps_hi=[
                "फाइल नंबर व पते के सबूत के साथ जिला SP/DCP पासपोर्ट सेल में लिखित शिकायत दें।",
                "CPGRAMS (pgportal.gov.in) और Passport Seva शिकायत पोर्टल पर ऑनलाइन शिकायत दर्ज करें।",
                "यदि रिश्वत मांगी जा रही है, तो राज्य एंटी-करप्शन ब्यूरो / विजिलेंस हेल्पलाइन (1064) पर रिपोर्ट करें।",
            ],
            auth_en="Regional Passport Office (RPO) / District SP Passport Cell / CPGRAMS / ACB (1064)",
            auth_hi="क्षेत्रीय पासपोर्ट कार्यालय (RPO) / जिला SP पासपोर्ट सेल / CPGRAMS / ACB (1064)",
            helpline="1800-258-1800 / 1064",
            auth_url="https://pgportal.gov.in/",
            time_days=21,
            time_note_en="Standard Passport Seva Citizen Charter target for police verification is 21 days.",
            time_note_hi="पासपोर्ट सेवा नागरिक चार्टर के अनुसार पुलिस वेरिफिकेशन का मानक समय 21 दिन है।",
            chips=["police_fir_refused"],
            notice_en=(
                "Subject: Urgent Grievance for Delayed / Adverse Passport Police Verification — File No. [File Number]\n\n"
                "To [Superintendent of Police / Regional Passport Officer],\n\n"
                "My passport application (File No. [File Number]) submitted on [Date] has been pending police verification for over 21 days "
                "[or received an inaccurate adverse report despite valid residence proof]. Attached are my residence documents. Kindly expedite "
                "re-verification and update the report on the Passport Seva portal.\n\n"
                "Sincerely,\n[Your Name]\n[Phone / Date]"
            ),
            notice_hi=(
                "विषय: पासपोर्ट पुलिस वेरिफिकेशन में अत्यधिक देरी / गलत रिपोर्ट पर शिकायत — फाइल नं. [फाइल नंबर]\n\n"
                "सेवा में [पुलिस अधीक्षक / क्षेत्रीय पासपोर्ट अधिकारी],\n\n"
                "मेरा पासपोर्ट आवेदन (फाइल नं. [फाइल नंबर], दिनांक [तारीख]) 21 दिनों से अधिक समय से पुलिस वेरिफिकेशन के लिए लंबित है "
                "[अथवा सही पते के बावजूद गलत रिपोर्ट लगी है]। कृपया संलग्न दस्तावेजों के आधार पर शीघ्र रिपोर्ट अपडेट कराएं।\n\n"
                "भवदीय,\n[आपका नाम]\n[मोबाइल / दिनांक]"
            ),
        ),
    ],
    "05_criminal.json": [
        make_card(
            card_id="criminal-defamation-online-reputation",
            category="criminal",
            jurisdiction="IN",
            title_en="False Public Accusations & Online Defamation (BNS 356)",
            title_hi="झूठे आरोप लगाकर बदनामी और ऑनलाइन मानहानि (BNS धारा 356)",
            sit_en=[
                "Someone posted false allegations against me on WhatsApp groups and Instagram ruining my reputation",
                "Ex-colleague or competitor is spreading fake criminal accusations to my clients",
                "Neighbor put defamatory banners or circulated fake scandal messages in society group",
                "Someone wrote fake defamatory Google reviews accusing my shop of fraud",
                "False accusations shared publicly on Facebook or X to destroy my career",
                "What is the new BNS section replacing IPC 499 and 500 defamation",
                "Can I send a legal defamation notice and file a complaint for online libel",
                "Person circulating edited chats to malign my character in office",
            ],
            sit_hi=[
                "किसी ने व्हाट्सएप ग्रुप या इंस्टाग्राम पर मेरे खिलाफ झूठे आरोप डालकर बदनामी की है",
                "पुराना सहकर्मी या विरोधी मेरे ग्राहकों को झूठे आरोप भेजकर मेरी छवि खराब कर रहा है",
                "सोसायटी ग्रुप में किसी ने मेरे चरित्र पर झूठे और अपमानजनक मैसेज फैलाए हैं",
                "koi social media ya WhatsApp group par jhoothi badnami aur defamation kar raha hai",
                "IPC 499 aur 500 ki jagah naye kanoon BNS me defamation ki kaunsi dhara hai",
                "ऑनलाइन झूठे रिव्यू या पोस्ट डालकर मेरे व्यवसाय की छवि धूमिल की जा रही है",
                "मानहानि का लीगल नोटिस कैसे भेजें और कोर्ट में शिकायत कैसे करें",
                "fake allegations post karke meri reputation kharab ki ja rahi hai",
            ],
            act="Bharatiya Nyaya Sanhita (BNS), 2023",
            section="Section 356 (replaces IPC Sections 499 & 500)",
            passage=(
                "Whoever, by words either spoken or intended to be read, or by signs or by visible representations, "
                "makes or publishes any imputation concerning any person intending to harm, or knowing or having reason "
                "to believe that such imputation will harm, the reputation of such person, commits defamation."
            ),
            url="https://www.indiacode.nic.in/",
            plain_en=(
                "Criminal defamation is a non-cognizable offence under BNS Section 356 (formerly IPC 499/500), meaning "
                "you usually file a private criminal complaint before a Judicial Magistrate (rather than an FIR), "
                "and you can also sue for civil damages/injunction or request platform takedown under IT Rules."
            ),
            plain_hi=(
                "मानहानि BNS धारा 356 (पहले IPC 499/500) के तहत एक गैर-संज्ञेय अपराध है, जिसके लिए आप सीधे न्यायिक "
                "मजिस्ट्रेट के समक्ष आपराधिक शिकायत या सिविल न्यायालय में हर्जाने/रोक (injunction) का मुकदमा दायर कर "
                "सकते हैं और सोशल मीडिया प्लेटफॉर्म से पोस्ट हटाने की मांग कर सकते हैं।"
            ),
            limits_en=(
                "Truthful statements made in good faith for public good and fair comment fall under statutory exceptions "
                "in BNS Section 356(1)-(10)."
            ),
            limits_hi=(
                "जनहित में सद्भावना से कही गई सत्य बातें BNS धारा 356 के अपवादों के अंतर्गत आती हैं।"
            ),
            replaced=True,
            replaces="IPC Sections 499 & 500",
            effective_from="2024-07-01",
            status_note_en="BNS Section 356 replaced IPC Sections 499 and 500 from 1 July 2024 (adding community service punishment).",
            status_note_hi="1 जुलाई 2024 से BNS धारा 356 ने IPC धारा 499 व 500 का स्थान लिया है।",
            ev_en=[
                "Full URLs, screenshots, and screen recordings of defamatory posts/messages with timestamps",
                "Witness statements from third parties who read the post and whose estimation lowered",
                "IT Act Sec 63 BSA (electronic evidence) preservation of original post/device",
                "Copy of formal Cease-and-Desist / Legal Notice with delivery proof",
            ],
            ev_hi=[
                "मानहानिकारक पोस्ट/मैसेज के URL, स्क्रीनशॉट व तारीख सहित स्क्रीन रिकॉर्डिंग",
                "उन लोगों की गवाही जिन्होंने पोस्ट पढ़ी",
                "इलेक्ट्रॉनिक सबूत (मूल डिवाइस व चैट सुरक्षित रखें)",
                "भेजे गए लीगल नोटिस (Cease & Desist) की प्रति",
            ],
            steps_en=[
                "Preserve timestamped screenshots and URLs immediately before the poster deletes them.",
                "Send a written Cease-and-Desist notice demanding immediate deletion and apology; also report the URL to the platform's Grievance Officer.",
                "If unaddressed, file a private complaint under BNS Sec 356 before the Magistrate or a civil defamation/injunction suit.",
            ],
            steps_hi=[
                "पोस्ट डिलीट होने से पहले तुरंत तारीख व URL सहित स्क्रीनशॉट/रिकॉर्डिंग सहेज लें।",
                "लिखित नोटिस भेजकर पोस्ट हटाने व माफी मांगने को कहें और प्लेटफॉर्म के शिकायत अधिकारी को रिपोर्ट करें।",
                "कार्रवाई न होने पर मजिस्ट्रेट कोर्ट में BNS धारा 356 की शिकायत या सिविल कोर्ट में हर्जाने का केस दायर करें।",
            ],
            auth_en="Judicial Magistrate Court (BNS 356) / Civil Court / Platform Grievance Officer",
            auth_hi="न्यायिक मजिस्ट्रेट न्यायालय (BNS 356) / सिविल कोर्ट / प्लेटफॉर्म शिकायत अधिकारी",
            helpline="15100 / 1930 (if cyber impersonation)",
            auth_url="https://services.ecourts.gov.in/",
            time_years=3.0,
            time_note_en="Civil defamation suit limitation is 1 year from publication; criminal defamation limitation under BNSS Sec 514 is 3 years.",
            time_note_hi="सिविल मानहानि वाद की समयसीमा 1 वर्ष और आपराधिक शिकायत की समयसीमा 3 वर्ष है।",
            chips=["criminal_money_or_threat"],
            notice_en=(
                "Subject: Cease & Desist Notice for Defamation under BNS Section 356\n\n"
                "To [Recipient Name],\n\n"
                "On [Date], you published false and defamatory statements against me on [Platform/Group] alleging [Summary]. "
                "These imputations are baseless and constitute defamation under Section 356 of the Bharatiya Nyaya Sanhita, 2023. "
                "Kindly delete the content and issue a written retraction within 48 hours, failing which I will initiate civil and criminal proceedings.\n\n"
                "Sincerely,\n[Your Name]\n[Phone / Date]"
            ),
            notice_hi=(
                "विषय: BNS धारा 356 के अंतर्गत मानहानि रोकने (Cease & Desist) का नोटिस\n\n"
                "सेवा में [प्राप्तकर्ता का नाम],\n\n"
                "दिनांक [तारीख] को आपने [प्लेटफॉर्म/ग्रुप] पर मेरे विरुद्ध झूठे व अपमानजनक आरोप प्रकाशित किए हैं, जो BNS, 2023 की धारा 356 "
                "के अंतर्गत मानहानि है। कृपया 48 घंटे के भीतर पोस्ट हटाएं व लिखित खेद प्रकट करें, अन्यथा मुझे कानूनी कार्रवाई करनी होगी।\n\n"
                "भवदीय,\n[आपका नाम]\n[मोबाइल / दिनांक]"
            ),
        ),
        make_card(
            card_id="criminal-road-accident-hit-and-run",
            category="criminal",
            jurisdiction="IN",
            title_en="Road Accident Injury, Hit-and-Run FIR & MACT Compensation",
            title_hi="सड़क दुर्घटना, हिट-एंड-रन FIR व मोटर एक्सीडेंट क्लेम (MACT)",
            sit_en=[
                "A speeding car hit my bike and fled the scene leaving me injured",
                "Family member died or was injured in a hit and run road accident",
                "How to file FIR and claim compensation in motor accident tribunal MACT",
                "Car driver caused rash driving injury and refuses hospital expenses",
                "Hit and run vehicle not traced, how to claim government solatium compensation",
                "Police delaying road accident FIR and medical MLC copy",
                "What is the new BNS section replacing IPC 279 and 304A rash driving",
                "Good Samaritan helped accident victim and fears police harassment",
            ],
            sit_hi=[
                "एक तेज रफ्तार कार ने मेरी बाइक को टक्कर मार दी और ड्राइवर भाग गया",
                "हिट एंड रन सड़क हादसे में परिवार के सदस्य को गंभीर चोट या मृत्यु हुई है",
                "सड़क दुर्घटना के बाद MACT ट्रिब्यूनल में मुआवजे का क्लेम कैसे करें",
                "hit and run accident me gaadi ka number nahi mila toh muavza kaise milega",
                "road accident FIR aur MACT compensation claim process",
                "तेज और लापरवाही से गाड़ी चलाने वाले के खिलाफ कौन सी BNS धारा लगती है",
                "हिट एंड रन मामले में अज्ञात वाहन से मुआवजा योजना क्या है",
                "accident me madad karne wale Good Samaritan ko police pareshan kar sakti hai kya",
            ],
            act="Bharatiya Nyaya Sanhita (BNS), 2023 & Motor Vehicles Act, 1988",
            section="BNS Sec 281 & 106 + MV Act Sec 161 & 166",
            passage=(
                "Rash driving on a public way is punishable under BNS Section 281 (replaces IPC 279), and causing "
                "death by rash or negligent act under BNS Section 106 (replaces IPC 304A). Under Motor Vehicles Act "
                "Sections 161 & 166, victims can claim Solatium (untraced hit-and-run) or MACT compensation."
            ),
            url="https://morth.nic.in/",
            plain_en=(
                "Seek emergency treatment first (Golden Hour cashless rules & Good Samaritan protection under MV Act "
                "Sec 134A protect helpers from harassment). Register an FIR promptly, collect the Medico-Legal Case (MLC) "
                "and Detailed Accident Report (DAR), and file before the Motor Accidents Claims Tribunal (MACT) within 6 months (or District Collector for untraced hit-and-run solatium)."
            ),
            plain_hi=(
                "सबसे पहले घायल का इलाज कराएं (मोटर वाहन अधिनियम धारा 134A के तहत मदद करने वाले Good Samaritan को पुलिस "
                "उत्पीड़न से सुरक्षा है)। तुरंत FIR दर्ज कराकर MLC व DAR रिपोर्ट लें, और 6 महीने के भीतर MACT ट्रिब्यूनल में "
                "(या अज्ञात वाहन होने पर जिला कलेक्टर के पास हिट-एंड-रन मुआवजा) दावा दायर करें।"
            ),
            limits_en=(
                "MACT claim limitation under amended MV Act Sec 166(3) is 6 months from accident date (check current judicial directions on condonation)."
            ),
            limits_hi=(
                "संशोधित मोटर वाहन अधिनियम धारा 166(3) के अंतर्गत MACT क्लेम की सामान्य समयसीमा 6 महीने है।"
            ),
            replaced=True,
            replaces="IPC Sections 279, 337, 338 & 304A",
            effective_from="2024-07-01",
            status_note_en="BNS Sections 281, 125, and 106 replaced IPC Sections 279, 337/338, and 304A from 1 July 2024.",
            status_note_hi="1 जुलाई 2024 से BNS धारा 281, 125 व 106 ने IPC धारा 279, 337/338 व 304A का स्थान लिया है।",
            ev_en=[
                "FIR copy, spot Panchnama, and Police Detailed Accident Report (DAR)",
                "Hospital MLC, discharge summary, medical bills, and disability certificate (if any)",
                "Offending vehicle number, RC/insurance details (or hit-and-run witness details)",
                "Income proof / salary slips / ITR of the injured or deceased victim for MACT calculation",
            ],
            ev_hi=[
                "FIR की कॉपी, घटनास्थल पंचनामा और पुलिस DAR रिपोर्ट",
                "अस्पताल की MLC, डिस्चार्ज समरी, मेडिकल बिल व दिव्यांगता प्रमाण पत्र",
                "टक्कर मारने वाले वाहन का नंबर व बीमा विवरण (या अज्ञात वाहन के गवाह)",
                "मुआवजा गणना के लिए घायल/मृतक की आय का प्रमाण",
            ],
            steps_en=[
                "Call 112/108 for ambulance & police; ensure MLC is recorded at the hospital.",
                "Ensure FIR is registered under BNS 281/125/106; obtain FIR copy & insurance details of the offending vehicle.",
                "File a MACT claim petition within 6 months (or Hit-and-Run Solatium Form I before District Claims Enquiry Officer if vehicle is untraced).",
            ],
            steps_hi=[
                "तुरंत 112/108 पर कॉल कर अस्पताल में इलाज व MLC दर्ज कराएं।",
                "BNS 281/125/106 में FIR दर्ज कराएं और वाहन व बीमा की कॉपी प्राप्त करें।",
                "6 महीने के भीतर MACT ट्रिब्यूनल में क्लेम (या अज्ञात वाहन होने पर जिला अधिकारी के पास हिट-एंड-रन मुआवजा फॉर्म) दायर करें।",
            ],
            auth_en="Emergency 112 / Motor Accidents Claims Tribunal (MACT) / District Collector (Hit & Run)",
            auth_hi="आपातकाल 112 / मोटर दुर्घटना दावा अधिकरण (MACT) / जिला कलेक्टर",
            helpline="112 / 108 / 15100",
            auth_url="https://services.ecourts.gov.in/",
            time_days=180,
            time_note_en="MV Act Sec 166(3) prescribes 6 months from the accident occurrence to file MACT claim.",
            time_note_hi="मोटर वाहन अधिनियम धारा 166(3) के अनुसार 6 महीने में MACT क्लेम दायर करें।",
            chips=["police_fir_refused", "criminal_money_or_threat"],
            notice_en=(
                "Subject: Request for Road Accident FIR Copy & Detailed Accident Report (DAR) — Incident [Date]\n\n"
                "To [Station House Officer, Police Station],\n\n"
                "Following the road accident on [Date] at [Location] involving [Vehicle Reg No. / Unknown Vehicle], kindly provide "
                "a certified copy of the FIR, MLC, seizure/inspection report, and Detailed Accident Report (DAR) for filing the MACT claim.\n\n"
                "Sincerely,\n[Your Name]\n[Phone / Date]"
            ),
            notice_hi=(
                "विषय: सड़क दुर्घटना FIR, MLC व DAR रिपोर्ट की प्रति देने का अनुरोध — घटना दिनांक [तारीख]\n\n"
                "सेवा में [थाना प्रभारी, पुलिस स्टेशन],\n\n"
                "दिनांक [तारीख] को [स्थान] पर हुई सड़क दुर्घटना (वाहन नं. [नंबर/अज्ञात]) के संबंध में MACT क्लेम दायर करने हेतु "
                "कृपया FIR, MLC और DAR रिपोर्ट की प्रमाणित प्रति उपलब्ध कराएं।\n\n"
                "भवदीय,\n[आपका नाम]\n[मोबाइल / दिनांक]"
            ),
        ),
        make_card(
            card_id="criminal-trespass-property-encroachment",
            category="criminal",
            jurisdiction="IN",
            title_en="Illegal House Trespass, Breaking Lock, or Land Encroachment",
            title_hi="ताला तोड़कर अवैध कब्जा या घर/जमीन में अनधिकृत प्रवेश (BNS 329)",
            sit_en=[
                "Someone broke the lock of my house while I was out of town and entered illegally",
                "Neighbor encroached on my plot and built a wall or boundary",
                "Goons entered my shop threatening my staff and refusing to leave",
                "Relative illegally occupied my locked ancestral flat by breaking padlock",
                "What is the new BNS section replacing IPC 441 and 448 house trespass",
                "Someone refuses to leave my property after permission ended",
                "Police say property trespass is a civil matter even though lock was broken",
                "How to stop illegal encroachment and trespass on private land",
            ],
            sit_hi=[
                "मेरे बाहर जाने पर किसी ने घर का ताला तोड़कर अवैध रूप से अंदर प्रवेश कर लिया",
                "पड़ोसी ने मेरी जमीन पर अवैध कब्जा करके दीवार खड़ी कर दी है",
                "कुछ लोग मेरी दुकान में घुसकर धमका रहे हैं और बाहर नहीं निकल रहे",
                "kisi ne mere makaan ka tala tod kar kabza kar liya hai",
                "IPC 441 aur 448 ki jagah naye kanoon BNS me house trespass ki dhara kya hai",
                "ताला तोड़कर घुसने के बावजूद पुलिस इसे सिविल मामला बताकर FIR नहीं लिख रही",
                "रिश्तेदार ने खाली पड़े फ्लैट का ताला तोड़कर सामान रख लिया है",
                "zameen ya ghar me illegal trespass ki police complaint kaise karein",
            ],
            act="Bharatiya Nyaya Sanhita (BNS), 2023 & Specific Relief Act, 1963",
            section="BNS Sec 329 & 332 (replaces IPC 441/447/448) + SRA Sec 6",
            passage=(
                "Whoever enters into or upon property in the possession of another with intent to commit an offence "
                "or to intimidate, insult or annoy any person in possession of such property, or lawfully remains "
                "there with such intent, commits criminal trespass (BNS Sec 329); breaking in is house-breaking (Sec 330)."
            ),
            url="https://www.indiacode.nic.in/",
            plain_en=(
                "While pure title disputes go to Civil Court, breaking a lock, forcible entry, or intimidation on "
                "property in your settled possession is a cognizable criminal offence under BNS Sections 329/330/332 "
                "(replaces IPC 441/447/448). You can also file a summary suit for restoration of possession under Specific Relief Act Sec 6 within 6 months."
            ),
            plain_hi=(
                "केवल मालिकाना हक का विवाद सिविल मामला होता है, लेकिन आपके कब्जे वाली संपत्ति का ताला तोड़ना या जबरन "
                "घुसना BNS धारा 329/330/332 (पहले IPC 441/448) के तहत संज्ञेय अपराध है। साथ ही 6 महीने के भीतर Specific "
                "Relief Act धारा 6 के तहत कब्जा वापसी का सिविल वाद भी दायर किया जा सकता है।"
            ),
            limits_en=(
                "Does not adjudicate underlying ownership/title disputes; civil injunction or Specific Relief Act suit is needed for title/possession decrees."
            ),
            limits_hi=(
                "यह मालिकाना हक तय नहीं करता; स्थायी रोक या कब्जे के लिए सिविल न्यायालय का आदेश आवश्यक होता है।"
            ),
            replaced=True,
            replaces="IPC Sections 441, 447 & 448",
            effective_from="2024-07-01",
            status_note_en="BNS Sections 329–332 replaced IPC Sections 441–448 from 1 July 2024.",
            status_note_hi="1 जुलाई 2024 से BNS धारा 329–332 ने IPC धारा 441–448 का स्थान लिया है।",
            ev_en=[
                "Sale deed, property tax/electricity bills, and photos proving prior settled possession",
                "Photos/videos of broken lock, damaged gate, or unauthorized construction",
                "CCTV footage and neighbor witness statements",
                "Written complaint to SHO / SP and 112 call log",
            ],
            ev_hi=[
                "रजिस्ट्री, बिजली बिल या टैक्स रसीद जो आपका पूर्व कब्जा साबित करे",
                "टूटे हुए ताले, गेट या अवैध निर्माण की फोटो/वीडियो",
                "CCTV फुटेज और पड़ोसियों के बयान",
                "थाने/SP को दी गई शिकायत और 112 कॉल का रिकॉर्ड",
            ],
            steps_en=[
                "Call 112 immediately if forcible break-in is happening right now; film the broken lock safely.",
                "File a written criminal complaint citing BNS Sec 329/330 (house-trespass / house-breaking), attaching prior possession proof.",
                "Simultaneously approach a Civil Court for an urgent temporary injunction and/or Specific Relief Act Sec 6 suit (within 6 months of dispossession).",
            ],
            steps_hi=[
                "यदि अभी ताला तोड़ा जा रहा है तो तुरंत 112 पर कॉल करें और सुरक्षित दूरी से वीडियो बनाएं।",
                "पूर्व कब्जे के सबूतों के साथ BNS धारा 329/330 के तहत लिखित FIR दर्ज कराएं।",
                "तत्काल रोक (Injunction) और 6 महीने के भीतर Specific Relief Act धारा 6 के तहत कब्जा वापसी का सिविल केस दायर करें।",
            ],
            auth_en="Police (112 / SHO / SP) & Civil Court (Injunction / SRA Sec 6)",
            auth_hi="पुलिस (112 / थाना प्रभारी / SP) व सिविल न्यायालय",
            helpline="112 / 15100",
            auth_url="https://services.ecourts.gov.in/",
            time_days=180,
            time_note_en="Summary suit for forcible dispossession under Specific Relief Act Section 6 must be filed within 6 months.",
            time_note_hi="Specific Relief Act धारा 6 के तहत जबरन बेदखली के विरुद्ध 6 महीने में वाद दायर करना आवश्यक है।",
            chips=["police_fir_refused", "criminal_money_or_threat"],
            notice_en=(
                "Subject: Criminal Complaint for House-Trespass & Breaking Lock under BNS Sec 329/330 — Property [Address]\n\n"
                "To [Station House Officer, Police Station],\n\n"
                "I am in lawful settled possession of [Property Address]. On [Date], [Name/Unknown persons] broke the lock/illegally entered "
                "the premises and threatened me. Enclosed are my electricity bill/possession proof and photos of the broken lock. Kindly register "
                "an FIR under BNS Sec 329/330 and take preventive action.\n\n"
                "Sincerely,\n[Your Name]\n[Phone / Date]"
            ),
            notice_hi=(
                "विषय: ताला तोड़कर अवैध प्रवेश (BNS धारा 329/330) की FIR दर्ज करने हेतु शिकायत — संपत्ति [पता]\n\n"
                "सेवा में [थाना प्रभारी, पुलिस स्टेशन],\n\n"
                "संपत्ति [पता] मेरे वैध कब्जे में है। दिनांक [तारीख] को [नाम] ने ताला तोड़कर अवैध रूप से प्रवेश किया व धमकी दी। "
                "पूर्व कब्जे के सबूत व टूटे ताले की फोटो संलग्न हैं। कृपया BNS धारा 329/330 के तहत FIR दर्ज करें।\n\n"
                "भवदीय,\n[आपका नाम]\n[मोबाइल / दिनांक]"
            ),
        ),
        make_card(
            card_id="criminal-forged-document-property-fraud",
            category="criminal",
            jurisdiction="IN",
            title_en="Forged Signature, Fake Sale Deed, or Fabricated Document Fraud",
            title_hi="फर्जी हस्ताक्षर, जाली रजिस्ट्री या नकली दस्तावेज बनाने की धोखाधड़ी (BNS 336/338)",
            sit_en=[
                "Someone forged my signature on a loan guarantee or rent agreement",
                "Fraudster sold my ancestral land using a fake power of attorney or forged sale deed",
                "Business partner fabricated fake invoices or forged cheque signatures",
                "Someone created a fake Aadhaar/PAN or forged NOC in my name",
                "What is the new BNS section replacing IPC 465, 467, and 468 forgery",
                "Fake agreement to sell filed in court using my forged signature",
                "Someone impersonated me at the sub-registrar office to register fake deed",
                "Forged resignation letter created by employer to deny dues",
            ],
            sit_hi=[
                "किसी ने लोन गारंटी या एग्रीमेंट पर मेरे नकली हस्ताक्षर (फर्जी साइन) कर दिए हैं",
                "धोखेबाज ने जाली पावर ऑफ अटॉर्नी या नकली रजिस्ट्री बनाकर मेरी जमीन बेच दी",
                "किसी ने मेरे नाम का फर्जी एनओसी या जाली दस्तावेज तैयार कर लिया है",
                "kisi ne mere forged signature se fake agreement ya sale deed bana li hai",
                "IPC 465, 467, 468 forgery ki jagah BNS me kaunsi dhara hai",
                "सब-रजिस्ट्रार ऑफिस में किसी और को खड़ा करके नकली बैनामा करा लिया गया",
                "कंपनी ने मेरा जाली इस्तीफा दिखाकर बकाया रोक लिया",
                "fake document aur jaali sign ki complaint kahan aur kaise karein",
            ],
            act="Bharatiya Nyaya Sanhita (BNS), 2023 & Specific Relief Act, 1963",
            section="BNS Sec 336, 338 & 340 (replaces IPC 465, 467, 468, 471)",
            passage=(
                "Making any false document or electronic record with intent to cause damage or injury, or to support "
                "any claim or title, is forgery under BNS Section 336; forgery of a valuable security, will, or "
                "authority to transfer property is punishable up to imprisonment for life under BNS Section 338."
            ),
            url="https://www.indiacode.nic.in/",
            plain_en=(
                "Forging signatures, sale deeds, wills, or electronic records is a serious criminal offence under BNS "
                "Sections 336/338/340 (replaces IPC 465/467/468/471). Report to Police/EOW for handwriting/thumbprint "
                "forensic comparison, and if it is a registered land deed, file a Civil Suit under Specific Relief Act Sec 31 for cancellation."
            ),
            plain_hi=(
                "जाली हस्ताक्षर, रजिस्ट्री, वसीयत या इलेक्ट्रॉनिक दस्तावेज बनाना BNS धारा 336/338/340 (पहले IPC 465/467/468/471) "
                "के तहत गंभीर अपराध है। पुलिस/EOW में फॉरेंसिक जांच हेतु FIR दर्ज कराएं, और जाली रजिस्ट्री रद्द कराने के लिए "
                "सिविल न्यायालय में Specific Relief Act धारा 31 का वाद दायर करें।"
            ),
            limits_en=(
                "Criminal courts punish forgery, while only a Civil Court can cancel a registered sale deed under Specific Relief Act Section 31."
            ),
            limits_hi=(
                "पंजीकृत जाली रजिस्ट्री को रद्द करने का अधिकार केवल सिविल न्यायालय (SRA धारा 31) के पास होता है।"
            ),
            replaced=True,
            replaces="IPC Sections 465, 467, 468 & 471",
            effective_from="2024-07-01",
            status_note_en="BNS Sections 336, 338, and 340 replaced IPC forgery provisions from 1 July 2024.",
            status_note_hi="1 जुलाई 2024 से BNS धारा 336, 338 व 340 ने IPC की जालसाजी धाराओं का स्थान लिया है।",
            ev_en=[
                "Copy of the suspected forged document / certified copy from Sub-Registrar office",
                "Original genuine signature samples (bank specimen, passport, old registered deeds)",
                "Alibi proof showing you were elsewhere on the execution date",
                "Written objection submitted to the Sub-Registrar / Bank / Authority",
            ],
            ev_hi=[
                "संदिग्ध जाली दस्तावेज या सब-रजिस्ट्रार ऑफिस से ली गई प्रमाणित प्रति",
                "आपके असली हस्ताक्षरों के पुराने प्रमाण (बैंक, पासपोर्ट, पुरानी रजिस्ट्री)",
                "दस्तावेज बनने की तारीख पर आपकी अन्यत्र उपस्थिति का प्रमाण",
                "संबंधित सब-रजिस्ट्रार या बैंक को दी गई लिखित आपत्ति",
            ],
            steps_en=[
                "Obtain a certified copy of the forged deed/document and immediately alert the Sub-Registrar or bank in writing.",
                "File a criminal complaint under BNS Sec 336/338/340 requesting forensic handwriting/biometric examination.",
                "For forged property deeds, file a Civil Suit for declaration and cancellation of the void instrument under Specific Relief Act Sec 31.",
            ],
            steps_hi=[
                "जाली दस्तावेज की प्रमाणित प्रति निकालें और तुरंत सब-रजिस्ट्रार या बैंक को लिखित आपत्ति दें।",
                "BNS धारा 336/338/340 के तहत FIR दर्ज कराकर हस्ताक्षर/अंगूठे की फॉरेंसिक जांच की मांग करें।",
                "जाली जमीन रजिस्ट्री रद्द कराने हेतु सिविल कोर्ट में Specific Relief Act धारा 31 का मुकदमा दायर करें।",
            ],
            auth_en="Police / Economic Offences Wing (EOW) & Civil Court (SRA Sec 31)",
            auth_hi="पुलिस / आर्थिक अपराध शाखा (EOW) व सिविल न्यायालय (SRA धारा 31)",
            helpline="112 / 15100",
            auth_url="https://services.ecourts.gov.in/",
            time_years=3.0,
            time_note_en="Civil suit to cancel a forged instrument generally has a 3-year limitation from when facts first become known (Art. 59 Limitation Act).",
            time_note_hi="जाली दस्तावेज रद्द कराने का सिविल वाद जानकारी होने के 3 वर्षों के भीतर दायर किया जाना चाहिए।",
            chips=["police_fir_refused", "criminal_money_or_threat"],
            notice_en=(
                "Subject: Criminal Complaint for Forgery & Use of Fabricated Document under BNS Sec 336/338/340\n\n"
                "To [Station House Officer / Sub-Registrar],\n\n"
                "It has come to my notice that [Accused Name] has fabricated a forged [Document Name] dated [Date] bearing my forged signature "
                "to defraud me of [Property/Money]. I have never executed this document. Kindly register an FIR under BNS Sec 336/338/340, "
                "refer the signature for FSL verification, and halt any mutation/transfer.\n\n"
                "Sincerely,\n[Your Name]\n[Phone / Date]"
            ),
            notice_hi=(
                "विषय: जाली हस्ताक्षर व फर्जी दस्तावेज बनाने (BNS धारा 336/338/340) की शिकायत\n\n"
                "सेवा में [थाना प्रभारी / सब-रजिस्ट्रार],\n\n"
                "मेरे संज्ञान में आया है कि [आरोपी का नाम] ने दिनांक [तारीख] को मेरे नकली हस्ताक्षर से एक जाली [दस्तावेज का नाम] "
                "तैयार किया है। मैंने ऐसा कोई दस्तावेज नहीं बनाया। कृपया BNS धारा 336/338/340 के तहत FIR दर्ज कर फॉरेंसिक जांच कराएं और कोई भी नामांतरण रोकें।\n\n"
                "भवदीय,\n[आपका नाम]\n[मोबाइल / दिनांक]"
            ),
        ),
    ],
    "06_cheque_money.json": [
        make_card(
            card_id="cheque-stop-payment-account-closed",
            category="cheque_money",
            jurisdiction="IN",
            title_en="Cheque Dishonoured Due to 'Stop Payment' or 'Account Closed'",
            title_hi="'स्टॉप पेमेंट' या 'खाता बंद' होने के कारण चेक बाउंस होने पर धारा 138 कार्रवाई",
            sit_en=[
                "Person gave me a cheque and then instructed bank to 'Stop Payment' to avoid paying",
                "Cheque bounced with return memo reason 'Account Closed' or 'Signature Differs'",
                "Does NI Act Section 138 still apply if drawer did stop payment instead of insufficient funds",
                "Drawer deliberately closed bank account after handing over post-dated cheque",
                "Bank returned cheque saying 'Refer to Drawer' or 'Payment Stopped by Drawer'",
                "Can I send a 30-day Section 138 notice for a stop-payment cheque bounce",
                "Cheque returned for signature mismatch by debtor deliberately",
                "Friend blocked cheque payment after receiving goods from me",
            ],
            sit_hi=[
                "सामने वाले ने चेक देने के बाद जानबूझकर बैंक में 'Stop Payment' करा दिया",
                "चेक बाउंस मेमो पर 'Account Closed' या 'Signature Differs' लिखकर चेक वापस आ गया",
                "क्या स्टॉप पेमेंट या खाता बंद होने पर भी NI Act धारा 138 का केस बनता है",
                "cheque bounce memo par payment stopped by drawer / account closed likha hai",
                "kya stop payment cheque par 138 ka notice bhej sakte hain",
                "देनदार ने पोस्ट-डेटेड चेक देने के बाद बैंक खाता ही बंद करवा दिया",
                "जानबूझकर गलत साइन करके चेक बाउंस कराया गया है",
                "goods dene ke baad buyer ne cheque stop payment karwa diya",
            ],
            act="Negotiable Instruments Act, 1881",
            section="Section 138 (SC settled interpretation)",
            passage=(
                "The Supreme Court (Modi Cements / Laxmi Dyechem) has settled that dishonour of a cheque on account "
                "of 'stop payment' instructions, 'account closed', or 'signature mismatch' attracts Section 138 of the "
                "Negotiable Instruments Act, 1881 equally, unless the drawer proves sufficient funds and non-liability."
            ),
            url="https://www.indiacode.nic.in/",
            plain_en=(
                "'Stop Payment', 'Account Closed', and 'Signature Differs' do NOT save the issuer from Section 138 "
                "prosecution. You must still send a written demand notice within 30 days of receiving the bank return "
                "memo, give 15 days to pay, and file in Magistrate Court within 1 month thereafter."
            ),
            plain_hi=(
                "'Stop Payment', 'Account Closed' या 'Signature Differs' लिखवाने से चेक देने वाला धारा 138 से बच नहीं "
                "सकता। सुप्रीम कोर्ट के अनुसार इन सभी मामलों में भी 30 दिनों के भीतर लिखित डिमांड नोटिस भेजकर 15 दिन का "
                "समय देना और भुगतान न होने पर 1 महीने में कोर्ट में शिकायत करना मान्य है।"
            ),
            limits_en=(
                "Strict statutory timelines apply: 30 days from return memo to send notice, 15 days waiting period, "
                "and 1 month to file complaint. Cheque must be for a legally enforceable debt."
            ),
            limits_hi=(
                "समयसीमा अत्यंत कठोर है: मेमो से 30 दिन में नोटिस, 15 दिन प्रतीक्षा, फिर 1 माह में केस। चेक वैध देनदारी के लिए होना चाहिए।"
            ),
            ev_en=[
                "Original dishonoured cheque and bank Return Memo showing 'Stop Payment' / 'Account Closed'",
                "Underlying invoice, agreement, or bank transfer proving legally enforceable debt",
                "Copy of 30-day legal demand notice",
                "Speed Post / Registered Post receipt and India Post tracking delivery report",
            ],
            ev_hi=[
                "मूल बाउंस चेक और बैंक रिटर्न मेमो ('Stop Payment' / 'Account Closed')",
                "लेन-देन साबित करने वाला बिल, एग्रीमेंट या बैंक ट्रांसफर",
                "30 दिनों के भीतर भेजे गए डिमांड नोटिस की प्रति",
                "स्पीड पोस्ट रसीद व डिलीवरी ट्रैकिंग रिपोर्ट",
            ],
            steps_en=[
                "Keep the original cheque and bank return memo safe; note the exact date you received the memo.",
                "Send a statutory Section 138 demand notice within 30 days by Registered/Speed Post giving 15 days to pay.",
                "If unpaid after 15 days of delivery, file a Section 138 complaint before the Judicial Magistrate within 30 days.",
            ],
            steps_hi=[
                "मूल चेक व बैंक रिटर्न मेमो संभालकर रखें और मेमो मिलने की तारीख नोट करें।",
                "मेमो मिलने के 30 दिनों के भीतर स्पीड पोस्ट से धारा 138 का नोटिस भेजकर 15 दिन का समय दें।",
                "15 दिन में भुगतान न होने पर अगले 1 महीने के भीतर मजिस्ट्रेट कोर्ट में केस दायर करें।",
            ],
            auth_en="Judicial Magistrate First Class (JMFC) / Metropolitan Magistrate Court",
            auth_hi="प्रथम श्रेणी न्यायिक मजिस्ट्रेट (JMFC) / मेट्रोपॉलिटन मजिस्ट्रेट कोर्ट",
            helpline="15100 (NALSA Free Legal Aid)",
            auth_url="https://services.ecourts.gov.in/",
            time_days=30,
            time_note_en="Send Section 138 notice within 30 days of receiving the bank return memo.",
            time_note_hi="बैंक रिटर्न मेमो मिलने के 30 दिनों के भीतर धारा 138 नोटिस भेजना अनिवार्य है।",
            chips=["cheque_stage_notice_or_court"],
            notice_en=(
                "Subject: Statutory Demand Notice under Section 138, NI Act, 1881 (Dishonour: Stop Payment / Account Closed)\n\n"
                "To [Drawer Name],\n\n"
                "Cheque No. [Cheque No.] dated [Date] for INR [Amount] issued by you towards [Debt/Invoice] was returned unpaid on [Memo Date] "
                "with remarks '[Stop Payment / Account Closed / Signature Differs]'. Under settled law, this attracts Section 138, NI Act, 1881. "
                "Kindly pay INR [Amount] within 15 days of receipt of this notice, failing which I will file a criminal complaint.\n\n"
                "Sincerely,\n[Your Name]\n[Phone / Date]"
            ),
            notice_hi=(
                "विषय: परक्राम्य लिखत अधिनियम की धारा 138 के अंतर्गत वैधानिक नोटिस (स्टॉप पेमेंट / खाता बंद)\n\n"
                "सेवा में [चेक देने वाले का नाम],\n\n"
                "आपका चेक नं. [नंबर], दिनांक [तारीख], राशि रुपये [राशि] दिनांक [मेमो तारीख] को '[Stop Payment / Account Closed]' टिप्पणी के साथ "
                "बाउंस हो गया। कानूनन यह धारा 138 के अंतर्गत अपराध है। कृपया नोटिस प्राप्ति के 15 दिनों में रुपये [राशि] अदा करें, अन्यथा केस दायर होगा।\n\n"
                "भवदीय,\n[आपका नाम]\n[मोबाइल / दिनांक]"
            ),
        ),
        make_card(
            card_id="money-rera-builder-delay-refund",
            category="cheque_money",
            jurisdiction="IN",
            title_en="Builder Delaying Flat Possession — RERA Refund With Interest",
            title_hi="बिल्डर द्वारा फ्लैट पजेशन में देरी होने पर RERA के तहत ब्याज सहित रिफंड",
            sit_en=[
                "Builder has delayed handing over my booked flat by 3 years past agreement date",
                "Real estate developer stopped construction and refuses to refund my booking money",
                "Can I demand full refund with interest from builder under RERA Section 18",
                "Builder gave incomplete flat without Occupancy Certificate and demands final payment",
                "Developer changed flat layout or carpet area without buyer consent",
                "Builder promising possession every 6 months for years and not paying delay interest",
                "Booked flat in RERA registered project and builder went silent",
                "How to file RERA complaint for flat possession delay compensation",
            ],
            sit_hi=[
                "बिल्डर ने तय तारीख से 3 साल बाद भी फ्लैट का पजेशन नहीं दिया है",
                "बिल्डर ने प्रोजेक्ट का काम रोक दिया है और बुकिंग के पैसे भी वापस नहीं कर रहा",
                "क्या RERA धारा 18 के तहत बिल्डर से ब्याज सहित पूरा रिफंड मिल सकता है",
                "builder ne flat possession delay kar diya hai, RERA me refund kaise lein",
                "bina Occupancy Certificate (OC) ke builder flat handover lene ka dabav bana raha hai",
                "बिल्डर हर 6 महीने में नई तारीख दे रहा है और देरी का ब्याज भी नहीं दे रहा",
                "बिना सहमति के फ्लैट का नक्शा या कारपेट एरिया बदल दिया गया है",
                "RERA complaint for builder delay and interest",
            ],
            act="Real Estate (Regulation and Development) Act, 2016 (RERA)",
            section="Section 18(1)",
            passage=(
                "If the promoter fails to complete or is unable to give possession of an apartment, plot or building "
                "in accordance with the terms of the agreement for sale, he shall be liable on demand to the allottees, "
                "in case the allottee wishes to withdraw from the project, to return the amount received with interest "
                "at such rate as may be prescribed, or pay interest for every month of delay till handing over of possession."
            ),
            url="https://www.indiacode.nic.in/",
            plain_en=(
                "Under RERA Section 18, if a builder misses the promised possession date, the homebuyer has an "
                "unqualified statutory choice: either withdraw and get 100% refund with prescribed interest, or stay "
                "and receive monthly delay interest until valid possession (with Occupancy Certificate). Consumer Commissions (e-Jagriti) also hear builder-delay cases."
            ),
            plain_hi=(
                "RERA की धारा 18 के तहत यदि बिल्डर तय समय पर पजेशन नहीं देता, तो खरीदार के पास दो अधिकार हैं: या तो "
                "प्रोजेक्ट से हटकर ब्याज सहित 100% रिफंड लें, या वैध पजेशन (OC सहित) मिलने तक हर महीने की देरी पर ब्याज पाएं। "
                "आप राज्य RERA या e-Jagriti में शिकायत कर सकते हैं।"
            ),
            limits_en=(
                "RERA registration exemptions apply to small projects under 500 sq m / 8 apartments; Consumer Commission "
                "remedy remains available even for non-RERA projects."
            ),
            limits_hi=(
                "बहुत छोटे प्रोजेक्ट (500 वर्ग मीटर / 8 फ्लैट से कम) RERA पंजीकरण से बाहर हो सकते हैं, लेकिन उनके लिए भी उपभोक्ता आयोग उपलब्ध है।"
            ),
            ev_en=[
                "Registered Agreement for Sale / Allotment Letter showing promised possession date",
                "All payment receipts, bank loan disbursement statements, and demand letters",
                "Project RERA registration number and State RERA portal status",
                "Written notice demanding Section 18 refund or monthly delay interest",
            ],
            ev_hi=[
                "रजिस्टर्ड एग्रीमेंट फॉर सेल / अलॉटमेंट लेटर जिसमें पजेशन की तारीख दर्ज हो",
                "सभी भुगतान रसीदें व होम लोन डिस्बर्समेंट स्टेटमेंट",
                "प्रोजेक्ट का RERA पंजीकरण नंबर",
                "धारा 18 के तहत रिफंड या देरी ब्याज मांगने का लिखित नोटिस",
            ],
            steps_en=[
                "Check the project's RERA registration number and revised dates on your State RERA website (e.g. MahaRERA, UP RERA, Haryana RERA).",
                "Send a written demand to the builder exercising your option under RERA Sec 18 (either refund + interest OR delay interest).",
                "File an online complaint before your State RERA Authority (or e-Jagriti Consumer Commission; avoid splitting identical relief across both simultaneously).",
            ],
            steps_hi=[
                "राज्य के RERA पोर्टल पर प्रोजेक्ट का RERA नंबर व स्थिति जांचें।",
                "बिल्डर को लिखित नोटिस भेजकर RERA धारा 18 के तहत अपना विकल्प (ब्याज सहित रिफंड या मासिक देरी ब्याज) स्पष्ट करें।",
                "राज्य RERA प्राधिकरण (या e-Jagriti उपभोक्ता आयोग) में ऑनलाइन शिकायत दर्ज करें।",
            ],
            auth_en="State RERA Authority (e.g. MahaRERA / UP RERA) / e-Jagriti Consumer Commission",
            auth_hi="राज्य RERA प्राधिकरण / ई-जागृति उपभोक्ता आयोग",
            helpline="1915 / 15100",
            auth_url="https://maharera.maharashtra.gov.in/",
            time_years=2.0,
            chips=["consumer_defective_refund"],
            notice_en=(
                "Subject: Demand for Refund with Interest / Delay Interest under Section 18, RERA, 2016 — Unit [Flat/Unit No.]\n\n"
                "To [Builder / Developer Name],\n\n"
                "Under the Agreement for Sale dated [Date], possession of [Unit No.] in [Project Name] was due on [Due Date]. "
                "Despite paying INR [Amount], possession has not been handed over with a valid Occupancy Certificate. "
                "Under Section 18 of RERA, 2016, kindly process a full refund with prescribed interest [or pay monthly delay interest] within 15 days.\n\n"
                "Sincerely,\n[Your Name]\n[Phone / Date]"
            ),
            notice_hi=(
                "विषय: RERA, 2016 की धारा 18 के अंतर्गत ब्याज सहित रिफंड / देरी ब्याज की मांग — यूनिट [नंबर]\n\n"
                "सेवा में [बिल्डर / डेवलपर का नाम],\n\n"
                "दिनांक [तारीख] के एग्रीमेंट के अनुसार [प्रोजेक्ट] में यूनिट [नंबर] का पजेशन [तय तारीख] तक मिलना था। रुपये [राशि] लेने "
                "के बाद भी वैध OC सहित पजेशन नहीं मिला है। कृपया RERA धारा 18 के तहत 15 दिनों में ब्याज सहित रिफंड [अथवा मासिक ब्याज] दें।\n\n"
                "भवदीय,\n[आपका नाम]\n[मोबाइल / दिनांक]"
            ),
        ),
        make_card(
            card_id="money-credit-card-cibil-dispute",
            category="cheque_money",
            jurisdiction="IN",
            title_en="Wrong CIBIL Default Entry, Closed-Loan Error, or Card Overcharge",
            title_hi="लोन चुकाने के बाद भी गलत CIBIL डिफॉल्ट या क्रेडिट कार्ड ओवरचार्ज विवाद",
            sit_en=[
                "I already paid off my full loan with NOC yet bank still shows default on my CIBIL report",
                "Wrong loan or unknown credit card is showing in my CIBIL credit score",
                "Bank failed to update my closed loan status within 30 days ruining my new loan",
                "Credit card company charging unauthorized late fees or annual fee on free card",
                "Bank rejected my dispute for wrong CIBIL entry and refuses to correct it",
                "CIBIL score dropped because lender reported wrong overdue after full repayment",
                "How to get Rs 100/day compensation for delayed CIBIL correction under RBI rules",
                "Unknown personal loan appearing in my credit bureau report due to identity theft",
            ],
            sit_hi=[
                "पूरा लोन चुकाने व एनओसी मिलने के बाद भी बैंक मेरी CIBIL रिपोर्ट में डिफॉल्ट दिखा रहा है",
                "मेरी CIBIL रिपोर्ट में कोई अनजान लोन या फर्जी क्रेडिट कार्ड दिख रहा है",
                "लोन बंद होने के 30 दिन बाद भी बैंक ने CIBIL स्कोर अपडेट नहीं किया",
                "loan pay karne ke baad bhi CIBIL me default dikha raha hai",
                "meri credit report me fake / unknown loan show ho raha hai",
                "क्रेडिट कार्ड कंपनी बंद कार्ड या लाइफटाइम फ्री कार्ड पर अवैध शुल्क लगा रही है",
                "गलत CIBIL एंट्री ठीक न करने पर RBI के 100 रुपये प्रतिदिन मुआवजे का नियम क्या है",
                "credit bureau dispute reject ho gaya, RBI Ombudsman me kaise jayein",
            ],
            act="Credit Information Companies (Regulation) Act, 2005 & RBI Compensation Framework (Oct 2023)",
            section="CICRA Sec 21(3) & RBI 30-Day Correction Compensation",
            passage=(
                "Every credit institution and credit information company must resolve credit report disputes within "
                "30 calendar days; under RBI's October 2023 framework, complainants are entitled to INR 100 per "
                "calendar day of delay beyond 30 days if the bank/bureau fails to resolve and notify."
            ),
            url="https://cms.rbi.org.in/",
            plain_en=(
                "If a bank/NBFC keeps a wrong default or unknown loan on your CIBIL/Experian/CRIF/Equifax report, "
                "file a dispute simultaneously with the lender and the credit bureau. Under RBI's binding framework, "
                "they must resolve it within 30 calendar days or pay INR 100/day delay compensation."
            ),
            plain_hi=(
                "यदि लोन बंद होने के बाद भी CIBIL/क्रेडिट ब्यूरो रिपोर्ट में गलत बकाया या अनजान लोन दिख रहा है, तो तुरंत "
                "बैंक व क्रेडिट ब्यूरो दोनों के पास विवाद दर्ज करें। RBI के नियम के तहत 30 दिनों में सुधार न होने पर "
                "आपको 100 रुपये प्रतिदिन विलंब मुआवजा पाने का अधिकार है।"
            ),
            limits_en=(
                "Legitimate settled/written-off statuses ('Settled' vs 'Closed') are governed by actual settlement terms; "
                "compensation applies when resolution exceeds 30 calendar days."
            ),
            limits_hi=(
                "यदि लोन कम राशि में 'Settled' हुआ है (पूर्ण 'Closed' नहीं), तो वह रिकॉर्ड वैध माना जाता है।"
            ),
            ev_en=[
                "Loan Closure Certificate / No Dues Certificate (NOC) and final payment receipt",
                "Copy of Credit Bureau report highlighting the erroneous account/overdue",
                "Dispute Reference Numbers raised with both the Bank and Credit Bureau (CIBIL/CRIF/Experian/Equifax)",
                "30-day wait proof before escalating to RBI Ombudsman",
            ],
            ev_hi=[
                "लोन क्लोजर सर्टिफिकेट / No Dues Certificate (NOC) व अंतिम रसीद",
                "क्रेडिट रिपोर्ट की कॉपी जिसमें गलत एंट्री दिखे",
                "बैंक व क्रेडिट ब्यूरो दोनों में दर्ज विवाद का रेफरेंस नंबर",
                "30 दिन बीतने का प्रमाण (RBI लोकपाल में जाने हेतु)",
            ],
            steps_en=[
                "Raise a written dispute with BOTH the Bank/NBFC Nodal Officer (attaching NOC) AND the Credit Bureau's online dispute portal.",
                "If an unknown loan appears (identity theft), also report on cybercrime.gov.in and demand KYC records from the lender.",
                "If unresolved after 30 calendar days, file on RBI Integrated Ombudsman (cms.rbi.org.in) claiming correction + INR 100/day compensation.",
            ],
            steps_hi=[
                "बैंक/NBFC के नोडल ऑफिसर (NOC सहित) और क्रेडिट ब्यूरो पोर्टल दोनों पर एक साथ विवाद दर्ज करें।",
                "यदि रिपोर्ट में अनजान लोन दिख रहा है, तो cybercrime.gov.in पर भी रिपोर्ट करें।",
                "30 दिनों में सुधार न होने पर cms.rbi.org.in (RBI लोकपाल) पर सुधार व 100 रुपये प्रतिदिन मुआवजे की शिकायत करें।",
            ],
            auth_en="Credit Bureau Dispute Portal / Bank Nodal Officer / RBI Integrated Ombudsman",
            auth_hi="क्रेडिट ब्यूरो विवाद पोर्टल / बैंक नोडल अधिकारी / RBI एकीकृत लोकपाल",
            helpline="14448 (RBI Contact Centre)",
            auth_url="https://cms.rbi.org.in/",
            time_days=30,
            time_note_en="Lenders & credit bureaus get 30 calendar days to resolve disputes before INR 100/day compensation triggers.",
            time_note_hi="30 कैलेंडर दिनों में समाधान न होने पर 100 रुपये प्रतिदिन का मुआवजा लागू होता है।",
            chips=["cyber_shared_otp_or_not", "consumer_defective_refund"],
            notice_en=(
                "Subject: Formal Dispute of Erroneous Credit Bureau Entry & RBI 30-Day Resolution Notice — Loan/Card [No.]\n\n"
                "To [Nodal Officer, Bank/NBFC Name],\n\n"
                "Despite full repayment / closure on [Date] (NOC attached) [or: I never availed Loan No. [No.]], my credit report continues "
                "to show overdue/active status. Kindly rectify the reporting across all four credit bureaus within 30 calendar days under "
                "CICRA & RBI's Compensation Framework, failing which I will approach the RBI Ombudsman for correction and INR 100/day compensation.\n\n"
                "Sincerely,\n[Your Name]\n[Phone / Date]"
            ),
            notice_hi=(
                "विषय: गलत CIBIL/क्रेडिट ब्यूरो एंट्री सुधार व RBI 30-दिवसीय नोटिस — लोन/कार्ड [नंबर]\n\n"
                "सेवा में [नोडल अधिकारी, बैंक/NBFC],\n\n"
                "दिनांक [तारीख] को पूर्ण भुगतान / NOC मिलने के बावजूद [अथवा मेरे द्वारा न लिए गए लोन पर] मेरी क्रेडिट रिपोर्ट में गलत "
                "बकाया दिख रहा है। कृपया RBI नियमों के तहत 30 दिनों के भीतर सभी ब्यूरो में सुधार कराएं, अन्यथा मैं RBI लोकपाल में 100 रुपये/दिन "
                "मुआवजे हेतु शिकायत करूंगा।\n\n"
                "भवदीय,\n[आपका नाम]\n[मोबाइल / दिनांक]"
            ),
        ),
        make_card(
            card_id="money-chit-fund-ponzi-default",
            category="cheque_money",
            jurisdiction="IN",
            title_en="Chit Fund, Committee, or Investment Scheme Defaulted on Payout",
            title_hi="चिट फंड, कमेटी या निवेश योजना द्वारा मैच्योरिटी पर पैसा हड़पना (BUDS Act)",
            sit_en=[
                "Chit fund or local committee organizer ran away with our monthly deposit money",
                "Unregulated deposit scheme promised double returns and stopped paying",
                "Broker collected monthly savings from villagers in a fake scheme and vanished",
                "Registered or unregistered chit fund is refusing to release prize money after auction",
                "MLM or crypto-chit deposit scheme defaulted on maturity payout",
                "Organizer stopped responding after collecting Rs 2 lakh in monthly committee",
                "Where to complain against unregistered chit fund or Ponzi scam",
                "Neighbours invested in local society deposit scheme that locked its office",
            ],
            sit_hi=[
                "चिट फंड या लोकल कमेटी संचालक हर महीने के पैसे इकट्ठा करके भाग गया",
                "दोगुने रिटर्न का लालच देने वाली निवेश स्कीम ने मैच्योरिटी पर पैसे देने बंद कर दिए",
                "कमेटी या चिट फंड की बोली जीतने के बाद भी संचालक पैसा नहीं दे रहा",
                "chit fund / committee wala paise lekar bhaag gaya hai",
                "ponzi ya unregulated deposit scheme me paise doob gaye, kahan complaint karein",
                "दुकान या ऑफिस बंद करके निवेश योजना वाले गायब हो गए हैं",
                "अवैध जमा योजना (BUDS Act) के तहत संपत्ति कुर्क कराकर पैसा वापस कैसे मिलेगा",
                "committee ke paise wapas lene ke liye police aur collector me complaint",
            ],
            act="Banning of Unregulated Deposit Schemes Act, 2019 (BUDS) & Chit Funds Act, 1982",
            section="BUDS Act Sec 3, 7 & 21 + BNS Sec 318 (Cheating)",
            passage=(
                "No deposit taker shall directly or indirectly promote, operate, or accept deposits in pursuance "
                "of any Unregulated Deposit Scheme; the State Competent Authority is empowered to provisionally attach "
                "properties of defaulting deposit takers for restitution to depositors."
            ),
            url="https://sachet.rbi.org.in/",
            plain_en=(
                "Operating an unregistered deposit/Ponzi scheme is a cognizable offence under the BUDS Act, 2019 "
                "(carrying strict prison terms and asset attachment by the District Collector/Competent Authority for "
                "depositor restitution). Registered chit disputes go to the State Registrar of Chits."
            ),
            plain_hi=(
                "बिना पंजीकरण के जमा/पोंजी योजना चलाना BUDS अधिनियम, 2019 के तहत संज्ञेय अपराध है, जिसमें जिला कलेक्टर/"
                "सक्षम प्राधिकारी आरोपी की संपत्ति कुर्क कर निवेशकों को पैसा लौटा सकते हैं। पंजीकृत चिट फंड विवाद राज्य "
                "रजिस्ट्रार ऑफ चिट्स के पास जाते हैं।"
            ),
            limits_en=(
                "Recovery from attached assets depends on court confirmation and asset value available."
            ),
            limits_hi=(
                "जमा राशि की वापसी कुर्क की गई संपत्ति के मूल्य और न्यायालय के आदेश पर निर्भर करती है।"
            ),
            replaced=True,
            replaces="IPC Section 420 (for criminal cheating component)",
            effective_from="2024-07-01",
            status_note_en="BNS Sec 318 (cheating) applies alongside BUDS Act, 2019 asset-attachment powers.",
            status_note_hi="BUDS अधिनियम, 2019 की संपत्ति कुर्की शक्तियों के साथ BNS धारा 318 (धोखाधड़ी) लागू होती है।",
            ev_en=[
                "Passbooks, receipts, stamped slips, or UPI/bank statements showing monthly installments",
                "Brochures, WhatsApp group chats, and names/addresses of organizers",
                "Group list of other affected depositors (joint complaint carries strong weight)",
                "Registrar of Chits / RBI Sachet complaint acknowledgement",
            ],
            ev_hi=[
                "कमेटी/स्कीम की पासबुक, रसीदें या UPI/बैंक भुगतान का विवरण",
                "योजना के ब्रोशर, व्हाट्सएप ग्रुप चैट व संचालकों के नाम-पते",
                "अन्य पीड़ित निवेशकों की सूची (संयुक्त शिकायत अधिक प्रभावी होती है)",
                "रजिस्ट्रार ऑफ चिट्स / RBI Sachet की पावती",
            ],
            steps_en=[
                "Collect all receipts and join with other affected depositors to file a collective Police / Economic Offences Wing (EOW) FIR under BUDS Act & BNS Sec 318.",
                "Simultaneously petition the District Collector / State Competent Authority under BUDS Act to attach the organizer's properties.",
                "Report the scheme on RBI Sachet (sachet.rbi.org.in) and, if it was a registered chit, file arbitration before the Registrar of Chits.",
            ],
            steps_hi=[
                "सभी रसीदें इकट्ठा कर अन्य पीड़ितों के साथ पुलिस/EOW में BUDS Act व BNS धारा 318 के तहत FIR दर्ज कराएं।",
                "आरोपी की संपत्ति कुर्क कराने हेतु जिला कलेक्टर / राज्य सक्षम प्राधिकारी (BUDS Act) को आवेदन दें।",
                "योजना की रिपोर्ट RBI Sachet (sachet.rbi.org.in) पर करें (पंजीकृत चिट होने पर Registrar of Chits में जाएं)।",
            ],
            auth_en="Police EOW / District Collector (BUDS Competent Authority) / Registrar of Chits / RBI Sachet",
            auth_hi="पुलिस EOW / जिला कलेक्टर (BUDS सक्षम प्राधिकारी) / रजिस्ट्रार ऑफ चिट्स / RBI सचेत",
            helpline="112 / 1930 / 15100",
            auth_url="https://sachet.rbi.org.in/",
            time_years=3.0,
            chips=["criminal_money_or_threat", "police_fir_refused"],
            notice_en=(
                "Subject: Demand for Return of Matured Deposit / Chit Amount & Notice of BUDS Act Complaint\n\n"
                "To [Organizer / Company Name],\n\n"
                "I deposited INR [Amount] across [Months] installments under your scheme/committee. Despite maturity/auction on [Date], "
                "payout has been defaulted. Kindly refund INR [Amount] within 7 days, failing which I and other depositors will file an FIR "
                "under the BUDS Act, 2019 & BNS Sec 318 and seek property attachment before the Competent Authority.\n\n"
                "Sincerely,\n[Your Name]\n[Phone / Date]"
            ),
            notice_hi=(
                "विषय: चिट फंड / जमा योजना के परिपक्व धन की वापसी की मांग व BUDS Act कार्रवाई की सूचना\n\n"
                "सेवा में [संचालक / कंपनी का नाम],\n\n"
                "मैंने आपकी योजना/कमेटी में [महीनों] किस्तों में कुल रुपये [राशि] जमा किए। दिनांक [तारीख] को देय होने के बावजूद भुगतान नहीं मिला। "
                "कृपया 7 दिनों में रुपये [राशि] वापस करें, अन्यथा BUDS अधिनियम, 2019 व BNS 318 के तहत FIR व संपत्ति कुर्की की कार्रवाई की जाएगी।\n\n"
                "भवदीय,\n[आपका नाम]\n[मोबाइल / दिनांक]"
            ),
        ),
    ],
    "07_rti.json": [
        make_card(
            card_id="rti-48hr-life-and-liberty",
            category="rti",
            jurisdiction="IN",
            title_en="Urgent 48-Hour RTI Reply for Life or Liberty Matters",
            title_hi="जीवन या स्वतंत्रता से जुड़े मामलों में 48 घंटे के भीतर अनिवार्य RTI जवाब",
            sit_en=[
                "Person is wrongfully detained or urgent medical aid/pension is stuck threatening life, need 48-hour RTI",
                "How to file an urgent RTI that PIO must answer within 48 hours instead of 30 days",
                "Emergency hospital record or wrongful jail detention details needed under RTI Sec 7(1)",
                "PIO ignored my 48-hour life and liberty RTI request and said wait 30 days",
                "Life-saving medicine or disability pension stopped arbitrarily, can I use 48-hour RTI",
                "What counts as life and liberty under RTI Act Section 7(1) proviso",
                "Urgent RTI for missing person police custody details",
                "Need immediate government action records affecting personal liberty within 48 hours",
            ],
            sit_hi=[
                "जीवन या व्यक्तिगत स्वतंत्रता से जुड़े आपात मामले में 48 घंटे में आरटीआई जवाब कैसे मांगें",
                "अवैध हिरासत, मेडिकल इलाज या बुजुर्ग पेंशन रुकने पर 48 घंटे वाली RTI फाइल करनी है",
                "पीआईओ ने धारा 7(1) के 48 घंटे वाले आवेदन को 30 दिन कहकर टाल दिया",
                "48 ghante wali urgent life and liberty RTI kaise file karein",
                "agar RTI me life or liberty ka mamla ho toh kitne din me jawab milta hai",
                "जीवनरक्षक इलाज या जरूरी राशन/पेंशन से जुड़े दस्तावेज 48 घंटे में चाहिए",
                "पुलिस हिरासत या लापता व्यक्ति से जुड़ी जानकारी 48 घंटे में मांगनी है",
                "RTI Section 7(1) proviso 48 hours reply rule",
            ],
            act="Right to Information Act, 2005",
            section="Section 7(1) Proviso",
            passage=(
                "Provided that where the information sought for concerns the life or liberty of a person, "
                "the same shall be provided within forty-eight hours of the receipt of the request."
            ),
            url="https://rtionline.gov.in/",
            plain_en=(
                "While normal RTIs have a 30-day limit, the proviso to RTI Section 7(1) requires the PIO to supply "
                "information within 48 hours if it genuinely concerns the 'life or liberty' of a person (such as illegal "
                "detention, urgent life-saving medical care, or threat to survival). You must state the life/liberty urgency clearly in the header."
            ),
            plain_hi=(
                "सामान्य RTI की समयसीमा 30 दिन है, लेकिन धारा 7(1) के परंतुक के अनुसार यदि मांगी गई जानकारी किसी व्यक्ति के "
                "'जीवन या स्वतंत्रता' (Life or Liberty) से जुड़ी है (जैसे अवैध हिरासत या जीवनरक्षक इलाज), तो PIO को 48 घंटे "
                "के भीतर जवाब देना अनिवार्य है।"
            ),
            limits_en=(
                "Routine service, transfer, or property grievances without imminent threat to life/liberty do not qualify "
                "for the 48-hour track and revert to 30 days."
            ),
            limits_hi=(
                "सामान्य प्रशासनिक या संपत्ति विवाद जिनमें जीवन/स्वतंत्रता का तात्कालिक खतरा न हो, वे 30-दिवसीय नियम में ही आते हैं।"
            ),
            ev_en=[
                "RTI application prominently superscribed 'LIFE OR LIBERTY — SECTION 7(1) PROVISO (48 HOURS)'",
                "Brief facts/proof explaining the imminent threat to life or personal liberty",
                "Hand-delivery / Speed Post / online timestamp receipt",
                "First Appeal / Complaint record if PIO fails to reply within 48 hours",
            ],
            ev_hi=[
                "आवेदन के ऊपर स्पष्ट रूप से लिखा हो: 'जीवन व स्वतंत्रता — धारा 7(1) (48 घंटे)'",
                "जीवन या स्वतंत्रता के तात्कालिक खतरे का संक्षिप्त विवरण/प्रमाण",
                "जमा करने की समय-मुहर वाली रसीद / ऑनलाइन पावती",
                "48 घंटे में जवाब न मिलने पर प्रथम अपील या CIC/SIC शिकायत",
            ],
            steps_en=[
                "Mark the top of your RTI clearly: 'CONCERNS LIFE OR LIBERTY — RTI SEC 7(1) PROVISO (48 HOURS)' and briefly state why.",
                "Submit via rtionline.gov.in AND hand-deliver/email to the PIO's official address so receipt is instant.",
                "If no reply arrives within 48 hours, file an immediate First Appeal and an urgent Section 18 complaint before the Information Commission.",
            ],
            steps_hi=[
                "RTI आवेदन के शीर्ष पर स्पष्ट लिखें: 'जीवन या स्वतंत्रता से संबंधित — धारा 7(1) (48 घंटे)' और कारण बताएं।",
                "rtionline.gov.in के साथ-साथ PIO को ईमेल या हाथों-हाथ देकर तुरंत पावती लें।",
                "48 घंटे में जवाब न मिलने पर तुरंत प्रथम अपील और सूचना आयोग में धारा 18 की शिकायत दायर करें।",
            ],
            auth_en="Public Information Officer (PIO) / First Appellate Authority / CIC or State Information Commission",
            auth_hi="जन सूचना अधिकारी (PIO) / प्रथम अपीलीय प्राधिकारी / सूचना आयोग",
            helpline="112 (if immediate danger) / 15100",
            auth_url="https://rtionline.gov.in/",
            time_days=2,
            time_note_en="Section 7(1) Proviso mandates reply within 48 hours for life or liberty requests.",
            time_note_hi="धारा 7(1) के अनुसार जीवन या स्वतंत्रता से जुड़े आवेदन पर 48 घंटे में जवाब देना अनिवार्य है।",
            chips=["rti_file_or_appeal"],
            notice_en=(
                "URGENT — CONCERNS LIFE OR LIBERTY UNDER SECTION 7(1) PROVISO, RTI ACT, 2005 (48-HOUR STATUTORY DEADLINE)\n\n"
                "To The Public Information Officer (PIO),\n[Department Name & Address]\n\n"
                "1. Applicant: [Your Name], [Address / Phone]\n"
                "2. Urgency Basis: This request directly concerns the life/personal liberty of [Person Name] because [Brief Reason].\n"
                "3. Information Sought (Required within 48 hours):\n   a) [Point 1]\n   b) [Point 2]\n"
                "4. Fee: INR 10 attached [or BPL exempt].\n\n"
                "Date: [Date]\nSignature: [Your Name]"
            ),
            notice_hi=(
                "अति आवश्यक — जीवन व स्वतंत्रता से संबंधित आवेदन (RTI अधिनियम, 2005 की धारा 7(1) — 48 घंटे समयसीमा)\n\n"
                "सेवा में जन सूचना अधिकारी (PIO),\n[विभाग का नाम व पता]\n\n"
                "1. आवेदक: [आपका नाम], [पता / मोबाइल]\n"
                "2. तात्कालिकता का आधार: यह जानकारी [व्यक्ति का नाम] के जीवन/स्वतंत्रता से संबंधित है क्योंकि [संक्षिप्त कारण]।\n"
                "3. 48 घंटे में वांछित जानकारी:\n   क) [बिंदु 1]\n   ख) [बिंदु 2]\n"
                "4. शुल्क: 10 रुपये संलग्न [अथवा BPL छूट]।\n\n"
                "दिनांक: [तारीख]\nहस्ताक्षर: [आपका नाम]"
            ),
        ),
        make_card(
            card_id="rti-third-party-privacy-sec11",
            category="rti",
            jurisdiction="IN",
            title_en="PIO Refused RTI Citing 'Third Party' or Personal Privacy (Sec 8(1)(j) / Sec 11)",
            title_hi="PIO द्वारा 'तृतीय पक्ष' या 'निजता' (धारा 8(1)(j) / 11) बताकर RTI खारिज करना",
            sit_en=[
                "PIO rejected my RTI saying it is third-party personal information under Section 8(1)(j)",
                "Government office refused contractor bill or beneficiary list claiming third party privacy",
                "PIO did not even follow Section 11 notice to third party and blindly rejected RTI",
                "Can public works expenditure or merit list marks be denied as personal info",
                "Office denied attendance/salary register of government staff citing privacy",
                "PIO cited Section 8(1)(j) to hide corruption in scholarship or ration distribution",
                "How to challenge wrong third-party rejection in RTI First Appeal",
                "PIO refused information saying third party did not give consent",
            ],
            sit_hi=[
                "PIO ने मेरी आरटीआई यह कहकर खारिज कर दी कि यह तीसरे पक्ष की निजी जानकारी (धारा 8(1)(j)) है",
                "सरकारी दफ्तर ने ठेकेदार के बिल या लाभार्थी सूची देने से 'थर्ड पार्टी' कहकर मना कर दिया",
                "सरकारी कामकाज व जनहित से जुड़ी जानकारी को निजता बताकर छिपाया जा रहा है",
                "PIO ne third party privacy Section 8(1)(j) bata kar RTI reject kar di",
                "kya sarkaari thekedar ke bill aur beneficiary list third party me aate hain",
                "धारा 11 का नोटिस दिए बिना ही पीआईओ ने थर्ड पार्टी कहकर आवेदन रद्द कर दिया",
                "सार्वजनिक वितरण या छात्रवृत्ति सूची को निजी जानकारी बताकर रोक लिया गया",
                "galat third party RTI rejection ke khilaf First Appeal kaise karein",
            ],
            act="Right to Information Act, 2005",
            section="Sections 8(1)(j), 11 & 10 (Severability)",
            passage=(
                "Section 8(1)(j) does not bar information that relates to public activity or interest, or where the "
                "larger public interest justifies disclosure; moreover, Section 11 is a procedure to hear a third party "
                "and is NOT a standalone exemption—non-exempt parts must be severed and supplied under Section 10."
            ),
            url="https://rtionline.gov.in/",
            plain_en=(
                "Third-party veto is a common myth: under Section 11, the third party's objection is advisory, not final, "
                "and public-fund expenditure, public-project contracts, and beneficiary eligibility lists generally serve "
                "larger public interest. Even if one column is personal (like phone/Aadhaar), the PIO must sever it under Section 10 and give the rest."
            ),
            plain_hi=(
                "तीसरे पक्ष की असहमति अंतिम नहीं होती: धारा 11 केवल सुनवाई की प्रक्रिया है, कोई छूट नहीं। सरकारी धन के "
                "खर्च, ठेके और जनहित की जानकारी धारा 8(1)(j) से बाहर मानी जाती है। यदि किसी हिस्से में व्यक्तिगत विवरण हो, "
                "तो धारा 10 के तहत उसे हटाकर शेष जानकारी देना अनिवार्य है।"
            ),
            limits_en=(
                "Purely personal service records (tax returns, medical files, ACRs) of employees without demonstrated "
                "larger public interest are protected under Supreme Court precedent (Girish Ramchandra Deshpande)."
            ),
            limits_hi=(
                "बिना बड़े जनहित के किसी कर्मचारी के विशुद्ध निजी रिकॉर्ड (आयकर, मेडिकल फाइल) धारा 8(1)(j) में संरक्षित रहते हैं।"
            ),
            ev_en=[
                "Original RTI application and the PIO's Section 8(1)(j) / 11 rejection order",
                "Reasons showing public funds, public activity, or larger public interest",
                "Specific request for partial disclosure under Section 10 (severability)",
                "First Appeal filed within 30 days of receiving the rejection",
            ],
            ev_hi=[
                "मूल RTI आवेदन और PIO का धारा 8(1)(j) / 11 अस्वीकृति आदेश",
                "यह दर्शाने के कारण कि मामला सरकारी धन व व्यापक जनहित से जुड़ा है",
                "धारा 10 के तहत आंशिक जानकारी देने की मांग",
                "अस्वीकृति आदेश के 30 दिनों में दायर प्रथम अपील",
            ],
            steps_en=[
                "File a First Appeal within 30 days arguing: (a) Sec 11 is not an exemption, (b) public expenditure serves larger public interest, and (c) apply Sec 10 severability.",
                "Cite the proviso to Sec 8(1)(j): information that cannot be denied to Parliament or State Legislature cannot be denied to a citizen.",
                "If First Appeal fails, file Second Appeal before CIC/SIC within 90 days.",
            ],
            steps_hi=[
                "30 दिनों के भीतर प्रथम अपील दायर कर लिखें कि धारा 11 कोई छूट नहीं है, मामला सरकारी धन/जनहित से जुड़ा है, और धारा 10 के तहत आंशिक जानकारी दी जाए।",
                "धारा 8(1)(j) के परंतुक का हवाला दें (जो जानकारी संसद/विधानसभा को दी जा सकती है, वह नागरिक को भी देनी होगी)।",
                "प्रथम अपील असफल होने पर 90 दिनों में सूचना आयोग में द्वितीय अपील करें।",
            ],
            auth_en="First Appellate Authority (FAA) / Central or State Information Commission",
            auth_hi="प्रथम अपीलीय प्राधिकारी (FAA) / केंद्रीय या राज्य सूचना आयोग",
            helpline="15100 (NALSA Free Legal Aid)",
            auth_url="https://rtionline.gov.in/",
            time_days=30,
            time_note_en="File First Appeal within 30 days of receiving the PIO's rejection order.",
            time_note_hi="PIO का अस्वीकृति आदेश मिलने के 30 दिनों के भीतर प्रथम अपील दायर करें।",
            chips=["rti_file_or_appeal"],
            notice_en=(
                "Subject: First Appeal Under Section 19(1), RTI Act, 2005 — Improper Sec 8(1)(j)/Sec 11 Rejection\n\n"
                "To The First Appellate Authority (FAA),\n[Department Name]\n\n"
                "My RTI dated [Date] was wrongly rejected citing Section 8(1)(j)/11. The information sought pertains to public expenditure/activity "
                "and serves larger public interest. Further, Section 11 is procedural, not an exemption, and personal identifiers (if any) can be severed "
                "under Section 10. Kindly direct the PIO to supply the information free of cost.\n\n"
                "Sincerely,\n[Your Name]\n[Phone / Date]"
            ),
            notice_hi=(
                "विषय: RTI अधिनियम धारा 19(1) के अंतर्गत प्रथम अपील — धारा 8(1)(j)/11 के गलत अस्वीकरण के विरुद्ध\n\n"
                "सेवा में प्रथम अपीलीय प्राधिकारी (FAA),\n[विभाग का नाम]\n\n"
                "मेरा RTI आवेदन दिनांक [तारीख] धारा 8(1)(j)/11 बताकर गलत तरीके से खारिज किया गया है। मांगी गई जानकारी सरकारी व्यय व "
                "जनहित से जुड़ी है। यदि कोई निजी विवरण हो तो धारा 10 के तहत उसे हटाकर शेष जानकारी निःशुल्क प्रदान करने का आदेश दें।\n\n"
                "भवदीय,\n[आपका नाम]\n[मोबाइल / दिनांक]"
            ),
        ),
        make_card(
            card_id="rti-public-works-social-audit",
            category="rti",
            jurisdiction="IN",
            title_en="Inspecting Public Works, Road/Ration Bills & Taking Material Samples",
            title_hi="सड़क/निर्माण कार्य, राशन बिल की जांच और निर्माण सामग्री के सैंपल लेने का RTI अधिकार",
            sit_en=[
                "Newly built village or colony road broke within 2 months, how to inspect contractor bills",
                "Can citizens take certified sample of road tar or cement used in government construction via RTI",
                "Want to check MGNREGA muster roll, ration shop stock register, or panchayat spending",
                "How to use RTI Section 2(j) to audit local municipal drainage or street light work",
                "Contractor used poor material in school/road work, want copy of measurement book",
                "Can I inspect government construction site and take samples under RTI",
                "Gram panchayat refusing to show expenditure vouchers and work bills",
                "How to inspect municipal repair bills and quality test reports under RTI",
            ],
            sit_hi=[
                "गांव या मोहल्ले की नई बनी सड़क 2 महीने में ही टूट गई, ठेकेदार के बिल व जांच रिपोर्ट कैसे देखें",
                "क्या नागरिक RTI के तहत सरकारी निर्माण सामग्री (सीमेंट/डामर) का प्रमाणित सैंपल ले सकते हैं",
                "मनरेगा मस्टर रोल, राशन दुकान रजिस्टर या ग्राम पंचायत के खर्च का हिसाब कैसे देखें",
                "sarkari sadak / construction ki quality aur bill RTI se kaise check karein",
                "RTI Section 2(j)(iii) ke tahat construction material ka sample kaise lein",
                "ग्राम पंचायत या नगर निगम के खर्च वाउचर और माप पुस्तिका (Measurement Book) देखनी है",
                "ठेकेदार ने घटिया सामग्री लगाई है, इसकी जांच रिपोर्ट आरटीआई से कैसे मांगें",
                "municipal work audit aur measurement book copy under RTI",
            ],
            act="Right to Information Act, 2005",
            section="Section 2(j)(i)–(iii) & Section 4",
            passage=(
                "'Right to information' means the right to information accessible under this Act which is held by or "
                "under the control of any public authority and includes the right to: (i) inspection of work, documents, "
                "records; (ii) taking notes, extracts or certified copies; (iii) taking certified samples of material."
            ),
            url="https://rtionline.gov.in/",
            plain_en=(
                "RTI is not just for paper copies—Section 2(j) explicitly grants every citizen the right to inspect "
                "public works, inspect Measurement Books (MB) and vouchers, and even take **certified samples of material** "
                "used in roads, schools, drains, or buildings."
            ),
            plain_hi=(
                "RTI केवल कागज मांगने तक सीमित नहीं है—धारा 2(j) हर नागरिक को सरकारी निर्माण कार्य का निरीक्षण करने, "
                "माप पुस्तिका (MB) व बिल देखने, और सड़क/भवन में प्रयुक्त निर्माण सामग्री के **प्रमाणित सैंपल** लेने का "
                "स्पष्ट अधिकार देती है।"
            ),
            limits_en=(
                "Sample collection is done under PIO/engineer supervision at prescribed material cost; private non-public works are excluded."
            ),
            limits_hi=(
                "सैंपल संग्रहण संबंधित अधिकारी की उपस्थिति व निर्धारित लागत पर होता है।"
            ),
            ev_en=[
                "Photos/videos and exact location of the damaged road, drain, or public building",
                "RTI application specifically citing Section 2(j)(i)-(iii) for Measurement Book & certified material samples",
                "Payment receipt of INR 10 RTI fee",
                "Inspection notes signed during the joint site/file visit",
            ],
            ev_hi=[
                "टूटी सड़क, नाली या सरकारी भवन की फोटो/वीडियो व सटीक स्थान",
                "धारा 2(j)(i)-(iii) का हवाला देते हुए माप पुस्तिका व सैंपल मांगने वाला RTI आवेदन",
                "10 रुपये RTI शुल्क की रसीद",
                "निरीक्षण के दौरान तैयार किए गए नोट्स",
            ],
            steps_en=[
                "File an RTI seeking certified copies of Work Order, Measurement Book (MB), contractor bills, quality lab reports, and a date for Section 2(j)(iii) sample inspection.",
                "During inspection (first hour of file inspection is free; Rs 5/hour thereafter), note discrepancies and verify photos.",
                "If corruption or substandard work is found, escalate with certified RTI copies to Vigilance / Lokayukta / CPGRAMS.",
            ],
            steps_hi=[
                "RTI दायर कर वर्क ऑर्डर, माप पुस्तिका (MB), ठेकेदार के बिल, गुणवत्ता रिपोर्ट और धारा 2(j)(iii) के तहत सैंपल/निरीक्षण की तिथि मांगें।",
                "फाइल निरीक्षण का पहला घंटा निःशुल्क होता है; अनियमितताएं नोट करें।",
                "घटिया काम या गबन मिलने पर प्रमाणित RTI प्रतियों के साथ लोकायुक्त, विजिलेंस या CPGRAMS पर शिकायत करें।",
            ],
            auth_en="Public Information Officer (PWD / Municipal / Panchayat) / State Vigilance / Lokayukta",
            auth_hi="जन सूचना अधिकारी (PWD / नगर निगम / पंचायत) / विजिलेंस / लोकायुक्त",
            helpline="15100 (NALSA Free Legal Aid)",
            auth_url="https://rtionline.gov.in/",
            time_days=30,
            chips=["rti_file_or_appeal"],
            notice_en=(
                "Subject: RTI Application under Section 2(j)(i)-(iii) for Work Inspection, Measurement Book & Certified Material Samples\n\n"
                "To The Public Information Officer (PIO),\n[PWD / Municipal / Panchayat Office]\n\n"
                "Please provide under the RTI Act, 2005:\n"
                "1. Certified copies of Work Order, Measurement Book (MB), quality test report, and bills for [Work Name & Location].\n"
                "2. A convenient date/time under Section 2(j)(i) & (iii) to inspect the work/records and collect certified material samples.\n\n"
                "Fee: INR 10 enclosed.\nSignature: [Your Name]\n[Phone / Date]"
            ),
            notice_hi=(
                "विषय: धारा 2(j)(i)-(iii) के तहत निर्माण कार्य निरीक्षण, माप पुस्तिका व प्रमाणित सैंपल लेने हेतु RTI आवेदन\n\n"
                "सेवा में जन सूचना अधिकारी (PIO),\n[PWD / नगर निगम / पंचायत कार्यालय]\n\n"
                "कृपया RTI अधिनियम, 2005 के तहत प्रदान करें:\n"
                "1. [कार्य का नाम व स्थान] के वर्क ऑर्डर, माप पुस्तिका (MB), गुणवत्ता जांच रिपोर्ट व भुगतान बिलों की प्रमाणित प्रतियां।\n"
                "2. धारा 2(j)(i) व (iii) के अंतर्गत कार्य निरीक्षण व सामग्री का प्रमाणित सैंपल लेने हेतु तिथि व समय।\n\n"
                "शुल्क: 10 रुपये संलग्न।\nहस्ताक्षर: [आपका नाम]\n[मोबाइल / दिनांक]"
            ),
        ),
        make_card(
            card_id="rti-penalty-on-pio-compensation",
            category="rti",
            jurisdiction="IN",
            title_en="Seeking Rs 250/Day Penalty on PIO & Citizen Compensation (Sec 20)",
            title_hi="जानबूझकर जानकारी रोकने वाले PIO पर 250 रुपये/दिन जुर्माना व मुआवजा (धारा 20)",
            sit_en=[
                "PIO deliberately ignored my RTI and First Appeal order for months",
                "How to get Rs 250 per day penalty imposed on a negligent Public Information Officer",
                "PIO gave false or misleading information in RTI reply, what penalty applies",
                "Can I claim compensation under Section 19(8)(b) for losses caused by RTI delay",
                "Even after First Appellate Authority ordered disclosure, PIO refused to give files",
                "How to file a Section 18 complaint directly to Information Commission for penalty",
                "PIO destroyed or hid records requested in RTI",
                "Seeking action against erring PIO under RTI Section 20",
            ],
            sit_hi=[
                "PIO ने जानबूझकर कई महीनों से मेरी आरटीआई और प्रथम अपील के आदेश को अनदेखा किया है",
                "लापरवाह PIO पर 250 रुपये प्रतिदिन (अधिकतम 25,000) जुर्माना कैसे लगवाएं",
                "PIO ने आरटीआई के जवाब में झूठी या भ्रामक जानकारी दी है, क्या सजा होगी",
                "RTI me galat ya jhoothi jankari dene par PIO par penalty kaise lagwayein",
                "First Appeal ke order ke baad bhi PIO jankari nahi de raha hai",
                "सूचना में देरी से हुए नुकसान के लिए धारा 19(8)(b) के तहत मुआवजा कैसे मांगें",
                "RTI धारा 18 और धारा 20 के तहत सीधे सूचना आयोग में शिकायत कैसे करें",
                "PIO par 25000 jurmana aur disciplinary action ke liye application",
            ],
            act="Right to Information Act, 2005",
            section="Sections 18, 19(8)(b) & 20",
            passage=(
                "Where the Central or State Information Commission is of the opinion that the PIO has without any "
                "reasonable cause refused to receive an application, or not furnished information within the time "
                "specified, or malafidely denied or knowingly given incorrect/incomplete information, it shall impose a "
                "penalty of Rs 250 each day till information is furnished (maximum Rs 25,000), and may recommend disciplinary action."
            ),
            url="https://cic.gov.in/",
            plain_en=(
                "If a PIO delays without reasonable cause, ignores an FAA order, or knowingly gives false/misleading "
                "information, you can petition the Central/State Information Commission under Section 18 / 19(3) seeking "
                "Rs 250/day penalty (up to Rs 25,000) under Section 20(1), disciplinary action under Section 20(2), and citizen compensation under Section 19(8)(b)."
            ),
            plain_hi=(
                "यदि PIO बिना उचित कारण देरी करे, प्रथम अपील आदेश न माने, या जानबूझकर गलत/अधूरी जानकारी दे, तो आप "
                "सूचना आयोग (CIC/SIC) में धारा 20(1) के तहत 250 रुपये/दिन (अधिकतम 25,000 रुपये) जुर्माना, धारा 20(2) "
                "के तहत विभागीय कार्रवाई तथा धारा 19(8)(b) के तहत मुआवजे की मांग कर सकते हैं।"
            ),
            limits_en=(
                "In a standalone Section 18 complaint, the Commission imposes penalty/inquiry; to obtain the actual "
                "documents as well, file a Section 19(3) Second Appeal (or pair both)."
            ),
            limits_hi=(
                "दस्तावेज प्राप्त करने के लिए धारा 19(3) की द्वितीय अपील दायर करना आवश्यक होता है; केवल धारा 18 में जुर्माना/जांच होती है।"
            ),
            ev_en=[
                "Original RTI application, postal/online receipt, and proof of 30-day lapse or false reply",
                "First Appeal & FAA order (if passed) showing PIO non-compliance",
                "Proof demonstrating how the reply is factually false or deliberately delayed",
                "Specific prayer citing Sec 20(1) penalty, Sec 20(2) disciplinary action, and Sec 19(8)(b) compensation",
            ],
            ev_hi=[
                "मूल RTI आवेदन, पावती और 30 दिन बीतने या झूठे जवाब का प्रमाण",
                "प्रथम अपील व FAA का आदेश (यदि पारित हुआ हो)",
                "यह साबित करने वाले दस्तावेज कि जवाब जानबूझकर गलत या विलंबित है",
                "धारा 20(1) जुर्माना, धारा 20(2) कार्रवाई व धारा 19(8)(b) मुआवजे की स्पष्ट मांग",
            ],
            steps_en=[
                "Compile a chronological timeline (RTI filed date, 30-day deadline, FAA order date, and proof of false/missing reply).",
                "File a Second Appeal (Sec 19(3)) and/or Complaint (Sec 18) before CIC (dsscic.nic.in / cic.gov.in) or your State Information Commission.",
                "Explicitly pray for show-cause notice and Rs 250/day penalty under Section 20 and compensation for documented loss under Section 19(8)(b).",
            ],
            steps_hi=[
                "सभी तारीखों का क्रम (RTI तिथि, 30 दिन की अंतिम तिथि, FAA आदेश व झूठे जवाब का प्रमाण) तैयार करें।",
                "केंद्रीय (cic.gov.in) या राज्य सूचना आयोग में धारा 19(3) द्वितीय अपील / धारा 18 शिकायत दर्ज करें।",
                "धारा 20 के तहत 250 रुपये/दिन जुर्माने तथा धारा 19(8)(b) के तहत हर्जाने की स्पष्ट प्रार्थना लिखें।",
            ],
            auth_en="Central Information Commission (CIC) / State Information Commission (SIC)",
            auth_hi="केंद्रीय सूचना आयोग (CIC) / राज्य सूचना आयोग (SIC)",
            helpline="15100 (NALSA Free Legal Aid)",
            auth_url="https://cic.gov.in/",
            time_days=90,
            time_note_en="Second Appeal under Section 19(3) must be filed within 90 days of FAA order/expiry.",
            time_note_hi="धारा 19(3) के अंतर्गत द्वितीय अपील 90 दिनों के भीतर दायर की जानी चाहिए।",
            chips=["rti_file_or_appeal"],
            notice_en=(
                "Subject: Complaint / Second Appeal Seeking Penalty u/s 20 & Compensation u/s 19(8)(b), RTI Act, 2005\n\n"
                "To The Hon'ble Central / State Information Commission,\n\n"
                "The PIO of [Department Name] failed to comply with my RTI dated [Date] and FAA order dated [Date] "
                "[or knowingly furnished misleading information]. I respectfully pray that this Hon'ble Commission impose "
                "a penalty of INR 250/day (up to INR 25,000) u/s 20(1), direct disclosure free of cost, and award compensation u/s 19(8)(b).\n\n"
                "Appellant: [Your Name]\n[Phone / Date]"
            ),
            notice_hi=(
                "विषय: RTI अधिनियम धारा 20 के तहत जुर्माने व धारा 19(8)(b) के तहत मुआवजे हेतु शिकायत / द्वितीय अपील\n\n"
                "सेवा में माननीय केंद्रीय / राज्य सूचना आयोग,\n\n"
                "[विभाग] के PIO ने मेरे RTI आवेदन दिनांक [तारीख] व FAA आदेश दिनांक [तारीख] का पालन नहीं किया [अथवा जानबूझकर गलत सूचना दी]। "
                "अतः निवेदन है कि धारा 20(1) के तहत 250 रुपये/दिन जुर्माना, निःशुल्क सूचना व धारा 19(8)(b) में मुआवजा दिलाने की कृपा करें।\n\n"
                "अपीलकर्ता: [आपका नाम]\n[मोबाइल / दिनांक]"
            ),
        ),
    ],
    "08_family_women.json": [
        make_card(
            card_id="family-mutual-consent-divorce-6month",
            category="family_women",
            jurisdiction="IN",
            title_en="Mutual Consent Divorce & Waiving 6-Month Cooling-Off Period",
            title_hi="आपसी सहमति से तलाक (Mutual Divorce) और 6 महीने की प्रतीक्षा अवधि में छूट",
            sit_en=[
                "Both husband and wife agree to divorce peacefully, how long does mutual consent divorce take",
                "We have been living separately for over 1.5 years, can 6-month cooling period be waived",
                "How to file Section 13B mutual consent divorce in Family Court",
                "Can alimony, streedhan, and child custody be settled in one mutual consent agreement",
                "Spouses living separately for 2 years want quick mutual divorce without 6 month wait",
                "What is the Amardeep Singh Supreme Court rule for waiving 6 month cooling off",
                "Mutual divorce process under Hindu Marriage Act or Special Marriage Act",
                "Can second motion in mutual divorce be done via video conferencing",
            ],
            sit_hi=[
                "पति और पत्नी दोनों आपसी सहमति से शांतिपूर्वक तलाक लेना चाहते हैं, प्रक्रिया क्या है",
                "हम डेढ़ साल से अलग रह रहे हैं, क्या 6 महीने का कूलिंग-ऑफ पीरियड माफ हो सकता है",
                "फैमिली कोर्ट में धारा 13B के तहत म्यूचुअल कंसेंट डिवोर्स कैसे फाइल करें",
                "mutual consent divorce me 6 month cooling period waive kaise karwayein",
                "alimony, streedhan aur child custody mutual divorce me ek saath settle ho sakte hain kya",
                "आपसी सहमति से तलाक में दूसरे मोशन में वीडियो कॉन्फ्रेंसिंग से पेशी हो सकती है क्या",
                "तलाक की दोनों किस्तों (First & Second Motion) का नियम क्या है",
                "Section 13B Hindu Marriage Act mutual divorce steps",
            ],
            act="Hindu Marriage Act, 1955 (Sec 13B) / Special Marriage Act, 1954 (Sec 28)",
            section="Section 13B & Supreme Court Amardeep Singh Guidelines",
            passage=(
                "A petition for dissolution of marriage by a decree of divorce may be presented to the District/Family "
                "Court by both parties together on the ground that they have been living separately for a period of one "
                "year or more, that they have not been able to live together and that they have mutually agreed that the "
                "marriage should be dissolved. The 6-month cooling period in Sec 13B(2) is directory and may be waived."
            ),
            url="https://www.indiacode.nic.in/",
            plain_en=(
                "Both spouses must have lived separately for at least 1 year before filing a joint Section 13B petition "
                "(First Motion). Under the Supreme Court's Amardeep Singh ruling, the 6-month waiting period before Second "
                "Motion is not mandatory and can be waived if settlement (alimony, streedhan, custody) is complete and reconciliation failed."
            ),
            plain_hi=(
                "आपसी सहमति से तलाक (धारा 13B) के लिए पति-पत्नी का कम से कम 1 वर्ष से अलग रहना आवश्यक है। सुप्रीम कोर्ट "
                "(Amardeep Singh निर्णय) के अनुसार, यदि भरण-पोषण, स्त्रीधन व कस्टडी तय हो चुके हैं और सुलह की गुंजाइश नहीं है, "
                "तो दूसरे मोशन से पहले 6 महीने की प्रतीक्षा अवधि माफ की जा सकती है।"
            ),
            limits_en=(
                "Separate personal laws govern Christian (Divorce Act Sec 10A — 2 years/1 year judicial interpretation) and "
                "Muslim mutual divorce (Mubarat); Family Court decides cooling-off waiver on case facts."
            ),
            limits_hi=(
                "विभिन्न व्यक्तिगत कानूनों में अलग-अलग प्रावधान लागू होते हैं; प्रतीक्षा अवधि में छूट फैमिली कोर्ट के विवेक पर निर्भर है।"
            ),
            ev_en=[
                "Marriage certificate, marriage photos/invitation card, and ID/address proofs of both spouses",
                "Proof of living separately for 1+ year (separate rent agreements, utility bills, or affidavits)",
                "Signed Memorandum of Understanding (MoU) covering alimony, streedhan return, and child custody/visitation",
                "Passport-size photographs and joint petition (First Motion & Waiver Application)",
            ],
            ev_hi=[
                "विवाह प्रमाण पत्र, शादी की फोटो/कार्ड व दोनों के पहचान/पता प्रमाण",
                "1+ वर्ष से अलग रहने का प्रमाण (अलग किरायानामा, बिल या शपथ पत्र)",
                "हस्ताक्षरित समझौता पत्र (MoU) जिसमें गुजारा भत्ता, स्त्रीधन व कस्टडी तय हो",
                "दोनों के पासपोर्ट फोटो व संयुक्त याचिका",
            ],
            steps_en=[
                "Draft and sign a clear MoU settling all financial claims, streedhan, and child custody/visitation before filing.",
                "File the joint First Motion petition under HMA Sec 13B (or SMA Sec 28) before the Family Court where marriage occurred, last resided together, or wife resides.",
                "After First Motion, file an application citing Amardeep Singh to waive the 6-month cooling-off period (if 18+ months separated and mediation failed) to complete Second Motion.",
            ],
            steps_hi=[
                "अर्जी देने से पहले भरण-पोषण, स्त्रीधन व बच्चे की कस्टडी/मुलाकात के बारे में स्पष्ट लिखित समझौता (MoU) तैयार करें।",
                "फैमिली कोर्ट में संयुक्त रूप से धारा 13B (या विशेष विवाह अधिनियम धारा 28) की प्रथम मोशन याचिका दायर करें।",
                "सुलह की संभावना न होने पर Amardeep Singh निर्णय का हवाला देकर 6 महीने की अवधि माफ करने की अर्जी दें।",
            ],
            auth_en="District Family Court / Mediation Centre / DLSA Free Legal Aid",
            auth_hi="जिला पारिवारिक न्यायालय (Family Court) / मध्यस्थता केंद्र / DLSA",
            helpline="15100 (NALSA Free Legal Aid)",
            auth_url="https://services.ecourts.gov.in/",
            time_years=1.0,
            time_note_en="Minimum 1 year of separate living is required before filing a Section 13B mutual divorce petition.",
            time_note_hi="धारा 13B याचिका दायर करने से पहले कम से कम 1 वर्ष का अलगाव आवश्यक है।",
            chips=["family_safety_or_maintenance"],
            notice_en=(
                "Checklist / Heads of Mutual Settlement (MoU) Before Family Court Filing:\n"
                "1. Separation Date: Living separately since [Date] (1+ year).\n"
                "2. Permanent Alimony / Maintenance: [Settled Amount & Schedule or Mutually Waived].\n"
                "3. Streedhan & Articles: [All articles exchanged/returned on Date].\n"
                "4. Child Custody & Visitation: [Custody with Parent A; Visitation schedule for Parent B].\n"
                "5. Pending Cases: [List of cases to be withdrawn/quashed]."
            ),
            notice_hi=(
                "फैमिली कोर्ट में आपसी समझौते (MoU) के मुख्य बिंदु:\n"
                "1. अलगाव की तिथि: [तारीख] से अलग रह रहे हैं (1+ वर्ष)।\n"
                "2. एकमुश्त भरण-पोषण (Alimony): [तय राशि व भुगतान विवरण]।\n"
                "3. स्त्रीधन व सामान: [वापसी की स्थिति]।\n"
                "4. बच्चे की कस्टडी व मुलाकात: [कस्टडी व मिलने का समय]।\n"
                "5. लंबित मामले: [वापस लिए जाने वाले मुकदमों का विवरण]।"
            ),
        ),
        make_card(
            card_id="family-child-custody-visitation",
            category="family_women",
            jurisdiction="IN",
            title_en="Child Custody, Interim Access & Non-Custodial Parent Visitation",
            title_hi="बच्चे की कस्टडी, अंतरिम संरक्षण और दूसरे अभिभावक के मिलने (Visitation) का अधिकार",
            sit_en=[
                "Spouse took away our child and is not letting me meet or talk to my kid for months",
                "How does Family Court decide child custody between mother and father in India",
                "Mother is not letting father have weekend visitation or video calls with child",
                "Husband forcibly snatched 3-year-old toddler from mother",
                "Can grandparents or father seek visitation rights during divorce proceedings",
                "What is the Guardian and Wards Act rule on custody of child under 5 years",
                "How to apply for urgent interim custody or visitation order in Family Court",
                "Spouse relocated child to another city without telling me",
            ],
            sit_hi=[
                "जीवनसाथी बच्चे को लेकर चला गया और मुझे महीनों से अपने बच्चे से मिलने या बात करने नहीं दे रहा",
                "भारत में फैमिली कोर्ट माता और पिता के बीच बच्चे की कस्टडी कैसे तय करता है",
                "तलाक के केस के दौरान पिता को बच्चे से मिलने (Visitation) या वीडियो कॉल का अधिकार कैसे मिलेगा",
                "spouse bachche se milne nahi de raha hai, visitation rights kaise lein",
                "5 saal se chhote bachche ki custody kisko milti hai",
                "पति ने 3 साल के बच्चे को मां से जबरन छीन लिया, तुरंत कस्टडी कैसे मिलेगी",
                "बच्चे की अंतरिम कस्टडी के लिए फैमिली कोर्ट में अर्जी कैसे लगाएं",
                "child custody and weekend visitation application",
            ],
            act="Guardians and Wards Act, 1890 & Hindu Minority and Guardianship Act, 1956",
            section="GWA Sec 7, 12 & 25 + HMGA Sec 6(a) (Welfare of Child)",
            passage=(
                "In appointing or declaring the guardian of a minor, the Court shall be guided by what, consistently "
                "with the law to which the minor is subject, appears in the circumstances to be for the welfare of the "
                "minor; custody of a minor who has not completed five years shall ordinarily be with the mother."
            ),
            url="https://www.indiacode.nic.in/",
            plain_en=(
                "Indian courts treat the **best welfare of the child**—not either parent's ego or superior income—as the "
                "paramount test. Custody of children under 5 ordinarily stays with the mother (subject to welfare), while "
                "the non-custodial parent has a recognized right to regular visitation, video calls, and holiday access unless harmful to the child."
            ),
            plain_hi=(
                "न्यायालय माता-पिता की आय के बजाय **बच्चे के सर्वोत्तम कल्याण** को सर्वोपरि मानता है। सामान्यतः 5 वर्ष से छोटे "
                "बच्चे की कस्टडी मां के पास रहती है, लेकिन दूसरे अभिभावक को भी बच्चे से नियमित मिलने, वीडियो कॉल और छुट्टियों "
                "में समय बिताने का पूरा अधिकार (Visitation) मिलता है।"
            ),
            limits_en=(
                "Custody and visitation schedules are decided solely by the Family/District Court based on child's "
                "schooling, stability, and child's intelligent preference (when older)."
            ),
            limits_hi=(
                "कस्टडी व मिलने का समय फैमिली कोर्ट बच्चे की पढ़ाई, स्थिरता व इच्छा (बड़े होने पर) को देखकर तय करता है।"
            ),
            ev_en=[
                "Child's birth certificate, school fee/enrollment records, and medical records",
                "Screenshots/messages showing denial of access or forcible removal",
                "Proof of stable home environment, schooling support, and care involvement",
                "Interim application under Guardians and Wards Act Sec 12 (or PWDVA Sec 21)",
            ],
            ev_hi=[
                "बच्चे का जन्म प्रमाण पत्र, स्कूल व मेडिकल रिकॉर्ड",
                "बच्चे से मिलने से रोकने या जबरन ले जाने के मैसेज/सबूत",
                "बच्चे की देखभाल व सुरक्षित माहौल का विवरण",
                "GWA धारा 12 (या घरेलू हिंसा कानून धारा 21) के तहत अंतरिम आवेदन",
            ],
            steps_en=[
                "File an application for Guardianship/Custody & Urgent Interim Visitation (GWA Sec 7/12/25) in the Family Court where the child ordinarily resides.",
                "If a mother faces domestic violence and child was snatched, she can also seek immediate temporary custody under PWDVA Section 21.",
                "Request structured weekly video calls, weekend access, and shared school-vacation access through court mediation.",
            ],
            steps_hi=[
                "जहां बच्चा सामान्यतः रहता है, वहां के फैमिली कोर्ट में GWA धारा 7/12/25 के तहत कस्टडी व अंतरिम मुलाकात की अर्जी दें।",
                "यदि घरेलू हिंसा के दौरान बच्चे को छीना गया है, तो महिला PWDVA धारा 21 में भी तत्काल अस्थायी कस्टडी मांग सकती है।",
                "कोर्ट मध्यस्थता के जरिए साप्ताहिक वीडियो कॉल और सप्ताहांत/छुट्टियों में मिलने का स्पष्ट शेड्यूल तय कराएं।",
            ],
            auth_en="Family Court (Child's Ordinary Residence) / District Legal Services Authority",
            auth_hi="पारिवारिक न्यायालय (Family Court) / जिला विधिक सेवा प्राधिकरण",
            helpline="15100 / 1098 (Childline if child unsafe)",
            auth_url="https://services.ecourts.gov.in/",
            chips=["family_safety_or_maintenance"],
            notice_en=(
                "Subject: Request for Child Access & Regular Visitation Schedule — Minor [Child Name]\n\n"
                "To [Other Parent Name],\n\n"
                "I have not been permitted to meet or speak with our minor child [Child Name] since [Date]. In the best interest and emotional "
                "welfare of the child, kindly agree to regular video calls and weekend visitation starting [Date], failing which I will seek "
                "interim custody and visitation orders from the Family Court under the Guardians and Wards Act.\n\n"
                "Sincerely,\n[Your Name]\n[Phone / Date]"
            ),
            notice_hi=(
                "विषय: बच्चे से नियमित मिलने व बातचीत (Visitation) की व्यवस्था का अनुरोध — [बच्चे का नाम]\n\n"
                "सेवा में [माता/पिता का नाम],\n\n"
                "दिनांक [तारीख] से मुझे हमारे बच्चे [बच्चे का नाम] से मिलने या बात करने नहीं दिया जा रहा है। बच्चे के मानसिक व भावनात्मक "
                "कल्याण हेतु कृपया नियमित वीडियो कॉल व साप्ताहिक मुलाकात की अनुमति दें, अन्यथा मुझे फैमिली कोर्ट में अर्जी देनी होगी।\n\n"
                "भवदीय,\n[आपका नाम]\n[मोबाइल / दिनांक]"
            ),
        ),
        make_card(
            card_id="family-ancestral-property-daughter-rights",
            category="family_women",
            jurisdiction="IN",
            title_en="Daughter's Equal Share in Ancestral / Joint Family Property",
            title_hi="पैतृक संपत्ति में बेटी का बेटे के बराबर जन्मसिद्ध हिस्सा (हिंदू उत्तराधिकार धारा 6)",
            sit_en=[
                "My brothers are dividing ancestral land and refusing to give me my share because I am married",
                "Father passed away before 2005, do daughters still have equal share in ancestral property",
                "Brothers got mutation done secretly in revenue records excluding sisters",
                "Can a married daughter claim equal coparcenary share in grandfather's Hindu ancestral property",
                "Brothers forcing sister to sign relinquishment deed without paying any share",
                "What did Supreme Court Vineeta Sharma judgment decide on daughter's property rights",
                "Mother and sisters excluded from father's intestate self-acquired property",
                "How to challenge illegal property partition that left out daughters",
            ],
            sit_hi=[
                "मेरे भाई शादीशुदा होने का बहाना बनाकर पैतृक जमीन में मेरा हिस्सा देने से मना कर रहे हैं",
                "पिताजी का निधन 2005 से पहले हुआ था, क्या फिर भी बेटी को पैतृक संपत्ति में बराबर हक मिलेगा",
                "भाइयों ने बहनों का नाम हटवाकर चुपचाप जमीन का दाखिल-खारिज अपने नाम करा लिया",
                "shadi ke baad beti ko paitrik sampatti me barabar hissa milta hai kya",
                "bhai zabardasti relinquishment deed / haq tyag patra sign karwa rahe hain",
                "पिता बिना वसीयत किए गुजर गए, क्या मां और बेटियों को बराबर हिस्सा मिलेगा",
                "हिंदू उत्तराधिकार अधिनियम धारा 6 और विनीता शर्मा सुप्रीम कोर्ट फैसले का नियम क्या है",
                "ancestral property partition me sister ko exclude kar diya gaya",
            ],
            act="Hindu Succession Act, 1956 (as amended 2005)",
            section="Section 6 & Section 8 (Vineeta Sharma v. Rakesh Sharma, SC 2020)",
            passage=(
                "In a Joint Hindu Family governed by Mitakshara law, the daughter of a coparcener shall by birth "
                "become a coparcener in her own right in the same manner as the son, and have the same rights in the "
                "coparcenary property as she would have had if she had been a son, irrespective of marriage or whether the father was alive on 9 Sep 2005."
            ),
            url="https://www.indiacode.nic.in/",
            plain_en=(
                "Under Section 6 (2005 Amendment) and the Supreme Court's 2020 Vineeta Sharma ruling, a daughter—married "
                "or unmarried—is an equal coparcener by birth in Hindu ancestral property, even if her father died "
                "before 2005 (unless a registered partition occurred before 20 Dec 2004). Never sign a release/relinquishment deed under pressure."
            ),
            plain_hi=(
                "हिंदू उत्तराधिकार अधिनियम की धारा 6 और सुप्रीम कोर्ट के विनीता शर्मा (2020) फैसले के अनुसार, विवाहित या "
                "अविवाहित बेटी का पैतृक संपत्ति में जन्म से ही बेटे के बराबर अधिकार है—भले ही पिता की मृत्यु 2005 से पहले "
                "हुई हो (जब तक 20 दिसंबर 2004 से पहले पंजीकृत बंटवारा न हो चुका हो)। दबाव में हक त्याग पत्र (Relinquishment Deed) न साइन करें।"
            ),
            limits_en=(
                "If a father leaves self-acquired property with a valid Will, distribution follows the Will; if intestate, "
                "mother, widow, sons, and daughters inherit equally as Class I heirs under Section 8. Muslim/Christian succession follows separate personal laws."
            ),
            limits_hi=(
                "स्व-अर्जित संपत्ति में वैध वसीयत होने पर वसीयत लागू होती है; बिना वसीयत के धारा 8 के तहत सभी प्रथम श्रेणी उत्तराधिकारियों को बराबर हिस्सा मिलता है।"
            ),
            ev_en=[
                "Family genealogy chart, father's/grandfather's death certificates",
                "Revenue/land records (7/12 extract, Khatauni, Jamabandi, or Municipal property tax records)",
                "Any mutation order or secret partition deed excluding female heirs",
                "Registered Legal Notice demanding partition and objecting to sale/transfer",
            ],
            ev_hi=[
                "परिवार की वंशावली व पिता/दादाजी का मृत्यु प्रमाण पत्र",
                "जमीन के रिकॉर्ड (खतौनी, जमाबंदी, 7/12 या नगर निगम संपत्ति रिकॉर्ड)",
                "चुपचाप किए गए दाखिल-खारिज या बंटवारे की प्रति",
                "बंटवारे की मांग व बिक्री रोकने का रजिस्टर्ड लीगल नोटिस",
            ],
            steps_en=[
                "Do NOT sign any 'Relinquishment / Release Deed' or blank paper; obtain certified revenue/property extracts.",
                "File a written objection before the Tehsildar / Sub-Registrar to halt illegal mutation or third-party sale.",
                "Send a legal notice and file a Civil Partition & Injunction Suit claiming your equal coparcenary/Class-I share.",
            ],
            steps_hi=[
                "किसी भी 'हक त्याग पत्र' या कोरे कागज पर हस्ताक्षर न करें; जमीन/मकान के प्रमाणित रिकॉर्ड निकलवाएं।",
                "अवैध दाखिल-खारिज या बिक्री रोकने के लिए तहसीलदार व सब-रजिस्ट्रार के समक्ष लिखित आपत्ति दर्ज करें।",
                "लीगल नोटिस भेजकर सिविल कोर्ट में बंटवारे व रोक (Partition & Injunction) का मुकदमा दायर करें।",
            ],
            auth_en="Civil Court (Partition Suit) / Tehsildar (Mutation Objection) / DLSA (15100)",
            auth_hi="सिविल न्यायालय (बंटवारा वाद) / तहसीलदार / जिला विधिक सेवा प्राधिकरण",
            helpline="15100 (NALSA Free Legal Aid)",
            auth_url="https://services.ecourts.gov.in/",
            time_years=12.0,
            time_note_en="Limitation for recovery/exclusion after open ouster is 12 years (Art. 110 Limitation Act); act promptly to prevent third-party sale.",
            time_note_hi="संपत्ति से बहिष्कार के मामलों में सामान्य सीमा 12 वर्ष है, लेकिन बिक्री रोकने हेतु तुरंत कार्रवाई करें।",
            chips=["family_safety_or_maintenance"],
            notice_en=(
                "Subject: Legal Notice Demanding Equal Coparcenary / Inheritance Partition & Objection to Alienation\n\n"
                "To [Brother(s) / Co-Heirs],\n\n"
                "As a legal heir / coparcener under Section 6/8 of the Hindu Succession Act, 1956, I hold an equal undivided share in "
                "the property at [Property Description]. Any unilateral mutation or sale without my written consent is void. Kindly agree "
                "to an amicable partition within 15 days, failing which I will file a Partition & Injunction Suit.\n\n"
                "Sincerely,\n[Your Name]\n[Phone / Date]"
            ),
            notice_hi=(
                "विषय: पैतृक/विरासत संपत्ति में बराबर हिस्से के बंटवारे की मांग व बिक्री पर आपत्ति\n\n"
                "सेवा में [भाई / अन्य उत्तराधिकारी],\n\n"
                "हिंदू उत्तराधिकार अधिनियम, 1956 की धारा 6/8 के तहत [संपत्ति विवरण] में मेरा जन्मसिद्ध बराबर का हिस्सा है। मेरी लिखित "
                "सहमति के बिना किया गया कोई भी नामांतरण या बिक्री अवैध होगी। कृपया 15 दिनों में विधिवत बंटवारा करें, अन्यथा मैं सिविल कोर्ट में वाद दायर करूंगी।\n\n"
                "भवदीय,\n[आपका नाम]\n[मोबाइल / दिनांक]"
            ),
        ),
        make_card(
            card_id="family-senior-citizen-eviction-gift-deed",
            category="family_women",
            jurisdiction="IN",
            title_en="Senior Citizen Revoking Gift Deed or Evicting Abusive Children (Sec 23)",
            title_hi="देखभाल न करने पर वरिष्ठ नागरिक द्वारा गिफ्ट डीड रद्द करना व बेदखली (धारा 23)",
            sit_en=[
                "Elderly parents transferred house to son by gift deed and now son throws them out or neglects them",
                "Son and daughter-in-law are abusing old parents in parents' own house and won't leave",
                "Can senior citizen cancel property gift deed under Section 23 when child refuses care",
                "Elderly father wants to evict abusive son from self-acquired house",
                "Transferred flat to children on promise of care, now they stopped food and medicine",
                "How does Senior Citizens Maintenance Tribunal cancel gift deed",
                "Old mother being harassed inside her own flat by son",
                "Senior citizen property transfer revocation under 2007 Act",
            ],
            sit_hi=[
                "बुजुर्ग माता-पिता ने बेटे को गिफ्ट डीड से मकान दिया और अब वह देखभाल नहीं करता व बाहर निकाल रहा है",
                "बेटा और बहू बुजुर्ग माता-पिता के ही घर में उनसे मारपीट व बदसलूकी कर रहे हैं और घर नहीं छोड़ रहे",
                "क्या देखभाल न करने पर वरिष्ठ नागरिक धारा 23 के तहत गिफ्ट डीड रद्द करा सकते हैं",
                "budhe maa baap ne gift deed kar di ab beta khana dawa nahi de raha",
                "apne hi ghar se badsalooki karne wale bete ko kaise nikalein",
                "वरिष्ठ नागरिक भरण-पोषण ट्रिब्यूनल में गिफ्ट डीड रद्द करने की अर्जी कैसे दें",
                "स्व-अर्जित मकान में बुजुर्गों का अधिकार व बेदखली आदेश",
                "Senior Citizens Act Section 23 gift deed cancellation",
            ],
            act="Maintenance and Welfare of Parents and Senior Citizens Act, 2007",
            section="Section 23 & State Eviction Rules",
            passage=(
                "Where any senior citizen who, after the commencement of this Act, has transferred by way of gift or "
                "otherwise, his property, subject to the condition that the transferee shall provide the basic amenities "
                "and basic physical needs to the transferor and such transferee refuses or fails to provide such amenities "
                "and physical needs, the said transfer of property shall be deemed to have been made by fraud or coercion "
                "and shall at the option of the transferor be declared void by the Tribunal."
            ),
            url="https://www.indiacode.nic.in/",
            plain_en=(
                "Under Section 23 of the Senior Citizens Act, 2007, if a senior citizen gifted/transferred property "
                "after 2007 subject to a condition of care (and the child fails to provide basic needs), the Maintenance "
                "Tribunal (SDM) can declare that transfer void—without costly civil litigation. Senior citizens can also seek eviction of abusive children from their self-acquired home."
            ),
            plain_hi=(
                "वरिष्ठ नागरिक अधिनियम, 2007 की धारा 23 के तहत, यदि 2007 के बाद देखभाल की शर्त पर संपत्ति गिफ्ट/ट्रांसफर "
                "की गई थी और संतान बुनियादी देखभाल नहीं करती, तो भरण-पोषण ट्रिब्यूनल (SDM) उस ट्रांसफर को शून्य/रद्द घोषित "
                "कर सकता है। साथ ही बुजुर्ग अपने स्व-अर्जित घर से उत्पीड़न करने वाली संतान की बेदखली भी करा सकते हैं।"
            ),
            limits_en=(
                "Supreme Court (Sudesh Chhikara) clarified that for Section 23 cancellation, the condition of providing "
                "basic amenities/needs must be evidenced in or linked to the transfer deed; monthly maintenance (Sec 5) remains available regardless."
            ),
            limits_hi=(
                "सुप्रीम कोर्ट के अनुसार धारा 23 में डीड रद्द कराने हेतु देखभाल की शर्त का डीड में उल्लेख होना आवश्यक होता है; मासिक भरण-पोषण (धारा 5) हर स्थिति में देय है।"
            ),
            ev_en=[
                "Registered Gift Deed / Property Transfer Deed and original ownership papers",
                "Senior citizen's Aadhaar/age proof (60+ years)",
                "Evidence of neglect, denial of food/medicine, or abuse (medical bills, police/14567 complaints)",
                "Petition before the Maintenance Tribunal (SDM / District Magistrate)",
            ],
            ev_hi=[
                "पंजीकृत गिफ्ट डीड / ट्रांसफर डीड और मालिकाना दस्तावेज",
                "वरिष्ठ नागरिक का आयु प्रमाण पत्र (60+ वर्ष)",
                "उपेक्षा, दवाई/भोजन रोकने या दुर्व्यवहार के सबूत (पुलिस/14567 शिकायत)",
                "भरण-पोषण ट्रिब्यूनल (SDM / जिला मजिस्ट्रेट) के समक्ष आवेदन",
            ],
            steps_en=[
                "Call the Elderline Helpline (14567) or 112 immediately if facing physical abuse or lock-out.",
                "File a petition before the Maintenance Tribunal (usually Sub-Divisional Magistrate / SDM) under Section 5 (maintenance) and Section 23 (voiding gift deed) or District Magistrate eviction rules.",
                "No advocate is strictly mandatory before the Tribunal—free legal aid is available via 15100.",
            ],
            steps_hi=[
                "यदि शारीरिक दुर्व्यवहार या घर से निकालने की स्थिति है, तो तुरंत एल्डरलाइन 14567 या 112 पर कॉल करें।",
                "SDM (भरण-पोषण ट्रिब्यूनल) के समक्ष धारा 5 (मासिक भरण-पोषण) व धारा 23 (गिफ्ट डीड रद्द) या जिला मजिस्ट्रेट के पास बेदखली की अर्जी दें।",
                "ट्रिब्यूनल में वकील की अनिवार्यता नहीं है; निःशुल्क सहायता हेतु 15100 पर कॉल करें।",
            ],
            auth_en="Maintenance Tribunal (SDM) / District Magistrate / Elderline (14567)",
            auth_hi="भरण-पोषण अधिकरण (SDM) / जिला मजिस्ट्रेट / एल्डरलाइन (14567)",
            helpline="14567 / 112 / 15100",
            auth_url="https://socialjustice.gov.in/",
            chips=["family_safety_or_maintenance"],
            notice_en=(
                "Subject: Petition under Sections 5 & 23, Maintenance and Welfare of Parents and Senior Citizens Act, 2007\n\n"
                "To The Presiding Officer, Maintenance Tribunal (SDM),\n[District & State]\n\n"
                "I, [Senior Citizen Name], aged [Age] years, transferred [Property] via Gift Deed dated [Date] to [Son/Relative Name] "
                "with the expectation/condition of basic care. The respondent has neglected my basic needs/subjected me to abuse. "
                "Kindly declare the transfer void under Section 23, award monthly maintenance under Section 5, and protect my peaceful residence.\n\n"
                "Applicant: [Your Name]\n[Phone / Date]"
            ),
            notice_hi=(
                "विषय: वरिष्ठ नागरिक अधिनियम, 2007 की धारा 5 व 23 के अंतर्गत आवेदन\n\n"
                "सेवा में पीठासीन अधिकारी, भरण-पोषण अधिकरण (SDM),\n[जिला व राज्य]\n\n"
                "मैं [वरिष्ठ नागरिक का नाम], उम्र [उम्र] वर्ष, ने अपनी संपत्ति [विवरण] दिनांक [तारीख] की डीड द्वारा देखभाल की शर्त पर "
                "[नाम] को दी थी, लेकिन अब वे भोजन, दवा व सम्मानजनक निवास से वंचित कर रहे हैं। कृपया धारा 23 में डीड शून्य घोषित करें व धारा 5 में भरण-पोषण दिलाएं।\n\n"
                "आवेदक: [आपका नाम]\n[मोबाइल / दिनांक]"
            ),
        ),
    ],
    "09_rent_mh.json": [
        make_card(
            card_id="rent-mh-excessive-rent-hike",
            category="rent",
            jurisdiction="MH",
            title_en="Maharashtra: Excessive Rent Hike & Standard Rent Protection",
            title_hi="महाराष्ट्र: मनमानी किराया बढ़ोतरी और मानक किराया (Standard Rent) सुरक्षा",
            sit_en=[
                "Mumbai landlord suddenly increased my flat rent by 40% mid-year against agreement",
                "Pune flat owner demanding exorbitant rent increase before Leave and Licence ends",
                "What is the legal annual rent increase limit under Maharashtra Rent Control Act",
                "Pagdi tenant in Mumbai being pressured with illegal 500% rent hike",
                "Landlord demanding 'pagdi' or illegal premium to renew old tenancy in Maharashtra",
                "How to apply to fix Standard Rent in Maharashtra Small Causes Court",
                "Thane landlord threatening eviction unless I pay double rent immediately",
                "Owner increasing rent every 3 months without written agreement clause",
            ],
            sit_hi=[
                "मुंबई में मकान मालिक ने बीच साल में ही अचानक किराया 40% बढ़ा दिया है",
                "पुणे में लीव एंड लाइसेंस अवधि के बीच में मकान मालिक मनमाना किराया मांग रहा है",
                "महाराष्ट्र किराया नियंत्रण अधिनियम के तहत सालाना किराया बढ़ाने की वैध सीमा क्या है",
                "mumbai pagdi flat me landlord achanak bahut zyada kiraya maang raha hai",
                "pune me agreement ke beech me rent badha diya hai",
                "महाराष्ट्र में मानक किराया (Standard Rent) तय कराने के लिए कोर्ट में अर्जी कैसे दें",
                "नए रिन्यूअल पर मालिक अवैध पगड़ी या प्रीमियम की मांग कर रहा है",
                "Maharashtra Rent Control Act Section 8 & 11 rent increase limit",
            ],
            act="Maharashtra Rent Control Act, 1999",
            section="Sections 8, 11 & 16 (Standard Rent & Permitted Increase)",
            passage=(
                "For protected tenancies governed by the Act, a landlord may increase standard rent by not more than "
                "4% per annum (plus permitted increases for structural repairs/municipal taxes under Sections 11–13), "
                "and demanding unlawful excess rent or premium is prohibited; Leave & Licence fees are governed by contract terms."
            ),
            url="https://maharera.maharashtra.gov.in/",
            plain_en=(
                "In Maharashtra, **protected tenancies (including Pagdi)** have strict rent-increase caps (4% per annum "
                "plus specific repair/tax increases under Sections 11–13), and you can apply to the Court under Section 8 "
                "to fix Standard Rent. For **11-month Leave & Licence**, the owner cannot raise rent mid-term above the registered contract."
            ),
            plain_hi=(
                "महाराष्ट्र में **संरक्षित किरायेदारी (पगड़ी सहित)** में किराया बढ़ोतरी की सीमा 4% प्रतिवर्ष (तथा धारा 11–13 के तहत "
                "मरम्मत/कर वृद्धि) तय है और आप धारा 8 में मानक किराया तय करा सकते हैं। **लीव एंड लाइसेंस** में अनुबंध अवधि के "
                "दौरान तय किराए से अधिक नहीं बढ़ाया जा सकता।"
            ),
            limits_en=(
                "Leave & Licence agreements are primarily governed by agreed licence fee and Section 24; banks, PSUs, "
                "and companies with paid-up capital >= Rs 1 crore are exempt from Act protection under Section 3(1)(b)."
            ),
            limits_hi=(
                "लीव एंड लाइसेंस में अनुबंधित शुल्क लागू होता है और 1 करोड़+ पूंजी वाली कंपनियां धारा 3(1)(b) के तहत बाहर हैं।"
            ),
            ev_en=[
                "Registered Leave & Licence or old Tenancy / Pagdi rent receipts",
                "Written WhatsApp/email demands from landlord asking for mid-term hike or illegal premium",
                "Bank transfer history showing timely payment of agreed rent",
                "Municipal tax / repair notices (if landlord claims Sec 11/12 increase)",
            ],
            ev_hi=[
                "रजिस्टर्ड लीव एंड लाइसेंस या पुरानी किरायेदारी / पगड़ी रसीदें",
                "मकान मालिक द्वारा भेजी गई मनमानी बढ़ोतरी की व्हाट्सएप/ईमेल मांग",
                "नियमित किराया भुगतान का बैंक स्टेटमेंट",
                "नगर निगम कर या मरम्मत का कोई नोटिस (यदि लागू हो)",
            ],
            steps_en=[
                "Check whether your occupancy is a Protected Tenancy (Pagdi/old rent) or a fixed-term Leave & Licence.",
                "Reply in writing refusing mid-term unilateral hikes (for Licence) or citing the 4% statutory cap (for protected tenancies) while paying the lawful rent by bank/cheque.",
                "If harassed or landlord refuses rent receipts, send rent by money order/bank transfer and approach the Small Causes Court (Mumbai/Pune/Nagpur) under Sec 8.",
            ],
            steps_hi=[
                "जांचें कि आपका अनुबंध संरक्षित किरायेदारी (पगड़ी) है या निर्धारित अवधि का लीव एंड लाइसेंस।",
                "लिखित में अवैध बढ़ोतरी से इनकार करें और तय वैध किराया बैंक ट्रांसफर/चेक से समय पर चुकाते रहें।",
                "उत्पीड़न होने पर मुंबई/पुणे/नागपुर स्मॉल कॉज कोर्ट (या सिविल कोर्ट) में धारा 8 के तहत मानक किराए की अर्जी दें।",
            ],
            auth_en="Small Causes Court (Mumbai/Pune/Nagpur) / Civil Judge (Junior Division) in MH",
            auth_hi="स्मॉल कॉज कोर्ट (मुंबई/पुणे/नागपुर) / सिविल जज न्यायालय (महाराष्ट्र)",
            helpline="15100 (Maharashtra SLSA / DLSA)",
            auth_url="https://services.ecourts.gov.in/",
            chips=["rent_mh_agreement_type"],
            notice_en=(
                "Subject: Objection to Unilateral / Excessive Rent Hike — Premises [MH Address]\n\n"
                "To [Landlord / Licensor Name],\n\n"
                "With reference to your demand dated [Date] to increase monthly rent/licence fee to INR [New Amount], "
                "please note that under our registered agreement [or Sections 8 & 11 of the Maharashtra Rent Control Act, 1999], "
                "unilateral mid-term or excessive hikes are impermissible. I am tendering the lawful rent of INR [Agreed Amount] via bank transfer.\n\n"
                "Sincerely,\n[Your Name]\n[Phone / Date]"
            ),
            notice_hi=(
                "विषय: मनमानी व अत्यधिक किराया बढ़ोतरी पर आपत्ति — पता [महाराष्ट्र पता]\n\n"
                "सेवा में [मकान मालिक का नाम],\n\n"
                "दिनांक [तारीख] को आपके द्वारा मांगे गए बढ़े हुए किराए रुपये [नई राशि] पर आपत्ति है। हमारे पंजीकृत अनुबंध "
                "[अथवा महाराष्ट्र किराया नियंत्रण अधिनियम, 1999 की धारा 8 व 11] के तहत ऐसी एकतरफा बढ़ोतरी अमान्य है। मैं वैध किराया रुपये [राशि] बैंक से भेज रहा हूं।\n\n"
                "भवदीय,\n[आपका नाम]\n[मोबाइल / दिनांक]"
            ),
        ),
        make_card(
            card_id="rent-mh-landlord-entry-privacy",
            category="rent",
            jurisdiction="MH",
            title_en="Maharashtra: Landlord Entering Flat Without Notice or Harassing Tenant",
            title_hi="महाराष्ट्र: बिना पूर्व सूचना के मकान मालिक का फ्लैट में घुसना या निजता भंग करना",
            sit_en=[
                "Pune landlord enters my rented flat using duplicate keys when I am at office",
                "Mumbai flat owner comes unannounced late at night threatening female tenants",
                "Landlord showing flat to brokers every day without my prior permission",
                "Owner unlocked my rented apartment in my absence in Thane",
                "Can landlord keep duplicate key and enter Maharashtra flat without notice",
                "Landlord harassing tenant by banging on door and entering bedrooms",
                "Flat owner threatening to throw out belongings when tenant is away",
                "Tenant privacy rights in Maharashtra Leave and Licence flat",
            ],
            sit_hi=[
                "मेरे ऑफिस जाने के बाद पुणे में मकान मालिक डुप्लीकेट चाबी से फ्लैट में घुस जाता है",
                "मुंबई में मकान मालिक बिना बताए रात में आकर महिला किरायेदारों को परेशान करता है",
                "बिना पूर्व अनुमति के मालिक रोज ब्रोकर्स को लेकर किराए के फ्लैट में घुस आता है",
                "landlord duplicate chabi se bina bataye flat me aa jata hai",
                "Maharashtra me tenant privacy aur landlord entry notice rule kya hai",
                "मेरी गैर-मौजूदगी में मालिक ने फ्लैट का ताला खोलकर सामान की तलाशी ली",
                "मकान मालिक दरवाजा पीटकर या अंदर घुसकर धमका रहा है",
                "ghar khali karwane ke liye landlord roz ghar me ghus kar pareshan kar raha hai",
            ],
            act="Maharashtra Rent Control Act, 1999 (Sec 28) & Bharatiya Nyaya Sanhita (BNS), 2023",
            section="MH Rent Act Sec 28 & BNS Sec 329 (Criminal Trespass)",
            passage=(
                "A tenant/licensee in exclusive possession is entitled to peaceful enjoyment and privacy; landlord "
                "inspection is permitted only at reasonable times after prior notice (MH Rent Act Sec 28). Unauthorized "
                "entry using duplicate keys or intimidation constitutes criminal trespass under BNS Sec 329."
            ),
            url="https://www.indiacode.nic.in/",
            plain_en=(
                "Once you are in exclusive possession of a rented flat in Maharashtra, the landlord cannot barge in "
                "unannounced or enter using duplicate keys in your absence—even for showing to prospective tenants, "
                "prior notice and reasonable daytime hours are required under MH Rent Act Sec 28. Unlawful entry is trespass under BNS 329."
            ),
            plain_hi=(
                "महाराष्ट्र में किराए के फ्लैट पर आपका कब्जा होने के बाद मकान मालिक बिना पूर्व सूचना के अंदर नहीं आ सकता "
                "और न ही आपकी गैर-मौजूदगी में डुप्लीकेट चाबी का उपयोग कर सकता है (धारा 28 के तहत केवल उचित समय व पूर्व "
                "सूचना पर ही निरीक्षण संभव है)। अनधिकृत प्रवेश BNS धारा 329 के तहत अपराध है।"
            ),
            limits_en=(
                "Emergency repairs (such as burst pipe/fire) permit urgent entry; check specific inspection notice hours in your agreement."
            ),
            limits_hi=(
                "आपातकालीन मरम्मत (जैसे पानी की पाइप फटना या आग) में त्वरित प्रवेश मान्य होता है।"
            ),
            ev_en=[
                "CCTV / video doorbell footage or society security register showing unannounced entry",
                "Agreement clause on exclusive possession and inspection notice",
                "Written WhatsApp/email warning asking landlord to give 24-hr prior notice",
                "112 / police NC or FIR record if intrusion or intimidation occurred",
            ],
            ev_hi=[
                "CCTV, डोरबेल वीडियो या सोसायटी गेट रजिस्टर में अनधिकृत प्रवेश का प्रमाण",
                "अनुबंध की शर्त जिसमें पूर्व सूचना का उल्लेख हो",
                "मकान मालिक को पूर्व सूचना (24 घंटे) देने के लिए भेजा गया लिखित मैसेज",
                "यदि धमकी या प्रवेश हुआ हो तो 112 व पुलिस शिकायत की प्रति",
            ],
            steps_en=[
                "Send a polite written message stating that under Section 28 of the MH Rent Act and your agreement, entry requires prior notice and your presence.",
                "Alert the Housing Society Managing Committee/Security not to permit unannounced entry without your confirmation.",
                "If the landlord enters with duplicate keys or intimidates you, call 112 immediately and lodge a BNS Sec 329 trespass complaint.",
            ],
            steps_hi=[
                "मकान मालिक को लिखित मैसेज भेजें कि MH Rent Act धारा 28 के तहत बिना पूर्व सूचना व आपकी उपस्थिति के प्रवेश वर्जित है।",
                "हाउसिंग सोसायटी सुरक्षा गार्ड/कमेटी को सूचित करें कि आपकी अनुमति के बिना किसी को अंदर न आने दें।",
                "डुप्लीकेट चाबी से घुसने या धमकाने पर तुरंत 112 पर कॉल करें और BNS धारा 329 में शिकायत दर्ज कराएं।",
            ],
            auth_en="Maharashtra Police (112) / Housing Society / Civil & Small Causes Court",
            auth_hi="महाराष्ट्र पुलिस (112) / हाउसिंग सोसायटी / सिविल व स्मॉल कॉज कोर्ट",
            helpline="112 / 181 (if woman harassed) / 15100",
            auth_url="https://services.ecourts.gov.in/",
            chips=["rent_mh_agreement_type", "criminal_money_or_threat"],
            notice_en=(
                "Subject: Notice Against Unannounced Entry & Violation of Peaceful Possession — [MH Flat Address]\n\n"
                "To [Landlord / Licensor Name],\n\n"
                "On [Date], you entered [Flat Address] without prior notice or my consent. Under Section 28 of the Maharashtra Rent Control Act, "
                "1999 and my agreement, inspection is permitted only at reasonable times after prior notice. Kindly refrain from unannounced entry or "
                "using duplicate keys, failing which I will report criminal trespass (BNS Sec 329).\n\n"
                "Sincerely,\n[Your Name]\n[Phone / Date]"
            ),
            notice_hi=(
                "विषय: बिना पूर्व सूचना फ्लैट में प्रवेश व निजता भंग करने पर आपत्ति — [फ्लैट पता]\n\n"
                "सेवा में [मकान मालिक का नाम],\n\n"
                "दिनांक [तारीख] को आपने बिना पूर्व सूचना व मेरी अनुमति के मेरे किराए के फ्लैट में प्रवेश किया। महाराष्ट्र किराया नियंत्रण "
                "अधिनियम की धारा 28 के तहत केवल पूर्व सूचना व उचित समय पर ही निरीक्षण संभव है। कृपया आगे बिना सूचना प्रवेश न करें, अन्यथा BNS 329 में शिकायत की जाएगी।\n\n"
                "भवदीय,\n[आपका नाम]\n[मोबाइल / दिनांक]"
            ),
        ),
        make_card(
            card_id="rent-mh-society-discrimination-noc",
            category="rent",
            jurisdiction="MH",
            title_en="Maharashtra: Housing Society Blocking Tenants, Bachelors, or Charging Illegal Fees",
            title_hi="महाराष्ट्र: हाउसिंग सोसायटी द्वारा किरायेदार/बैचलर को रोकना या अवैध शिफ्टिंग/NOC शुल्क लेना",
            sit_en=[
                "Mumbai housing society is refusing NOC to unmarried bachelor tenants despite valid agreement",
                "Pune cooperative society demanding Rs 15,000 shifting or move-in charges from tenant",
                "Society charging 500% higher non-occupancy charges from flat owner",
                "CHS committee blocking tenant from using lift or parking even after paying maintenance",
                "Housing society imposing arbitrary ban on single women or bachelors in Maharashtra",
                "Society secretary refusing police verification NOC without illegal donation",
                "Can a Maharashtra co-op housing society charge Rs 10,000 shifting fee",
                "Society cutting off guest entry or amenities to force tenant out",
            ],
            sit_hi=[
                "मुंबई की हाउसिंग सोसायटी वैध एग्रीमेंट के बाद भी बैचलर किरायेदार को रहने से रोक रही है",
                "पुणे की कोऑपरेटिव सोसायटी फ्लैट में शिफ्ट होने पर 15,000 रुपये अवैध शिफ्टिंग चार्ज मांग रही है",
                "सोसायटी मकान मालिक से 10% से ज्यादा अवैध नॉन-ऑक्यूपेंसी चार्ज वसूल रही है",
                "Maharashtra society shifting charges / bachelor tenant ban illegal hai kya",
                "housing society tenant ko lift ya parking use karne se rok rahi hai",
                "सोसायटी सेक्रेटरी बिना अवैध चंदा लिए किरायेदार एनओसी देने से मना कर रहा है",
                "महाराष्ट्र मॉडल बायलॉज के तहत सोसायटी लिफ्ट या सुविधाएं बंद कर सकती है क्या",
                "CHS non-occupancy charge 10 percent limit Deputy Registrar complaint",
            ],
            act="Maharashtra Co-operative Societies Act, 1960 & Model Bye-laws (Bye-laws 43 & 71) + Govt Circular 2001",
            section="MCS Act Sec 91 & Govt Non-Occupancy Circular (10% Cap)",
            passage=(
                "Under Maharashtra Government Circular dated 1 Aug 2001 and Model Bye-law 43, a co-operative housing "
                "society cannot charge Non-Occupancy Charges exceeding 10% of service charges (excluding municipal taxes), "
                "cannot arbitrarily refuse occupancy after valid Leave & Licence + police intimation, and cannot impose "
                "unauthorized shifting/donation fees."
            ),
            url="https://sahakarayukta.maharashtra.gov.in/",
            plain_en=(
                "In Maharashtra Cooperative Housing Societies (CHS), non-occupancy charges are strictly capped at **10% "
                "of service charges** (not total bill), societies cannot demand arbitrary Rs 5,000–25,000 shifting "
                "fees/donations, and cannot deny lift/water/common amenities to valid tenants. Complain to the Deputy Registrar of Co-operative Societies."
            ),
            plain_hi=(
                "महाराष्ट्र की कोऑपरेटिव हाउसिंग सोसायटियों (CHS) में नॉन-ऑक्यूपेंसी चार्ज सर्विस चार्ज के **10%** से अधिक "
                "नहीं हो सकता, सोसायटी मनमानी शिफ्टिंग फीस/चंदा नहीं मांग सकती, और वैध किरायेदार को लिफ्ट या आम सुविधा से नहीं "
                "रोक सकती। इसकी शिकायत उप-पंजीयक (Deputy Registrar) के पास करें।"
            ),
            limits_en=(
                "Registered societies remain bound by MCS Act and Deputy Registrar jurisdiction; societies can still "
                "require valid Leave & Licence copy, police verification, and reasonable refundable damage deposit if resolved by General Body."
            ),
            limits_hi=(
                "सोसायटी वैध लीव एंड लाइसेंस कॉपी व पुलिस वेरिफिकेशन मांग सकती है; विवाद पर डिप्टी रजिस्ट्रार सुनवाई करते हैं।"
            ),
            ev_en=[
                "Registered Leave & Licence copy and Police Verification submission acknowledgement",
                "Society maintenance bill or written demand showing >10% non-occupancy or illegal shifting charge",
                "Society letter/WhatsApp message banning tenant or denying lift/amenities",
                "Complaint filed before the Area Deputy Registrar of Co-operative Societies",
            ],
            ev_hi=[
                "रजिस्टर्ड लीव एंड लाइसेंस कॉपी व पुलिस वेरिफिकेशन की रसीद",
                "सोसायटी का बिल या मैसेज जिसमें 10% से ज्यादा चार्ज या अवैध शिफ्टिंग फीस मांगी गई हो",
                "किरायेदार को रोकने या लिफ्ट/सुविधा बंद करने का लिखित प्रमाण",
                "क्षेत्रीय उप-पंजीयक (Deputy Registrar) को दी गई शिकायत",
            ],
            steps_en=[
                "Submit registered Leave & Licence copy + police verification to the society office with written acknowledgement.",
                "Cite the 1 Aug 2001 Maharashtra Govt Notification (10% non-occupancy cap) and Model Bye-law 43 in writing if overcharged or blocked.",
                "File an online/written complaint before the Deputy Registrar of Co-operative Societies (sahakarayukta.maharashtra.gov.in) or Co-operative Court under Sec 91.",
            ],
            steps_hi=[
                "रजिस्टर्ड लीव एंड लाइसेंस व पुलिस वेरिफिकेशन की कॉपी सोसायटी ऑफिस में पावती लेकर जमा करें।",
                "अवैध शुल्क या रोक पर महाराष्ट्र शासन परिपत्र (10% नॉन-ऑक्यूपेंसी सीमा) व बायलॉज 43 का लिखित हवाला दें।",
                "समाधान न होने पर सहकारिता विभाग के उप-पंजीयक (Deputy Registrar) या सहकारिता न्यायालय (धारा 91) में शिकायत करें।",
            ],
            auth_en="Deputy Registrar of Co-operative Societies (Maharashtra) / Co-operative Court",
            auth_hi="उप-पंजीयक सहकारी संस्थाएं (महाराष्ट्र) / सहकारिता न्यायालय",
            helpline="15100 (Maharashtra SLSA)",
            auth_url="https://sahakarayukta.maharashtra.gov.in/",
            chips=["rent_mh_agreement_type"],
            notice_en=(
                "Subject: Objection to Unlawful Shifting Fee / Excess Non-Occupancy Charge / Tenant Obstruction — Flat [No.]\n\n"
                "To The Chairman / Secretary, [Society Name CHS],\n\n"
                "We have submitted the registered Leave & Licence agreement and police intimation for Flat [No.]. Under Maharashtra Govt Circular "
                "dated 01.08.2001 and Model Bye-law 43, non-occupancy charges cannot exceed 10% of service charges and arbitrary shifting fees or "
                "amenity bans are unlawful. Kindly allow peaceful shifting/amenities immediately, failing which we will approach the Deputy Registrar.\n\n"
                "Sincerely,\n[Owner / Tenant Name]\n[Phone / Date]"
            ),
            notice_hi=(
                "विषय: अवैध शिफ्टिंग शुल्क / अधिक नॉन-ऑक्यूपेंसी चार्ज / किरायेदार रोक पर आपत्ति — फ्लैट [नंबर]\n\n"
                "सेवा में अध्यक्ष / सचिव, [सोसायटी का नाम CHS],\n\n"
                "फ्लैट [नंबर] के लिए पंजीकृत लीव एंड लाइसेंस व पुलिस सूचना जमा की जा चुकी है। महाराष्ट्र शासन परिपत्र (01.08.2001) व बायलॉज 43 "
                "के तहत 10% से अधिक नॉन-ऑक्यूपेंसी चार्ज या अवैध शिफ्टिंग फीस व सुविधा रोकना गैरकानूनी है। कृपया तुरंत अनुमति दें, अन्यथा उप-पंजीयक में शिकायत की जाएगी।\n\n"
                "भवदीय,\n[मालिक / किरायेदार का नाम]\n[मोबाइल / दिनांक]"
            ),
        ),
        make_card(
            card_id="rent-mh-tenant-not-vacating-expiry",
            category="rent",
            jurisdiction="MH",
            title_en="Maharashtra Landlord: Licensee Refusing to Vacate After Agreement Expiry (Sec 24)",
            title_hi="महाराष्ट्र मकान मालिक: अनुबंध समाप्त होने पर भी लाइसेंसी द्वारा फ्लैट खाली न करना (धारा 24)",
            sit_en=[
                "My Leave and Licence agreement expired 2 months ago and tenant refuses to vacate my Mumbai flat",
                "Licensee stopped paying rent and refuses to hand over flat keys after 11-month expiry",
                "How can a Maharashtra flat owner quickly evict an overstaying licensee under Section 24",
                "Do I have to wait 10 years in civil court if my Leave and Licence tenant won't leave",
                "Tenant overstaying after registered Leave and Licence end date in Pune",
                "What is the double rent damages rule under Maharashtra Rent Control Act Section 24",
                "How to apply to Competent Authority for summary eviction in Maharashtra",
                "Owner cannot enter flat because expired licensee locked it and stopped paying",
            ],
            sit_hi=[
                "मेरा लीव एंड लाइसेंस एग्रीमेंट 2 महीने पहले खत्म हो गया फिर भी किरायेदार मुंबई का फ्लैट खाली नहीं कर रहा",
                "11 महीने का अनुबंध खत्म होने के बाद लाइसेंसी ने किराया रोक दिया और चाबी नहीं दे रहा",
                "महाराष्ट्र में धारा 24 के तहत अनुबंध खत्म होने पर मकान मालिक जल्दी खाली कैसे कराएं",
                "Maharashtra Leave and Licence expire hone par tenant flat khali nahi kar raha",
                "Competent Authority Section 24 eviction application Maharashtra",
                "पुणे में एग्रीमेंट समाप्त होने के बाद भी रहने वाले किरायेदार से दोगुना मुआवजा कैसे लें",
                "क्या लाइसेंस अवधि खत्म होने पर सिविल कोर्ट में सालों इंतजार करना पड़ता है",
                "tenant overstaying after agreement expiry in Maharashtra double rent rule",
            ],
            act="Maharashtra Rent Control Act, 1999",
            section="Sections 24 & 42–43 (Competent Authority Summary Eviction)",
            passage=(
                "Notwithstanding anything contained in this Act, a licensee in possession or occupation of premises "
                "given to him on licence for residence shall deliver possession of such premises to the landlord on "
                "expiry of the period of licence; on failure to do so, the landlord may apply to the Competent Authority "
                "for eviction and recovery of damages at double the rate of the licence fee."
            ),
            url="https://www.indiacode.nic.in/",
            plain_en=(
                "If your **residential Leave & Licence agreement** has expired (or was validly terminated), you do NOT "
                "have to fight a slow civil eviction suit—you can file a **summary eviction application before the "
                "Competent Authority (Konkan/Pune/Nagpur Division)** under Section 24, and claim **double the monthly licence fee** as damages for the overstay period."
            ),
            plain_hi=(
                "यदि आपका **आवासीय लीव एंड लाइसेंस अनुबंध** समाप्त हो चुका है, तो आपको लंबे सिविल मुकदमे की जरूरत नहीं है—"
                "आप महाराष्ट्र किराया नियंत्रण अधिनियम की **धारा 24** के तहत **सक्षम प्राधिकारी (Competent Authority)** के समक्ष "
                "त्वरित बेदखली आवेदन दायर कर सकते हैं और अतिरिक्त रहने की अवधि के लिए **दोगुना मासिक शुल्क** हर्जाना पा सकते हैं।"
            ),
            limits_en=(
                "Section 24 summary eviction before the Competent Authority applies to residential Leave & Licence "
                "agreements (and registered agreements carry conclusive statutory presumption under Sec 24 Explanation (b))."
            ),
            limits_hi=(
                "धारा 24 की त्वरित प्रक्रिया आवासीय लीव एंड लाइसेंस अनुबंधों पर लागू होती है (पंजीकृत अनुबंध को निर्णायक प्रमाण माना जाता है)।"
            ),
            ev_en=[
                "Registered Leave & Licence Agreement showing expiry date and residential purpose",
                "Written Expiry / Termination Notice demanding vacant possession",
                "Bank statement showing unpaid licence fees during overstay",
                "Application under Sections 24 & 42 before the Divisional Competent Authority",
            ],
            ev_hi=[
                "पंजीकृत लीव एंड लाइसेंस अनुबंध जिसमें समाप्ति तिथि व आवासीय उपयोग दर्ज हो",
                "फ्लैट खाली करने के लिए भेजा गया लिखित समाप्ति नोटिस",
                "अतिरिक्त अवधि का किराया न मिलने का बैंक स्टेटमेंट",
                "संभागीय सक्षम प्राधिकारी (Competent Authority) के समक्ष धारा 24 व 42 का आवेदन",
            ],
            steps_en=[
                "Do NOT forcibly lock out or cut electricity/water yourself (Section 29 makes self-help cutoffs illegal).",
                "Send a formal written notice demanding vacant possession and warning of double-fee damages under MH Rent Act Sec 24(2).",
                "File a summary eviction application under Section 24 read with Section 42 before the Competent Authority (Rent Control Act) in your Maharashtra division.",
            ],
            steps_hi=[
                "स्वयं ताला न लगाएं और न ही बिजली-पानी काटें (धारा 29 के तहत यह अपराध है)।",
                "लिखित नोटिस भेजकर खाली कब्जा मांगें और धारा 24(2) के तहत दोगुने मासिक शुल्क के हर्जाने की चेतावनी दें।",
                "अपने संभाग के सक्षम प्राधिकारी (Competent Authority — Maharashtra Rent Control Act) के समक्ष धारा 24 व 42 के तहत त्वरित बेदखली आवेदन दायर करें।",
            ],
            auth_en="Competent Authority (Maharashtra Rent Control Act — Konkan / Pune / Nagpur Division)",
            auth_hi="सक्षम प्राधिकारी (महाराष्ट्र किराया नियंत्रण अधिनियम — कोंकण / पुणे / नागपुर संभाग)",
            helpline="15100 (Maharashtra SLSA)",
            auth_url="https://services.ecourts.gov.in/",
            chips=["rent_mh_agreement_type"],
            notice_en=(
                "Subject: Final Notice to Vacate on Expiry of Leave & Licence & Claim for Double Damages u/s 24, MH Rent Act\n\n"
                "To [Licensee Name],\n\n"
                "Our registered Leave & Licence agreement dated [Date] for [Flat Address] expired on [Expiry Date]. Under Section 24 of the "
                "Maharashtra Rent Control Act, 1999, you are bound to deliver vacant possession immediately, failing which you are liable for "
                "summary eviction before the Competent Authority and double the monthly licence fee (INR [2x Fee]/month) as statutory damages.\n\n"
                "Sincerely,\n[Licensor Name]\n[Phone / Date]"
            ),
            notice_hi=(
                "विषय: लीव एंड लाइसेंस अवधि समाप्त होने पर फ्लैट खाली करने व धारा 24 के तहत दोगुने हर्जाने का अंतिम नोटिस\n\n"
                "सेवा में [लाइसेंसी का नाम],\n\n"
                "[फ्लैट पता] का पंजीकृत लीव एंड लाइसेंस अनुबंध दिनांक [समाप्ति तिथि] को समाप्त हो चुका है। महाराष्ट्र किराया नियंत्रण "
                "अधिनियम की धारा 24 के तहत कृपया 7 दिनों में खाली कब्जा सौंपें, अन्यथा सक्षम प्राधिकारी के समक्ष त्वरित बेदखली व दोगुना मासिक शुल्क (रुपये [दोगुना शुल्क]/माह) वसूला जाएगा।\n\n"
                "भवदीय,\n[मकान मालिक का नाम]\n[मोबाइल / दिनांक]"
            ),
        ),
    ],
}


def main() -> int:
    added_total = 0
    for filename, new_cards in NEW_CARDS_BY_FILE.items():
        path = DOMAINS_DIR / filename
        existing = json.loads(path.read_text(encoding="utf-8"))
        existing_ids = {c["id"] for c in existing}
        added_here = 0
        for card in new_cards:
            if card["id"] in existing_ids:
                continue
            existing.append(card)
            existing_ids.add(card["id"])
            added_here += 1
        path.write_text(json.dumps(existing, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        added_total += added_here
        print(f"{filename}: +{added_here} cards -> total {len(existing)}")
    print(f"Done. Added {added_total} new edge-case cards across 9 domains.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
