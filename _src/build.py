#!/usr/bin/env python3
"""Static site generator for the AA&K website. Run: python3 build.py OUTDIR"""
import json, os, shutil, sys, html

OUT = sys.argv[1] if len(sys.argv) > 1 else "dist"
SRC = os.path.dirname(os.path.abspath(__file__))
SITE = "https://aak-website.vercel.app"

def px(i, w=1600, h=None):
    s = f"https://images.pexels.com/photos/{i}/pexels-photo-{i}.jpeg?auto=compress&cs=tinysrgb&w={w}"
    return s + (f"&h={h}&fit=crop" if h else "")

ARROW = '<span class="arrow"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4"><path d="M7 17L17 7M9 7h8v8"/></svg></span>'
CHEV = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3"><path d="M6 9l6 6 6-6"/></svg>'

SERVICES = {
    "tax-advisory": {
        "name": "Tax Advisory", "img": 7173047,
        "short": "Compliance, planning, GRA disputes and tax audit intervention.",
        "intro": "Since the introduction of self assessment, tax audits by the Ghana Revenue Authority have become far more frequent. Our tax team, which includes former officers of Ghana's tax administration, keeps you compliant, plans ahead with you and defends your position when it matters.",
        "items": [
            ("corporate-tax-and-compliance", "Corporate Tax and Compliance", "We review estimated assessments and compute your final assessment based on actual performance, so you pay what is due and nothing more.",
             ["Review of estimated assessments and computation of final assessments based on actual performance", "Preparation of final tax computations from the relevant financial statements", "Filing of computations and final returns, including transfer pricing returns, with the Domestic Tax Revenue Division of GRA"]),
            ("employee-tax-compliance", "Employee Tax Compliance", "We advise on taxable employee emoluments to ensure your company accounts for the appropriate taxes due from its employees.", []),
            ("value-added-tax", "Value Added Tax (VAT) Services", "We help companies meet their obligations under the Value Added Tax law with confidence every month.",
             ["Guiding your staff on the computation of VAT on transactions and maintenance of the VAT account", "Reviewing VAT returns for reasonableness before monthly filing", "Ensuring prompt monthly payment of VAT"]),
            ("other-activities", "Tax Clearance, Exemptions and Rulings", "Practical support with the everyday administration that keeps your tax affairs in good standing.",
             ["Notification of payment of taxes", "Obtaining Tax Clearance Certificates", "Obtaining withholding tax exemption certificates", "Private ruling applications"]),
            ("general-updates-and-interpretation", "General Updates and Interpretation", "We keep you informed as the tax landscape changes, so nothing catches your business off guard.",
             ["New developments and changes in legislation, including practice notes issued by GRA", "Changes in administrative procedures and practices at GRA", "Interpretation of the provisions of tax laws", "Corporate tax responsibilities and taxable employee emoluments"]),
            ("dispute-resolution-and-tax-audit", "Dispute Resolution and Tax Audit Intervention", "During tax audits, GRA often disagrees with how taxpayers have treated transactions and issues queries. We help you plan for tax audits, respond to queries raised during the audit and represent you at exit meetings with GRA. Our intervention has resulted in average savings of about 80% on initial assessments raised.", []),
            ("tax-health-check", "Tax Health Check", "We tax audit your records before the authorities do. The objective is to alert you to potential non compliance and recommend corrective action that minimises your exposure.", []),
            ("tax-education-and-training", "Tax Education and Training", "We run public and in house training programmes for staff in accounting, audit and tax departments, so your team stays ahead of emerging issues in tax administration.", []),
            ("tax-advocacy", "Tax Advocacy", "We help companies obtain the tax exemptions, concessions and reliefs available through Parliament under the 1992 Constitution and statutes such as the Free Zones Act, 1995 (Act 504) and the Ghana Investment Promotion Centre Act, 2013 (Act 865). We also help you make your case on contentious tax issues to the sector Minister for possible amendments to regulations and laws.", []),
            ("tax-advisory-and-planning", "Tax Advisory and Planning", "Tax solutions tailored to your situation. We review your corporate structure, the nature and timing of transactions and the location of activities to identify lawful tax savings.",
             ["Advice on proposed business activities", "Advice on reorganisations, including mergers and acquisitions", "Advice on contentious tax issues", "Advice on any other specific tax topic"]),
        ],
    },
    "audit-and-assurance": {
        "name": "Audit and Assurance", "img": 3184292,
        "short": "Statutory audits, compilation, agreed upon procedures and analytics.",
        "intro": "We conduct statutory audits in accordance with International Standards on Auditing, ensuring our clients comply with International Financial Reporting Standards and the Companies Act, 2019 (Act 992). Forty seven clients across hospitality, construction, finance and insurance, mining, state institutions and non commercial entities rely on us for their audit every year.",
        "items": [
            ("financial-statements-audit", "Financial Statements Audit", "Attestation services performed on your financial statements in accordance with auditing standards, other regulatory standards and statutory requirements. We issue an audit opinion on whether your statements present fairly, in all material respects, your financial position, results of operations and cash flows under the applicable financial reporting framework.", []),
            ("compilation", "Compilation", "We prepare financial and non financial information to help management prepare and present financial reports in line with applicable standards and regulatory requirements.",
             ["Preparation of accruals, reconciliations and suspense accounts", "Support with external and internal financial reporting, including disclosures and specifications", "Design, implementation and maintenance of accounting processes and internal controls"]),
            ("agreed-upon-procedures", "Agreed Upon Procedures", "We carry out specific procedures agreed with the engaging parties, then report the procedures performed and our factual findings, giving you clarity exactly where you need it.", []),
            ("financial-analytics", "Financial Analytics", "We apply advanced analytical methods to your finance and accounting activities, from financial statement and scenario analysis to descriptive, prescriptive and predictive analytics, anomaly detection, cost analysis and optimisation.", []),
        ],
    },
    "business-advisory": {
        "name": "Business Advisory", "img": 5439381,
        "short": "Restructuring, liquidation, due diligence and financial modelling.",
        "intro": "Whether you are acquiring, selling, raising capital or navigating financial difficulty, we bring rigorous analysis and steady, experienced judgement to the decisions that shape your organisation's future.",
        "items": [
            ("financial-restructuring", "Financial Restructuring", "Overall capital and debt restructuring. We give management scenario analysis of restructuring proposals for decision making, advise on equity and debt capital structuring and optimisation, establish cash needs and advise on diversifying your funding base.", []),
            ("liquidation", "Liquidation", "A formal insolvency process gives an insolvent entity a degree of protection from creditors, and in some instances allows it to continue trading under supervision. Our aim is to improve the recovery of value for stakeholders, whether through the sale of the business or the realisation of its assets. AA&K is registered with the Ghana Association of Restructuring and Insolvency Advisors.", []),
            ("buy-side-financial-due-diligence", "Buy Side Financial Due Diligence", "When you plan to consolidate market share or expand into new markets through an acquisition, we give you an informed basis for your capital and investment allocation decision.",
             ["Insight into the target's business to help you achieve the objective of the deal", "A business perspective on the critical success factors required", "Clear emphasis on strengths and opportunities, and on weaknesses and threats to resolve"]),
            ("sell-side-financial-due-diligence", "Sell Side Financial Due Diligence", "Divesting part or all of a business is a complex process that calls for a prudent advisor.",
             ["Early identification and resolution of significant value issues", "Credibility for the financial and non financial information you present", "Greater control over the sale and its timing, with the goal of a higher disposal value", "The information a prospective buyer needs to make an informed decision"]),
            ("financial-modelling-services", "Financial Modelling Services", "Financial models let you explore the impact of strategic decisions, business plans and investments. We build bespoke models for dynamic projections of financial and non financial performance, and we review existing models and report our findings.", []),
            ("reporting-accountant-services", "Reporting Accountant Services", "For issuers in connection with listings and securities offerings, we confirm that regulatory obligations have been met and adequate due diligence performed, providing the limited or reasonable assurance required by the Securities and Exchange Commission.", []),
        ],
    },
    "business-support-services": {
        "name": "Business Support Services", "img": 3183197,
        "short": "Start up registration, payroll, immigration and company secretarial.",
        "intro": "We take care of the essential administration that keeps your company in good standing, so your leadership can focus on running and growing the business.",
        "items": [
            ("start-up-services", "Start Up Services", "Everything you need to begin operating properly in Ghana.",
             ["Initial company registration", "Registration with the Ghana Investment Promotion Centre (GIPC)", "Registration with the Ghana Revenue Authority (GRA)", "Obtaining individual Tax Identification Numbers"]),
            ("payroll-management-services", "Payroll Management Services", "Discreet, accurate payroll administration for organisations without in house capacity, those that prefer to keep payroll details confidential, or those with short term needs.",
             ["Preparation of monthly payroll", "Payment of salaries", "Payment of statutory deductions", "Filing of tax and social security returns"]),
            ("immigration-services", "Immigration Services", "We support organisations with immigration compliance and coordination for work permits, residence status and related applications and petitions, along with immigration advisory services.", []),
            ("company-secretary-services", "Company Secretary Services", "We help your Board comply with the company's constitution and every relevant enactment.",
             ["Filing all statutory forms and returns with the Office of the Registrar of Companies", "Maintaining the statutory registers and books of the company", "Guiding the Board on its duties, responsibilities and powers", "Keeping the Board informed of changes in the laws that affect the company"]),
        ],
    },
}

SECTORS = [
    {"name": "Hospitality", "img": px(3771110, 900), "items": ["Statutory audit", "VAT and tourism levies", "Payroll management", "Tax health checks"], "note": "Hotels, resorts and leisure operators trust us with audit and tax compliance."},
    {"name": "Telecommunication", "img": px(2525871, 900), "items": ["Corporate tax and transfer pricing", "Tax audit intervention", "Financial analytics", "Regulatory reporting"], "note": "Complex, high volume businesses that need specialist tax insight."},
    {"name": "Ports and Shipping", "img": px(1544372, 900), "items": ["Corporate tax compliance", "Withholding tax and exemptions", "Statutory audit", "Immigration services"], "note": "Supporting the businesses that keep Ghana's trade moving."},
    {"name": "Banking and Insurance", "img": px(351264, 900), "items": ["Statutory audit", "Reporting accountant services", "Financial modelling", "Tax advisory and planning"], "note": "Assurance and advice for regulated financial institutions."},
    {"name": "Mining", "img": px(2101135, 900), "items": ["Tax advocacy and concessions", "Transfer pricing returns", "Statutory audit", "Due diligence"], "note": "Experienced support for one of Ghana's most important industries."},
    {"name": "Construction", "img": px(1117452, 900), "items": ["Statutory audit", "VAT compliance", "Financial restructuring", "Payroll management"], "note": "Project based businesses with demanding compliance needs."},
    {"name": "Trading", "img": px(8370752, 900), "items": ["VAT services", "Corporate tax compliance", "Start up services", "Company secretarial"], "note": "Practical support for importers, distributors and retailers."},
    {"name": "Manufacturing", "img": px(7681091, 900), "items": ["Tax advocacy and reliefs", "Statutory audit", "Financial modelling", "Cost analysis and optimisation"], "note": "Helping manufacturers protect margins and access available incentives."},
]

PEOPLE = [
    ("DA", "David Adom", "Chief Executive Officer, AA&K Consulting Services Ltd. Managing Partner, AA&K Chartered Accountants", True),
    ("JD", "John Defortse", "Deputy Chief Executive Officer, AA&K Consulting Services Ltd. Partner, AA&K Chartered Accountants", True),
    ("GB", "George Kwame Boakye", "Head of Tax Compliance", False),
    ("AA", "Albert Akrong", "Audit Manager", False),
    ("YA", "Yvonne Abloh", "Audit Manager", False),
    ("BL", "Brian Larvie", "Audit Supervisor", False),
]

INSIGHTS = [
    {"slug": "responding-to-a-gra-tax-audit", "tag": "Tax", "mins": 5, "img": 3760067,
     "title": "Responding to a GRA tax audit: what businesses should do first",
     "summary": "A tax audit notice does not have to become a costly assessment. Here is how to prepare, respond and protect your position.",
     "body": """
<p>Since the introduction of self assessment, tax audits by the Ghana Revenue Authority have become a regular part of business life. In our experience, the outcome of an audit is shaped less by the audit itself and more by how well a business prepares and responds.</p>
<h2>1. Treat the notice as the start of a process</h2>
<p>An audit notice usually sets out the period and the tax types under review. Read it carefully, note every date, and confirm who in your organisation will coordinate the response. A single point of contact keeps communication consistent.</p>
<h2>2. Get your records in order before the auditors arrive</h2>
<p>Gather your financial statements, tax computations, returns, payment receipts, contracts and supporting schedules for the period. Reconcile what you filed with what is in your books. Gaps found by you are far easier to explain than gaps found by the auditor.</p>
<h2>3. Respond to queries with evidence, not just explanations</h2>
<p>Queries raised during the audit often concern how a transaction was treated. Each response should state the position you took, the provision of the law you relied on and the documents that support it. Clear, referenced responses narrow the issues in dispute.</p>
<h2>4. Prepare properly for the exit meeting</h2>
<p>The exit meeting is where findings are discussed before an assessment is finalised. Go in knowing which issues you accept, which you dispute and why. This is often the most valuable moment to resolve differences.</p>
<h2>5. Know your options if you disagree</h2>
<p>If an assessment is raised that you believe is wrong, the law provides objection and appeal routes with strict timelines. Missing a deadline can mean losing the right to challenge, so act promptly.</p>
<h2>How AA&amp;K can help</h2>
<p>Our team includes former officers of Ghana's tax administration. We help clients plan for audits, respond to queries and represent them at exit meetings. On average, our intervention has achieved savings of about 80% on the initial assessments raised against our clients.</p>
"""},
    {"slug": "five-signs-you-need-a-tax-health-check", "tag": "Tax", "mins": 4, "img": 7681091,
     "title": "Five signs your business needs a tax health check",
     "summary": "A tax health check finds exposures before the authorities do. These warning signs suggest it is time for one.",
     "body": """
<p>A tax health check is a structured review of your records, carried out as a tax auditor would, but on your side. Its purpose is to identify potential non compliance early and recommend corrective action that minimises exposure. These are five signs it may be time for one.</p>
<h2>1. Your business has grown or changed shape</h2>
<p>New products, new locations, new entities or a merger all change your tax profile. Processes designed for a smaller business often miss obligations that come with growth.</p>
<h2>2. You have not been audited in a while</h2>
<p>A long gap since your last tax audit is not reassurance. Issues can build quietly over several periods and surface all at once.</p>
<h2>3. Your finance team has changed</h2>
<p>When key staff leave, knowledge of how certain transactions were treated often leaves with them. A health check documents positions and closes gaps.</p>
<h2>4. You deal with related parties across borders</h2>
<p>Transactions with related companies outside Ghana bring transfer pricing obligations, including documentation and returns. These are a frequent focus of tax audits.</p>
<h2>5. You are planning a transaction</h2>
<p>If you are raising capital, selling the business or bringing in a partner, buyers and investors will examine your tax position closely. It is better to know what they will find before they find it.</p>
<h2>How AA&amp;K can help</h2>
<p>Our tax health checks are led by practitioners who understand how GRA reviews businesses. You receive clear findings, a view of potential exposure and practical recommendations.</p>
"""},
    {"slug": "buy-side-vs-sell-side-due-diligence", "tag": "Advisory", "mins": 4, "img": 3184465,
     "title": "Buy side or sell side due diligence: which do you need?",
     "summary": "Due diligence protects both buyers and sellers, but in different ways. Here is how each works and when to commission it.",
     "body": """
<p>Acquisitions and disposals are among the most significant decisions an organisation makes. Financial due diligence gives decision makers an informed, independent view of the business at the centre of the deal. Who commissions it, and why, makes a real difference.</p>
<h2>Buy side due diligence</h2>
<p>Commissioned by the investor or acquirer, buy side due diligence provides an informed basis for the investment decision. It looks beneath the headline numbers to understand how the target really performs.</p>
<ul><li>Insight into the target's business, so the deal can meet its objectives</li><li>The critical success factors the business depends on</li><li>Strengths and opportunities to capture, and weaknesses and threats to resolve</li></ul>
<h2>Sell side due diligence</h2>
<p>Commissioned by the seller before going to market, sell side due diligence prepares the business for scrutiny and puts the vendor in control of the process.</p>
<ul><li>Early identification of value issues, with time to resolve them</li><li>Greater credibility for the information presented to buyers</li><li>More control over the sale and its timing, supporting a higher disposal value</li></ul>
<h2>Which should you choose?</h2>
<p>If you are buying, buy side due diligence is essential. If you are selling, sell side due diligence often pays for itself by reducing surprises, shortening negotiations and protecting value. Many well run transactions involve both.</p>
<h2>How AA&amp;K can help</h2>
<p>Our business advisory team supports both buyers and sellers, alongside financial modelling and reporting accountant services where a transaction requires them.</p>
"""},
]

NAV_SERVICES_ORDER = ["tax-advisory", "audit-and-assurance", "business-advisory", "business-support-services"]

def header(active):
    def a(href, label, key):
        return f'<a href="{href}"{" class=\"active\"" if key == active else ""}>{label}</a>'
    mega = ""
    for k in NAV_SERVICES_ORDER:
        s = SERVICES[k]
        links = "".join(f'<a href="/{k}#{sid}">{html.escape(t)}</a>' for sid, t, *_ in s["items"][:6])
        mega += f'<div><h5><a href="/{k}">{s["name"]}</a></h5>{links}</div>'
    drawer_svc = "".join(f'<a href="/{k}">{SERVICES[k]["name"]}</a>' for k in NAV_SERVICES_ORDER)
    return f'''
<div class="util"><div class="wrap"><span class="sep"></span><a href="tel:+233302256224">+233 302 256 224</a><a href="mailto:aak@ghana.com">aak@ghana.com</a><a href="/careers">Careers</a><a href="/contact-us">Contact</a></div></div>
<header class="header"><div class="wrap">
  <a href="/" class="logo" aria-label="AA&amp;K home"><span class="logo-mark">AA<span>&amp;</span>K</span><span class="logo-sub">Chartered Accountants<br>and Tax Consultants</span></a>
  <ul class="menu">
    <li><a href="/about"{' class="active"' if active=="about" else ""}>About {CHEV}</a><div class="drop"><a href="/about">About AA&amp;K</a><a href="/our-people">Our people</a><a href="/about#history">Our history</a><a href="/careers">Careers</a></div></li>
    <li><a href="/our-services"{' class="active"' if active=="services" else ""}>Services {CHEV}</a><div class="drop mega">{mega}</div></li>
    <li>{a("/sectors","Sectors","sectors")}</li>
    <li>{a("/our-people","People","people")}</li>
    <li>{a("/insights","Insights","insights")}</li>
    <li>{a("/contact-us","Contact","contact")}</li>
  </ul>
  <div class="hdr-cta"><a href="/contact-us" class="btn">Book a consultation</a><button class="burger" aria-label="Menu" aria-expanded="false"><span></span><span></span><span></span></button></div>
</div></header>
<nav class="drawer" aria-label="Mobile">
  <details><summary>About</summary><a href="/about">About AA&amp;K</a><a href="/our-people">Our people</a><a href="/careers">Careers</a></details>
  <details><summary>Services</summary><a href="/our-services">All services</a>{drawer_svc}</details>
  <a href="/sectors">Sectors</a><a href="/our-people">People</a><a href="/insights">Insights</a><a href="/contact-us">Contact</a>
  <a href="/contact-us" class="btn">Book a consultation</a>
  <div class="d-contact">+233 302 256 224/5<br>aak@ghana.com<br>9 Justice DF Annan BP, Tesano, Accra</div>
</nav>'''

NEWS = '''<section class="news bg-grey"><div class="wrap"><h2>Sign up for tax and business insights straight to your inbox</h2>
<form><input type="email" required placeholder="Email address" aria-label="Email address"><button class="btn" type="submit">Subscribe</button></form></div></section>'''

def footer():
    return '''
<footer><div class="wrap">
  <div class="f-grid">
    <div class="f-logo"><span class="logo-mark">AA<span style="color:var(--amber)">&amp;</span>K</span>
      <p>Assurance, tax and business advisory services from an indigenous Ghanaian firm, since 2001.</p>
      <div class="social"><a href="https://www.linkedin.com/search/results/companies/?keywords=AA%26K%20Ghana" aria-label="LinkedIn" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M4.98 3.5a2.5 2.5 0 11-.01 5 2.5 2.5 0 01.01-5zM3 9h4v12H3zM9 9h3.8v1.7h.1c.5-1 1.8-2 3.8-2 4 0 4.8 2.6 4.8 6V21h-4v-5.6c0-1.3 0-3-1.9-3s-2.1 1.4-2.1 2.9V21H9z"/></svg></a><a href="mailto:aak@ghana.com" aria-label="Email"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="M22 6l-10 7L2 6"/></svg></a><a href="tel:+233302256224" aria-label="Call"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 16.9v3a2 2 0 01-2.2 2A19.8 19.8 0 012.1 4.2 2 2 0 014.1 2h3a2 2 0 012 1.7l.7 2.8a2 2 0 01-.5 2.1L8 9.9a16 16 0 006 6l1.3-1.3a2 2 0 012.1-.4l2.8.7a2 2 0 011.8 2z"/></svg></a></div>
    </div>
    <div><h5>Company</h5><ul><li><a href="/about">About us</a></li><li><a href="/our-people">Our people</a></li><li><a href="/careers">Careers</a></li><li><a href="/contact-us">Contact us</a></li></ul></div>
    <div><h5>Services</h5><ul><li><a href="/tax-advisory">Tax Advisory</a></li><li><a href="/audit-and-assurance">Audit and Assurance</a></li><li><a href="/business-advisory">Business Advisory</a></li><li><a href="/business-support-services">Business Support</a></li><li><a href="/sectors">Sectors</a></li><li><a href="/insights">Insights</a></li></ul></div>
    <div><h5>Visit us</h5><ul><li>9 Justice DF Annan BP</li><li>Tesano, Accra, Ghana</li><li><a href="tel:+233302256224">+233 302 256 224/5</a></li><li>Fax +233 302 256 228</li><li><a href="mailto:aak@ghana.com">aak@ghana.com</a></li></ul></div>
  </div>
  <div class="f-reg">
    <p><b>AA&amp;K Chartered Accountants</b> is classified Category A by the Institute of Chartered Accountants, Ghana, practising certificate no. ICAG/F/2021/114, and is registered with the Ghana Association of Restructuring and Insolvency Advisors. <b>AA&amp;K Consulting Services Ltd</b> is registered with the Chartered Institute of Taxation, Ghana.</p>
    <div class="badges"><div class="badge"><b>ICAG</b>Category A firm</div><div class="badge"><b>CITG</b>Registered</div><div class="badge"><b>GARIA</b>Registered</div></div>
  </div>
  <div class="f-bottom"><b>&copy; <span id="yr">2026</span> AA&amp;K Consulting Services Ltd and AA&amp;K Chartered Accountants</b>
    <a href="https://gra.gov.gh" target="_blank" rel="noopener">Ghana Revenue Authority</a> | <a href="https://orc.gov.gh" target="_blank" rel="noopener">Office of the Registrar of Companies</a> | <a href="https://icagh.org" target="_blank" rel="noopener">ICAG</a> | <a href="https://audit.gov.gh" target="_blank" rel="noopener">Ghana Audit Service</a> | <a href="https://gipc.gov.gh" target="_blank" rel="noopener">GIPC</a> | <a href="/privacy-policy">Privacy Policy</a>
  </div>
</div></footer>'''

def page(fname, title, desc, body, active="", extra_head="", og_img=4427430):
    full_title = f"{title} | AA&K" if title != "HOME" else "AA&K | Chartered Accountants, Tax and Business Advisory in Accra, Ghana"
    path = "" if fname == "index" else fname
    doc = f'''<!DOCTYPE html>
<html lang="en-GH">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(full_title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{SITE}/{path}">
<meta property="og:title" content="{html.escape(full_title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="{px(og_img, 1200, 630)}">
<meta property="og:type" content="website">
<meta name="theme-color" content="#4A1520">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css">
{extra_head}
</head>
<body>
{header(active)}
<main>
{body}
</main>
{NEWS}
{footer()}
<script src="/assets/main.js"></script>
</body>
</html>'''
    with open(os.path.join(OUT, fname + ".html"), "w") as f:
        f.write(doc)

def crumbs(*items):
    parts = ['<a href="/">Home</a>']
    for href, label in items:
        parts.append("<span>/</span>" + (f'<a href="{href}">{label}</a>' if href else f"<span>{label}</span>"))
    return f'<nav class="crumbs" aria-label="Breadcrumb">{"".join(parts)}</nav>'

def page_hero(crumb_html, h1, lead, img=None, btn=True):
    img_html = f'<div class="ph-img" style="background-image:url({px(img, 1400)})"></div>' if img else ""
    cls = "ph-panel" + ("" if img else " noimg")
    b = '<a href="/contact-us" class="btn">Speak to our team</a>' if btn else ""
    return f'<section class="page-hero"><div class="wrap">{crumb_html}<div class="{cls}"><div class="ph-text"><h1>{h1}</h1><p class="lead">{lead}</p>{b}</div>{img_html}</div></div></section>'

CTA = '''<section><div class="wrap"><div class="cta-card reveal"><div><h2>Talk to an advisor today</h2><p>Tell us what you need and a member of our team will be in touch promptly. Call +233 302 256 224 or send us a message.</p></div><a href="/contact-us" class="btn">Get in touch</a></div></div></section>'''

def insight_cards(items):
    out = ""
    for it in items:
        out += f'''<a class="card reveal" href="/insights/{it["slug"]}"><div class="img" style="background-image:url({px(it["img"], 800, 460)})"><span class="tag">{it["tag"]}</span></div>
<div class="body"><div class="meta"><span>Guide</span><span>{it["mins"]} minute read</span></div><h3>{html.escape(it["title"])}</h3><p>{html.escape(it["summary"])}</p><span class="link-arrow">Read more {ARROW}</span></div></a>'''
    return out

# ---------------- HOME ----------------
def build_home():
    opts = "".join(f'<option value="/{k}">{SERVICES[k]["name"]}</option>' for k in NAV_SERVICES_ORDER)
    opts = '<option value="/tax-advisory#dispute-resolution-and-tax-audit">I have a GRA tax audit or dispute</option><option value="/tax-advisory">I need tax advice or compliance support</option><option value="/audit-and-assurance">I need a statutory audit</option><option value="/business-advisory#buy-side-financial-due-diligence">I am buying or selling a business</option><option value="/business-advisory#financial-restructuring">I need to restructure or recover value</option><option value="/business-support-services#start-up-services">I am starting a business in Ghana</option><option value="/business-support-services#payroll-management-services">I want to outsource payroll</option>'
    tax = SERVICES["tax-advisory"]["items"]
    left = "".join(f'<a class="svc-link" href="/tax-advisory#{sid}">{html.escape(t)} {ARROW}</a>' for sid, t, *_ in [tax[0], tax[5], tax[2], tax[6], tax[9], tax[8]])
    right_items = [("audit-and-assurance", "financial-statements-audit", "Statutory and Financial Statements Audit"),
                   ("business-advisory", "financial-restructuring", "Financial Restructuring"),
                   ("business-advisory", "liquidation", "Liquidation"),
                   ("business-advisory", "buy-side-financial-due-diligence", "Financial Due Diligence"),
                   ("business-support-services", "payroll-management-services", "Payroll Management"),
                   ("business-support-services", "company-secretary-services", "Company Secretary Services")]
    right = "".join(f'<a class="svc-link" href="/{p}#{sid}">{t} {ARROW}</a>' for p, sid, t in right_items)
    s0 = SECTORS[0]
    sec_btns = "".join(f'<button data-i="{i}"{" class=\"on\"" if i == 0 else ""}>{s["name"]}</button>' for i, s in enumerate(SECTORS))
    body = f'''
<section class="hero"><div class="wrap"><div class="hero-panel">
  <div class="hero-top">
    <h1>The advisory firm that knows Ghana's tax system from the inside</h1>
    <form class="finder" id="finder"><label for="need">How can we help you?</label>
      <div class="finder-row"><select id="need">{opts}</select><button class="btn" type="submit">Go</button></div>
      <small>Or call us on <a href="tel:+233302256224" style="color:var(--wine);font-weight:700">+233 302 256 224</a></small></form>
  </div>
  <div class="hero-img" style="background-image:url({px(4427430, 2000)})" role="img" aria-label="AA&amp;K advisory team"></div>
</div></div></section>

<section><div class="wrap split">
  <h2 class="reveal">A different kind of accounting firm</h2>
  <div class="reveal">
    <p>AA&amp;K is a family of two firms, AA&amp;K Consulting Services Ltd and AA&amp;K Chartered Accountants. Our tax practitioners, auditors and accountants bring years of senior experience across the public and private sectors of Ghana, other African countries and the United Kingdom.</p>
    <p>What sets us apart is that we are indigenous, and five of our professionals served as officers in Ghana's tax administration. We understand how assessments are raised and reviewed, and we use that insight to protect our clients.</p>
    <p class="big-line">We help Ghanaian businesses stay compliant, resolve disputes and grow with confidence.</p>
    <a href="/about" class="btn">Find out more</a>
  </div>
</div>
<div class="wrap" style="margin-top:80px"><div class="stats reveal">
  <div class="stat"><b>80<em>%</em></b><span>Average savings on initial GRA assessments for clients we represent</span></div>
  <div class="stat"><b>47</b><span>Statutory audit clients across multiple industries every year</span></div>
  <div class="stat"><b>14</b><span>Clients named in the 19th edition of the Ghana Club 100</span></div>
  <div class="stat"><b>25<em>+</em></b><span>Years serving Ghanaian businesses since 2001</span></div>
</div></div></section>

<section class="bg-wine sec-band"><div class="wrap">
  <div class="head"><div><h2>Sector expertise</h2><p>The quality of our work has attracted high profile clients across the sectors that power Ghana's economy.</p></div><a href="/sectors" class="btn">View all sectors</a></div>
  <div class="sec-grid">
    <div class="sec-list">{sec_btns}</div>
    <div class="sec-card"><div class="img" style="background-image:url({s0["img"]})"></div><div class="body"><h4>{s0["name"]}</h4><span style="font-weight:700;color:var(--wine)">We can help with</span><ul>{"".join(f"<li>{i}</li>" for i in s0["items"])}</ul><p>{s0["note"]}</p></div></div>
  </div>
</div></section>

<section class="bg-grey"><div class="wrap">
  <h2 class="reveal">Services</h2>
  <p class="lead reveal" style="max-width:680px;margin-top:14px">From your first company registration to complex restructuring, we provide the full range of tax, audit and advisory services to organisations and their leaders.</p>
  <div class="svc-cols">
    <div class="reveal"><h3>Tax and Compliance</h3>{left}<a href="/tax-advisory" class="link-arrow">View all tax services {ARROW}</a></div>
    <div class="reveal"><h3>Audit, Advisory and Support</h3>{right}<a href="/our-services" class="link-arrow">View all services {ARROW}</a></div>
  </div>
</div></section>

<section class="bg-wine"><div class="wrap quote-grid">
  <div class="reveal"><blockquote>Adding value to our clients begins with oneself. Our vision of being the preferred choice of our current and prospective clients continues to spur us on to achieve greater heights. We look forward to adding value to your business.</blockquote>
  <div class="who"><div class="av">DA</div><div><b>David Adom</b><span>Managing Partner</span></div></div></div>
  <div class="club reveal"><b>14</b><p>of our clients featured in the 19th edition of the Ghana Club 100, with two of them ranked in the top five.</p></div>
</div></section>

<section><div class="wrap">
  <div class="sec-head"><div><h2>Smart thinking</h2><h4>Tax updates and practical guidance</h4></div><a href="/insights" class="btn">View all</a></div>
  <div class="cards">{insight_cards(INSIGHTS)}</div>
</div></section>
'''
    extra = f"<script>window.SECTORS={json.dumps(SECTORS)}</script>" + '''
<script type="application/ld+json">{"@context":"https://schema.org","@type":"AccountingService","name":"AA&K Chartered Accountants and AA&K Consulting Services Ltd","url":"https://aak-website.vercel.app","telephone":"+233302256224","email":"aak@ghana.com","foundingDate":"2001","address":{"@type":"PostalAddress","streetAddress":"9 Justice DF Annan BP, Tesano","addressLocality":"Accra","addressCountry":"GH"},"areaServed":"Ghana"}</script>'''
    page("index", "HOME", "AA&K Chartered Accountants and AA&K Consulting Services Ltd. Indigenous Ghanaian firm providing tax advisory, GRA tax audit support, statutory audit, business advisory and business support services in Accra since 2001.", body, "home", extra)

# ---------------- SERVICE PAGES ----------------
def build_service(key):
    s = SERVICES[key]
    side = "".join(f'<a href="#{sid}">{html.escape(t)}</a>' for sid, t, *_ in s["items"])
    blocks = ""
    for sid, t, d, ticks in s["items"]:
        tl = f'<ul class="ticks">{"".join(f"<li>{html.escape(x)}</li>" for x in ticks)}</ul>' if ticks else ""
        blocks += f'<div class="block reveal" id="{sid}"><h2>{html.escape(t)}</h2><p>{html.escape(d)}</p>{tl}</div>'
    others = "".join(f'<a class="svc-link" href="/{k}">{SERVICES[k]["name"]} {ARROW}</a>' for k in NAV_SERVICES_ORDER if k != key)
    body = page_hero(crumbs(("/our-services", "Services"), (None, s["name"])), s["name"], s["intro"], s["img"]) + f'''
<section><div class="wrap content-grid">
  <aside class="side"><h5>In this section</h5>{side}<a href="/contact-us" class="btn">Book a consultation</a></aside>
  <div>{blocks}</div>
</div></section>
<section class="bg-grey"><div class="wrap"><h2>Related services</h2><div class="svc-cols" style="grid-template-columns:1fr;max-width:760px;margin-top:20px">{others}</div></div></section>
{CTA}'''
    page(key, s["name"], f'{s["name"]} in Ghana from AA&K. {s["short"]}', body, "services", og_img=s["img"])

def build_services_overview():
    cards = ""
    for k in NAV_SERVICES_ORDER:
        s = SERVICES[k]
        lis = "".join(f'<li><a href="/{k}#{sid}">{html.escape(t)}</a></li>' for sid, t, *_ in s["items"][:6])
        cards += f'<div class="pillar reveal"><div class="img" style="background-image:url({px(s["img"], 800)})"></div><div class="body"><h3>{s["name"]}</h3><p class="muted" style="margin-top:8px">{s["short"]}</p><ul>{lis}</ul><a href="/{k}" class="link-arrow">Explore {s["name"]} {ARROW}</a></div></div>'
    body = page_hero(crumbs((None, "Services")), "Our services", "Four practice areas, one joined up team. Whatever your organisation needs, from routine compliance to a complex transaction, we bring the right specialists together.", 3184360) + f'''
<section><div class="wrap"><div class="pillars">{cards}</div></div></section>{CTA}'''
    page("our-services", "Our Services", "Tax advisory, audit and assurance, business advisory and business support services from AA&K in Accra, Ghana.", body, "services")

# ---------------- SECTORS ----------------
def build_sectors():
    tiles = "".join(f'<div class="tile reveal" style="background-image:url({s["img"]})"><div><h3>{s["name"]}</h3><p>{s["note"]}</p></div></div>' for s in SECTORS)
    body = page_hero(crumbs((None, "Sectors")), "Sector expertise", "Our clients include leading organisations across the economy, many on long standing retainer agreements. Our clientele also includes state institutions and non commercial entities.", 351264) + f'''
<section><div class="wrap"><div class="tiles">{tiles}</div></div></section>
<section class="bg-grey"><div class="wrap split">
  <h2 class="reveal">Also trusted by state institutions and non commercial entities</h2>
  <div class="reveal"><p>Beyond the commercial sectors above, our audit and advisory teams work with public bodies, NGOs and other non commercial organisations that require rigorous, independent assurance and clear reporting to their stakeholders.</p><a href="/audit-and-assurance" class="btn">Audit and Assurance</a></div>
</div></section>{CTA}'''
    page("sectors", "Sectors", "AA&K serves hospitality, telecommunication, ports and shipping, banking and insurance, mining, construction, trading and manufacturing clients in Ghana.", body, "sectors", og_img=351264)

# ---------------- ABOUT ----------------
def build_about():
    body = page_hero(crumbs((None, "About")), "About AA&amp;K", "An indigenous Ghanaian firm of tax practitioners, auditors and accountants, built on more than two decades of trusted service.", 3182812) + f'''
<section><div class="wrap split">
  <h2 class="reveal">Who we are</h2>
  <div class="reveal"><p>AA&amp;K has an excellent core team of well qualified tax practitioners, auditors and accountants with years of hands on, post qualification experience in senior and top management positions in the public and private sectors of Ghana, other African countries and the United Kingdom.</p>
  <p>The uniqueness of our firms is that we are indigenous and have professionals who have worked at the helm of Ghana's tax administration. Most of our clients have retainer agreements with us, while others engage us for specific needs.</p></div>
</div></section>
<section class="bg-grey" id="history"><div class="wrap">
  <h2 class="reveal">Our history</h2>
  <div class="pillars" style="margin-top:40px">
    <div class="pillar reveal" style="grid-template-columns:1fr"><div class="body"><span class="muted">Established 2001</span><h3 style="margin-top:6px">AA&amp;K Consulting Services Ltd</h3><p style="margin-top:12px">Incorporated in 2001 under Ghana's company law (Act 179). Provides taxation and business support services and is registered with the Chartered Institute of Taxation, Ghana.</p></div></div>
    <div class="pillar reveal" style="grid-template-columns:1fr"><div class="body"><span class="muted">ICAG Category A</span><h3 style="margin-top:6px">AA&amp;K Chartered Accountants</h3><p style="margin-top:12px">Incorporated under the Incorporated Private Partnerships Act, 1962 (Act 152). Provides auditing, accounting and liquidation services. Classified Category A by ICAG, practising certificate no. ICAG/F/2021/114, and registered with GARIA.</p></div></div>
  </div>
</div></section>
<section><div class="wrap">
  <h2 class="reveal">Our team in numbers</h2>
  <div class="stats reveal" style="margin-top:40px">
    <div class="stat"><b>25</b><span>Professionals and support staff</span></div>
    <div class="stat"><b>10</b><span>Chartered Accountants</span></div>
    <div class="stat"><b>5</b><span>Former officers of Ghana's tax administration</span></div>
    <div class="stat"><b>20</b><span>University graduates on our team</span></div>
  </div>
  <p class="reveal" style="margin-top:30px;max-width:820px">We also work with an extensive network of qualified associates in project management, law, quantity surveying, information technology and human resource development, so clients get complete solutions.</p>
</div></section>
<section class="bg-grey"><div class="wrap">
  <h2 class="reveal">What we stand for</h2>
  <div class="values" style="margin-top:40px">
    <div class="value reveal"><h3>Adding value</h3><p>Adding value to clients begins with ourselves. We invest in our people so they can deliver more for you.</p></div>
    <div class="value reveal"><h3>Insider insight</h3><p>Our experience inside Ghana's tax administration means practical advice grounded in how the system really works.</p></div>
    <div class="value reveal"><h3>Proven results</h3><p>From 80% average savings on tax audit assessments to 14 Ghana Club 100 clients, our record speaks for itself.</p></div>
  </div>
</div></section>
<section class="bg-wine"><div class="wrap quote-grid">
  <div class="reveal"><blockquote>A publication of the 19th edition of Ghana's Club 100 identified fourteen of our clients, with two of them in the top five. Our business continues to grow over the years due to our proficiency in the professional services we render.</blockquote>
  <div class="who"><div class="av">DA</div><div><b>David Adom</b><span>Managing Partner</span></div></div></div>
  <div class="club reveal"><a href="/our-people" class="btn">Meet our people</a></div>
</div></section>{CTA}'''
    page("about", "About Us", "Learn about AA&K Consulting Services Ltd and AA&K Chartered Accountants, an indigenous Ghanaian firm founded in 2001.", body, "about", og_img=3182812)

# ---------------- PEOPLE ----------------
def build_people():
    cards = "".join(f'<div class="person reveal{" lead-p" if lead else ""}"><div class="av">{ini}</div><div><h3>{name}</h3><p>{html.escape(role)}</p></div></div>' for ini, name, role, lead in PEOPLE)
    body = page_hero(crumbs((None, "Our people")), "Our people", "Highly qualified professionals with varied backgrounds and experience across the public and private sectors.", 3184339) + f'''
<section><div class="wrap">
  <div class="sec-head"><div><h2>Directors and management</h2></div></div>
  <div class="people">{cards}</div>
</div></section>
<section class="bg-grey"><div class="wrap split">
  <h2 class="reveal">A team of 25 professionals</h2>
  <div class="reveal"><p>Our staff includes ten Chartered Accountants, seven partially qualified professionals, three consultants and five support staff. Five of our people were officers in Ghana's tax administration.</p><a href="/careers" class="btn">Join our team</a></div>
</div></section>{CTA}'''
    page("our-people", "Our People", "Meet the directors and management team of AA&K, including Managing Partner David Adom.", body, "people", og_img=3184339)

# ---------------- INSIGHTS ----------------
def build_insights():
    body = page_hero(crumbs((None, "Insights")), "Insights", "Practical guidance on tax, audit and business decisions from the AA&amp;K team.", None, btn=False) + f'''
<section><div class="wrap"><div class="cards">{insight_cards(INSIGHTS)}</div></div></section>'''
    page("insights", "Insights", "Tax and business insights from AA&K, including guidance on GRA tax audits, tax health checks and due diligence.", body, "insights")
    os.makedirs(os.path.join(OUT, "insights"), exist_ok=True)
    for it in INSIGHTS:
        others = [x for x in INSIGHTS if x is not it]
        b = f'''<section class="page-hero"><div class="wrap">{crumbs(("/insights","Insights"),(None, it["tag"]))}
<div class="ph-panel"><div class="ph-text"><span class="muted">{it["tag"]} guide · {it["mins"]} minute read</span><h1 style="margin-top:10px;font-size:clamp(32px,3.6vw,46px)">{html.escape(it["title"])}</h1><p class="lead">{html.escape(it["summary"])}</p></div><div class="ph-img" style="background-image:url({px(it["img"],1400)})"></div></div></div></section>
<section><div class="wrap content-grid"><aside class="side"><h5>Need advice?</h5><p style="font-size:15px">Speak with our team about your situation.</p><a href="/contact-us" class="btn">Contact us</a></aside><article class="prose">{it["body"]}</article></div></section>
<section class="bg-grey"><div class="wrap"><h2 style="margin-bottom:36px">More insights</h2><div class="cards" style="grid-template-columns:repeat(2,1fr)">{insight_cards(others)}</div></div></section>'''
        page("insights/" + it["slug"], it["title"], it["summary"], b, "insights", og_img=it["img"])

# ---------------- CAREERS ----------------
def build_careers():
    body = page_hero(crumbs((None, "Careers")), "Careers at AA&amp;K", "Build your career with a firm that believes adding value to clients begins with its own people.", 3184465) + f'''
<section><div class="wrap split">
  <h2 class="reveal">Current openings</h2>
  <div class="reveal"><p>We currently have no job openings. We are always pleased to hear from talented accountants, auditors and tax professionals who share our commitment to excellent client service.</p>
  <p>Send your CV and a short cover note telling us which area interests you, whether tax, audit, advisory or business support, and we will keep it on file for future opportunities.</p>
  <a href="mailto:aak@ghana.com?subject=Career%20enquiry" class="btn">Send your CV</a></div>
</div></section>
<section class="bg-grey"><div class="wrap">
  <h2 class="reveal">Why join us</h2>
  <div class="values" style="margin-top:40px">
    <div class="value reveal"><h3>Learn from the best</h3><p>Work alongside Chartered Accountants and former leaders of Ghana's tax administration.</p></div>
    <div class="value reveal"><h3>Meaningful clients</h3><p>Serve leading organisations, including Ghana Club 100 companies, across every major sector.</p></div>
    <div class="value reveal"><h3>Grow your expertise</h3><p>Broad exposure across tax, audit, advisory and business support, with support for professional qualifications.</p></div>
  </div>
</div></section>'''
    page("careers", "Careers", "Careers at AA&K. Send your CV to join a team of chartered accountants and tax professionals in Accra.", body, "about", og_img=3184465)

# ---------------- CONTACT ----------------
def build_contact():
    opts = "".join(f"<option>{SERVICES[k]['name']}</option>" for k in NAV_SERVICES_ORDER)
    ic = lambda p: f'<div class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">{p}</svg></div>'
    body = page_hero(crumbs((None, "Contact")), "Contact us", "Contact us for support, a consultation or general enquiries. A member of our team will respond promptly.", None, btn=False) + f'''
<section><div class="wrap">
  <div class="contact-grid">
    <div class="reveal">
      <h2 style="margin-bottom:10px">Get in touch</h2>
      <div class="c-item">{ic('<path d="M22 16.9v3a2 2 0 01-2.2 2A19.8 19.8 0 012.1 4.2 2 2 0 014.1 2h3a2 2 0 012 1.7l.7 2.8a2 2 0 01-.5 2.1L8 9.9a16 16 0 006 6l1.3-1.3a2 2 0 012.1-.4l2.8.7a2 2 0 011.8 2z"/>')}<div><small>Telephone</small><b><a href="tel:+233302256224">+233 302 256 224</a> / 225</b></div></div>
      <div class="c-item">{ic('<rect x="2" y="4" width="20" height="16" rx="2"/><path d="M22 6l-10 7L2 6"/>')}<div><small>Email</small><b><a href="mailto:aak@ghana.com">aak@ghana.com</a></b></div></div>
      <div class="c-item">{ic('<path d="M21 10c0 7-9 13-9 13S3 17 3 10a9 9 0 0118 0z"/><circle cx="12" cy="10" r="3"/>')}<div><small>Office</small><b>9 Justice DF Annan BP, Tesano, Accra</b></div></div>
      <div class="c-item">{ic('<path d="M6 9V2h12v7M6 18H4a2 2 0 01-2-2v-5a2 2 0 012-2h16a2 2 0 012 2v5a2 2 0 01-2 2h-2"/><rect x="6" y="14" width="12" height="8"/>')}<div><small>Fax</small><b>+233 302 256 228</b></div></div>
    </div>
    <form class="form reveal" id="contactForm">
      <div class="f-row"><div class="field"><label for="name">Full name</label><input id="name" required></div><div class="field"><label for="company">Company</label><input id="company"></div></div>
      <div class="f-row"><div class="field"><label for="email">Email</label><input id="email" type="email" required></div><div class="field"><label for="phone">Phone</label><input id="phone"></div></div>
      <div class="field"><label for="service">How can we help?</label><select id="service">{opts}<option>GRA tax audit or dispute</option><option>General enquiry</option></select></div>
      <div class="field"><label for="msg">Message</label><textarea id="msg"></textarea></div>
      <button class="btn" type="submit">Send enquiry</button>
      <p class="muted" style="font-size:14px;margin-top:14px">Your enquiry opens in your email app, addressed to aak@ghana.com.</p>
    </form>
  </div>
  <div class="map reveal"><iframe title="AA&amp;K office, Tesano, Accra" loading="lazy" src="https://maps.google.com/maps?q=Justice%20DF%20Annan%20Road%2C%20Tesano%2C%20Accra&z=15&output=embed"></iframe></div>
</div></section>'''
    page("contact-us", "Contact Us", "Contact AA&K in Tesano, Accra. Call +233 302 256 224 or email aak@ghana.com.", body, "contact")

def build_misc():
    page("privacy-policy", "Privacy Policy", "AA&K privacy policy.", page_hero(crumbs((None, "Privacy Policy")), "Privacy policy", "How we handle the information you share with us.", None, btn=False) + '''
<section><div class="wrap prose" style="max-width:820px"><p>AA&amp;K Consulting Services Ltd and AA&amp;K Chartered Accountants respect your privacy. When you contact us by email, telephone or through this website, we use the information you provide only to respond to your enquiry and to deliver the services you request.</p><p>We do not sell or share your personal information with third parties for marketing purposes. Client information is handled in line with our professional duty of confidentiality and applicable data protection law in Ghana.</p><p>This website does not use advertising cookies. Embedded content such as maps may be provided by third parties under their own privacy policies.</p><p>For any questions about your information, contact us at <a href="mailto:aak@ghana.com" style="color:var(--wine);text-decoration:underline">aak@ghana.com</a>.</p></div></section>''')
    page("404", "Page not found", "Page not found.", '''<section><div class="wrap" style="text-align:center;padding:40px 0"><h1>Page cannot be found</h1><p class="lead" style="margin:18px auto 30px;max-width:560px">Sorry, we cannot find the page you are looking for. Try the menu above or return to the homepage.</p><a href="/" class="btn">Go to homepage</a></div></section>''')

def main():
    os.makedirs(OUT, exist_ok=True)
    shutil.copytree(os.path.join(SRC, "assets"), os.path.join(OUT, "assets"), dirs_exist_ok=True)
    with open(os.path.join(OUT, "assets", "favicon.svg"), "w") as f:
        f.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="12" fill="#4A1520"/><text x="32" y="42" font-family="Arial,sans-serif" font-weight="800" font-size="24" fill="#fff" text-anchor="middle">A<tspan fill="#E8A33D">&amp;</tspan>K</text></svg>')
    build_home(); build_services_overview()
    for k in NAV_SERVICES_ORDER: build_service(k)
    build_sectors(); build_about(); build_people(); build_insights(); build_careers(); build_contact(); build_misc()
    redirects = [{"source": "/about-us", "destination": "/about", "permanent": True},
                 {"source": "/news", "destination": "/insights", "permanent": True},
                 {"source": "/events", "destination": "/insights", "permanent": True},
                 {"source": "/services", "destination": "/our-services", "permanent": True}]
    with open(os.path.join(OUT, "vercel.json"), "w") as f:
        json.dump({"cleanUrls": True, "trailingSlash": False, "redirects": redirects}, f, indent=2)
    urls = ["", "about", "our-people", "our-services", *NAV_SERVICES_ORDER, "sectors", "insights", *("insights/" + i["slug"] for i in INSIGHTS), "careers", "contact-us"]
    with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{SITE}/{u}</loc></url>" for u in urls) + "</urlset>")
    with open(os.path.join(OUT, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")

if __name__ == "__main__":
    main()
