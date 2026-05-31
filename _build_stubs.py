#!/usr/bin/env python3
"""Generate 'coming soon' stub pages for Payloop with shared nav + footer.

Each stub mirrors the homepage's nav/footer (with relative paths adjusted for
directory depth) so the whole site is navigable. Run from payloop-site/:
    python3 _build_stubs.py
"""
import os

ROOT = os.path.dirname(os.path.abspath(__file__))

# (output_path, prefix_to_root, title, eyebrow, heading, subcopy)
PAGES = [
    ("pricing.html", "", "Pricing", "Pricing",
     "Simple, honest pricing.",
     "Plans from $35/mo. Payroll, HR, benefits, and AI workflows in one bill — no setup fees, no contracts. The full pricing table is on its way."),
    ("product/payroll.html", "../", "Payroll", "Product · Payroll",
     "Payroll that runs itself.",
     "Calculate hours, apply your comp rules, draft every run, and file federal, state & local taxes automatically. The full payroll tour is coming soon."),
    ("product/hr.html", "../", "HR & Onboarding", "Product · HR & Onboarding",
     "Onboarding in the time it takes to get coffee.",
     "Custom flows by role and location, self-serve docs and banking, auto-generated offer letters. The full HR tour is coming soon."),
    ("product/benefits.html", "../", "Benefits", "Product · Benefits",
     "Affordable benefits, brokered by us.",
     "Health, dental, vision, 401(k), HSA, FSA — all synced to payroll with no admin fees. The full benefits tour is coming soon."),
    ("product/time.html", "../", "Time & Leave", "Product · Time & Leave",
     "Time and leave, synced to pay.",
     "Timesheets, PTO, and custom leave policies by team, role, or location — all flowing straight into payroll. Coming soon."),
    ("product/ai.html", "../", "Payloop AI", "Product · AI workflows",
     "Your AI ops team, hired.",
     "A payroll lead, HR coordinator, and compliance watchdog that read your handbook, draft the work, show their reasoning, and let you approve. The full AI page is coming soon."),
    ("compare/gusto.html", "../", "Payloop vs Gusto", "Compare",
     "Payloop vs Gusto.",
     "Same audience, same category — but AI-native and fully customizable. A side-by-side breakdown is coming soon."),
    ("customers.html", "", "Customers", "Customers",
     "Loved by 2,400+ small teams.",
     "Stories from the teams who replaced their HR stack with Payloop — including Priya at Northstar Robotics. Coming soon."),
    ("resources.html", "", "Resources", "Resources",
     "Guides, docs, and the Payloop blog.",
     "Searchable help center, setup walkthroughs, and writing on running a modern small team. Coming soon."),
    ("instant-demo.html", "", "Instant demo", "Instant demo",
     "See Payloop in action.",
     "A 2-minute, no-signup walkthrough of payroll, onboarding, and the AI assistants. Coming soon."),
    ("solutions/startups.html", "../", "For Startups", "Solutions · Startups",
     "HR ops for startups.",
     "Move fast without a people team — Payloop handles payroll, equity-friendly onboarding, and compliance. Coming soon."),
    ("solutions/agencies.html", "../", "For Agencies", "Solutions · Agencies",
     "HR ops for agencies.",
     "Contractor payments, project-based teams, and flexible comp — built for how agencies actually run. Coming soon."),
    ("solutions/healthcare.html", "../", "For Healthcare", "Solutions · Healthcare",
     "HR ops for healthcare teams.",
     "Shift-based time tracking, certifications, and multi-location compliance for clinics and practices. Coming soon."),
    ("solutions/multi-state.html", "../", "For Multi-state teams", "Solutions · Multi-state",
     "Built for multi-state teams.",
     "Hire anywhere in the US — Payloop handles registration, filings, and per-state rules automatically. Coming soon."),
]

PRIMARY_LOGO = '''<svg viewBox="0 0 520 140" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
          <g transform="translate(20,18)">
            <rect x="0" y="0" width="104" height="104" rx="28" fill="#FFE0DA"/>
            <path d="M 32 86 L 32 38 Q 32 22 52 22 Q 76 22 76 44 Q 76 66 52 66 L 42 66" stroke="#FF6B5B" stroke-width="14" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
            <circle cx="52" cy="44" r="6.5" fill="#37C99A"/>
          </g>
          <text x="146" y="92" font-family="'Plus Jakarta Sans',sans-serif" font-weight="800" font-size="78" letter-spacing="-3" fill="#1E1B33">payloop</text>
          <circle cx="497" cy="86" r="7" fill="#FF6B5B"/>
        </svg>'''

FOOTER_LOGO = '''<svg class="f-logo" viewBox="0 0 520 140" xmlns="http://www.w3.org/2000/svg" aria-label="Payloop">
            <g transform="translate(20,18)">
              <rect x="1" y="1" width="102" height="102" rx="27" fill="none" stroke="#FFFFFF" stroke-width="2" opacity="0.25"/>
              <path d="M 32 86 L 32 38 Q 32 22 52 22 Q 76 22 76 44 Q 76 66 52 66 L 42 66" stroke="#FFFFFF" stroke-width="14" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
              <circle cx="52" cy="44" r="6.5" fill="#FFFFFF"/>
            </g>
            <text x="146" y="92" font-family="'Plus Jakarta Sans',sans-serif" font-weight="800" font-size="78" letter-spacing="-3" fill="#FFFFFF">payloop</text>
            <circle cx="497" cy="86" r="7" fill="#FFFFFF"/>
          </svg>'''

CARET = '<svg class="caret" viewBox="0 0 12 12" aria-hidden="true"><path d="M2 4l4 4 4-4" stroke="currentColor" stroke-width="1.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'

SOCIAL = '''<a href="#" aria-label="Payloop on X"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M18.2 2H21l-6.5 7.4L22 22h-6.3l-4.5-5.9L5.9 22H3l7-8L2 2h6.5l4 5.4L18.2 2zm-1.1 18h1.7L7 3.8H5.2L17.1 20z"/></svg></a>
          <a href="#" aria-label="Payloop on LinkedIn"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4.98 3.5A2.5 2.5 0 1 0 5 8.5a2.5 2.5 0 0 0-.02-5zM3 9h4v12H3zM10 9h3.8v1.7h.05c.53-1 1.83-2.05 3.77-2.05 4.03 0 4.78 2.65 4.78 6.1V21h-4v-5.3c0-1.26-.02-2.9-1.77-2.9-1.77 0-2.04 1.38-2.04 2.8V21h-4z"/></svg></a>
          <a href="#" aria-label="Payloop on YouTube"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M23 12s0-3.2-.4-4.7a3 3 0 0 0-2.1-2.1C18.9 4.8 12 4.8 12 4.8s-6.9 0-8.5.4A3 3 0 0 0 1.4 7.3C1 8.8 1 12 1 12s0 3.2.4 4.7a3 3 0 0 0 2.1 2.1c1.6.4 8.5.4 8.5.4s6.9 0 8.5-.4a3 3 0 0 0 2.1-2.1C23 15.2 23 12 23 12zM9.8 15.3V8.7l5.7 3.3-5.7 3.3z"/></svg></a>'''


def page(prefix, title, eyebrow, heading, subcopy):
    p = prefix  # path to site root
    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Payloop — {title}</title>
  <meta name="description" content="{subcopy}" />
  <link rel="icon" type="image/svg+xml" href="{p}assets/logo/payloop-favicon.svg" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;600;700;800&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@500&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="{p}styles.css" />
</head>
<body>
  <header class="nav scrolled" id="nav">
    <div class="container">
      <a href="{p}index.html" class="nav-logo" aria-label="Payloop home">{PRIMARY_LOGO}</a>
      <nav class="nav-links" aria-label="Primary">
        <a href="{p}index.html" class="nav-link">Why Payloop</a>
        <div class="has-menu">
          <a href="#" class="nav-link" aria-haspopup="true">Product {CARET}</a>
          <div class="menu" role="menu">
            <a href="{p}product/payroll.html"><span class="mi-title">Payroll</span></a>
            <a href="{p}product/hr.html"><span class="mi-title">HR &amp; Onboarding</span></a>
            <a href="{p}product/benefits.html"><span class="mi-title">Benefits</span></a>
            <a href="{p}product/time.html"><span class="mi-title">Time &amp; Leave</span></a>
            <a href="{p}product/ai.html"><span class="mi-title">AI workflows <span class="badge-new">New</span></span></a>
          </div>
        </div>
        <div class="has-menu">
          <a href="#" class="nav-link" aria-haspopup="true">Solutions {CARET}</a>
          <div class="menu" role="menu">
            <a href="{p}solutions/startups.html"><span class="mi-title">Startups</span></a>
            <a href="{p}solutions/agencies.html"><span class="mi-title">Agencies</span></a>
            <a href="{p}solutions/healthcare.html"><span class="mi-title">Healthcare</span></a>
            <a href="{p}solutions/multi-state.html"><span class="mi-title">Multi-state teams</span></a>
          </div>
        </div>
        <a href="{p}pricing.html" class="nav-link">Pricing</a>
        <a href="{p}resources.html" class="nav-link">Resources</a>
      </nav>
      <div class="nav-cta">
        <a href="#" class="nav-signin">Sign in</a>
        <a href="#" class="btn btn-primary">Start free <span class="arrow" aria-hidden="true">&rarr;</span></a>
        <button class="nav-burger" id="burger" aria-label="Open menu" aria-expanded="false"><span></span></button>
      </div>
    </div>
  </header>

  <div class="mobile-menu" id="mobileMenu">
    <a href="{p}index.html">Why Payloop</a>
    <a href="{p}product/payroll.html">Payroll</a>
    <a href="{p}product/hr.html">HR &amp; Onboarding</a>
    <a href="{p}product/benefits.html">Benefits</a>
    <a href="{p}product/time.html">Time &amp; Leave</a>
    <a href="{p}product/ai.html">AI workflows</a>
    <a href="{p}pricing.html">Pricing</a>
    <a href="{p}resources.html">Resources</a>
    <div class="mm-cta">
      <a href="#" class="btn btn-ghost">Sign in</a>
      <a href="#" class="btn btn-primary">Start free <span class="arrow" aria-hidden="true">&rarr;</span></a>
    </div>
  </div>

  <main>
    <section class="stub">
      <div class="container">
        <div class="inner">
          <span class="pill pill-ai"><span class="dot"></span> Coming soon</span>
          <span class="eyebrow" style="display:block;margin-bottom:10px">{eyebrow}</span>
          <h1>{heading}</h1>
          <p>{subcopy}</p>
          <div class="btns">
            <a href="#" class="btn btn-primary btn-lg">Start free <span class="arrow" aria-hidden="true">&rarr;</span></a>
            <a href="{p}index.html" class="btn btn-ghost btn-lg">Back to home</a>
          </div>
        </div>
      </div>
    </section>
  </main>

  <footer class="footer">
    <div class="container">
      <div class="footer-cols">
        <div class="footer-brand">
          {FOOTER_LOGO}
          <p>Payroll, HR, and benefits — automated end-to-end, customizable end-to-end. Built for small teams.</p>
        </div>
        <div class="footer-col">
          <button class="acc-btn"><h4>Product</h4></button>
          <ul>
            <li><a href="{p}product/payroll.html">Payroll</a></li>
            <li><a href="{p}product/hr.html">HR &amp; Onboarding</a></li>
            <li><a href="{p}product/benefits.html">Benefits</a></li>
            <li><a href="{p}product/time.html">Time &amp; Leave</a></li>
            <li><a href="{p}product/ai.html">AI workflows</a></li>
          </ul>
        </div>
        <div class="footer-col">
          <button class="acc-btn"><h4>Solutions</h4></button>
          <ul>
            <li><a href="{p}solutions/startups.html">Startups</a></li>
            <li><a href="{p}solutions/agencies.html">Agencies</a></li>
            <li><a href="{p}solutions/healthcare.html">Healthcare</a></li>
            <li><a href="{p}solutions/multi-state.html">Multi-state teams</a></li>
          </ul>
        </div>
        <div class="footer-col">
          <button class="acc-btn"><h4>Compare</h4></button>
          <ul>
            <li><a href="{p}compare/gusto.html">vs Gusto</a></li>
            <li><a href="#">vs Rippling</a></li>
            <li><a href="#">vs ADP</a></li>
            <li><a href="{p}pricing.html">Pricing</a></li>
          </ul>
        </div>
        <div class="footer-col">
          <button class="acc-btn"><h4>Company</h4></button>
          <ul>
            <li><a href="{p}customers.html">Customers</a></li>
            <li><a href="{p}resources.html">Resources</a></li>
            <li><a href="#">About</a></li>
            <li><a href="#">Careers</a></li>
            <li><a href="#">Privacy &amp; Terms</a></li>
          </ul>
        </div>
      </div>
      <div class="footer-bottom">
        <span class="copy">&copy; 2026 Payloop, Inc. All rights reserved.</span>
        <div class="footer-social">{SOCIAL}</div>
        <span class="copy">English (US)</span>
      </div>
    </div>
  </footer>

  <script src="{p}script.js"></script>
</body>
</html>
'''


def main():
    for out, prefix, title, eyebrow, heading, subcopy in PAGES:
        path = os.path.join(ROOT, out)
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(page(prefix, title, eyebrow, heading, subcopy))
        print("wrote", out)
    print("done:", len(PAGES), "stub pages")


if __name__ == "__main__":
    main()
