"""
Consolidate 5 Brand action-plan visual HTMLs into 1 file with 5 tabs (JP, TW, ID, VN, US).
Uses iframe srcdoc to preserve each source HTML's styling + content without CSS conflicts.
"""
import html as html_mod
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MARKETS = [
    {
        'slug': 'jp',
        'flag': '🇯🇵',
        'label': 'Japan',
        'label_vi': 'Nhật Bản',
        'positioning': 'Layered Learning Companion',
        'tagline': '5 segments, 1 brand umbrella. VN expat dominant · JP native awareness · Chinese/Korean/Nepalese separate.',
        'source': 'Reports/Visual/jp_visual_all_202604_editorial_2026-Q2.html',
        'md_source': 'Finalized/jp_brand_all_20260415_action-plan-option-c-layered.md',
    },
    {
        'slug': 'tw',
        'flag': '🇹🇼',
        'label': 'Taiwan',
        'label_vi': 'Đài Loan',
        'positioning': 'Layered — AI Companion + Dict/JLPT + Cultural Identity',
        'tagline': '#2 DL share nhưng invisible trên community. PTT/Dcard seeding + AI proof-point + JLPT identity bridge.',
        'source': 'Finalized/tw_visual_all_202604_editorial_action-plan-Q2-2026.html',
        'md_source': 'Finalized/tw_brand_all_20260416_action-plan-option-c-layered.md',
    },
    {
        'slug': 'id',
        'flag': '🇮🇩',
        'label': 'Indonesia',
        'label_vi': 'Indonesia',
        'positioning': 'All-in-one Japanese Learning Companion',
        'tagline': 'JLPT backbone. Hypothesis-anchored: pre-JP vs post-JP segment. Grammar audit là gating.',
        'source': 'Finalized/id_visual_brand_20260416_action-plan-option-c-editorial.html',
        'md_source': 'Finalized/id_brand_all_20260416_action-plan-option-c-all-in-one.md',
    },
    {
        'slug': 'vn',
        'flag': '🇻🇳',
        'label': 'Vietnam',
        'label_vi': 'Việt Nam',
        'positioning': 'Hybrid B+C — Niche Expansion + Vertical Deepening',
        'tagline': 'Nơi tiếng Nhật gặp mục tiêu của bạn. Authority Partnership 2.0 + Business Japanese MVP + FB rebalance.',
        'source': 'Finalized/vn_visual_brand_202604_editorial_2026-Q2.html',
        'md_source': 'Finalized/vn_brand_all_20260416_action-plan-hybrid-bc.md',
    },
    {
        'slug': 'us',
        'flag': '🇺🇸',
        'label': 'United States',
        'label_vi': 'Hoa Kỳ',
        'positioning': 'Lookup → Learn Companion',
        'tagline': 'The Japanese dictionary that learns from what you look up. Phase 0 gating. Reddit long-game.',
        'source': 'Finalized/us_visual_all_202604_editorial_q2-strategy-action-plan.html',
        'md_source': 'Finalized/us_brand_all_20260416_action-plan-option-a-lookup-to-learn.md',
    },
]


def load_source(path: str) -> str:
    full = os.path.join(ROOT, path)
    with open(full, 'r', encoding='utf-8') as f:
        return f.read()


def escape_for_srcdoc(html_content: str) -> str:
    """Escape HTML for use inside srcdoc=\"...\" attribute.
    We use double quotes for srcdoc, so only escape those + &.
    """
    return (html_content
            .replace('&', '&amp;')
            .replace('"', '&quot;'))


def build_consolidated() -> str:
    # Preload all source HTMLs
    for m in MARKETS:
        m['html'] = load_source(m['source'])
        m['escaped'] = escape_for_srcdoc(m['html'])
        m['size_kb'] = len(m['html']) // 1024

    total_size_kb = sum(m['size_kb'] for m in MARKETS)

    tabs_nav = ''.join([
        f'''
      <button class="tab-btn{' active' if i == 0 else ''}" data-tab="{m['slug']}" role="tab" aria-selected="{'true' if i == 0 else 'false'}">
        <span class="tab-flag">{m['flag']}</span>
        <span class="tab-label">{m['label']}</span>
        <span class="tab-meta">{m['positioning'][:32]}{'…' if len(m['positioning']) > 32 else ''}</span>
      </button>'''
        for i, m in enumerate(MARKETS)
    ])

    tab_summaries = ''.join([
        f'''
        <article class="summary-card" data-tab-peek="{m['slug']}">
          <span class="summary-index">0{i+1}</span>
          <span class="summary-flag">{m['flag']}</span>
          <h3 class="summary-title">{m['label']} <span class="summary-vi">· {m['label_vi']}</span></h3>
          <p class="summary-positioning">{m['positioning']}</p>
          <p class="summary-tagline">{m['tagline']}</p>
        </article>'''
        for i, m in enumerate(MARKETS)
    ])

    iframes = ''.join([
        f'''
      <div class="tab-panel{' active' if i == 0 else ''}" data-panel="{m['slug']}" role="tabpanel" aria-labelledby="tab-{m['slug']}">
        <iframe
          class="market-frame"
          data-market="{m['slug']}"
          srcdoc="{m['escaped']}"
          title="{m['label']} — Q2/2026 Action Plan"
          loading="{'eager' if i == 0 else 'lazy'}"
        ></iframe>
      </div>'''
        for i, m in enumerate(MARKETS)
    ])

    source_list = ''.join([
        f'''
        <li>
          <span class="src-flag">{m['flag']}</span>
          <span class="src-label">{m['label']}</span>
          <a class="src-link" href="{m['source'].replace(' ', '%20')}" target="_blank" rel="noopener">{os.path.basename(m['source'])}</a>
          <span class="src-size">{m['size_kb']}KB</span>
        </li>'''
        for m in MARKETS
    ])

    md_list = ''.join([
        f'''
        <li>
          <span class="src-flag">{m['flag']}</span>
          <span class="src-label">{m['label']}</span>
          <a class="src-link" href="{m['md_source'].replace(' ', '%20')}" target="_blank" rel="noopener">{os.path.basename(m['md_source'])}</a>
        </li>'''
        for m in MARKETS
    ])

    return f'''<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Mazii · Q2/2026 Brand Strategy · 5 Markets</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700;800&family=Geist+Mono:wght@400;500;600&display=swap&subset=latin,vietnamese" rel="stylesheet" />
  <style>
    /* ====== Tokens — Dark Editorial v2.1 ====== */
    :root {{
      --bg: #0C0C0D;
      --raise: #121214;
      --raise-2: #18181B;
      --hairline: #27272A;
      --hairline-2: #1F1F22;
      --text-primary: #EDEDED;
      --text-secondary: #A0A0A0;
      --text-tertiary: #737373;
      --text-highlight: #FAFAFA;

      --primary: #4D9BFF;           /* Mazii Blue lightened for dark */
      --primary-soft: rgba(77, 155, 255, 0.12);
      --positive: #31CC66;
      --negative: #FF6B5E;
      --accent-warm: #FFB700;

      --space-xs: 6px;
      --space-sm: 12px;
      --space-md: 24px;
      --space-lg: 48px;
      --space-xl: 72px;
      --space-2xl: 96px;

      --max-prose: 640px;
      --max-content: 1120px;
      --max-page: 1440px;

      --font-display: "Montserrat", -apple-system, "Segoe UI", sans-serif;
      --font-mono: "Geist Mono", "SF Mono", "JetBrains Mono", monospace;
    }}

    * {{ box-sizing: border-box; margin: 0; padding: 0; }}

    html, body {{
      background: var(--bg);
      color: var(--text-primary);
      font-family: var(--font-display);
      font-size: 17px;
      line-height: 1.55;
      -webkit-font-smoothing: antialiased;
      text-rendering: optimizeLegibility;
      font-variant-numeric: tabular-nums;
    }}

    ::selection {{ background: var(--primary-soft); color: var(--text-highlight); }}

    /* ====== Ambient glow (subtle) ====== */
    body::before {{
      content: "";
      position: fixed;
      inset: 0;
      background: radial-gradient(ellipse 60% 40% at 50% -10%, rgba(77, 155, 255, 0.08), transparent 60%);
      pointer-events: none;
      z-index: 0;
    }}

    /* ====== Sticky compressed header ====== */
    .top-bar {{
      position: sticky;
      top: 0;
      z-index: 50;
      background: rgba(12, 12, 13, 0.84);
      backdrop-filter: blur(12px);
      -webkit-backdrop-filter: blur(12px);
      border-bottom: 1px solid var(--hairline);
    }}

    .top-bar-inner {{
      max-width: var(--max-page);
      margin: 0 auto;
      padding: 14px 40px;
      display: flex;
      align-items: center;
      gap: var(--space-md);
    }}

    .brand-mark {{
      display: flex;
      align-items: center;
      gap: 10px;
      font-family: var(--font-display);
      font-weight: 700;
      font-size: 15px;
      letter-spacing: -0.01em;
      color: var(--text-highlight);
    }}

    .brand-dot {{
      width: 10px;
      height: 10px;
      border-radius: 2px;
      background: var(--primary);
      box-shadow: 0 0 12px rgba(77, 155, 255, 0.5);
    }}

    .top-bar-meta {{
      margin-left: auto;
      font-family: var(--font-mono);
      font-size: 12px;
      color: var(--text-tertiary);
      letter-spacing: 0.04em;
      text-transform: uppercase;
    }}

    /* ====== Hero ====== */
    .hero {{
      position: relative;
      z-index: 1;
      max-width: var(--max-page);
      margin: 0 auto;
      padding: 88px 40px 64px;
    }}

    .eyebrow {{
      font-family: var(--font-mono);
      font-size: 12px;
      font-weight: 500;
      color: var(--text-tertiary);
      letter-spacing: 0.12em;
      text-transform: uppercase;
      margin-bottom: var(--space-lg);
    }}

    .eyebrow .sep {{ margin: 0 10px; opacity: 0.4; }}

    .hero-statement {{
      font-family: var(--font-display);
      font-size: clamp(52px, 7vw, 104px);
      font-weight: 700;
      line-height: 0.96;
      letter-spacing: -0.035em;
      color: var(--text-highlight);
      max-width: 1000px;
      margin-bottom: var(--space-lg);
    }}

    .hero-statement .accent {{ color: var(--primary); }}

    .hero-lead {{
      max-width: 620px;
      font-size: 20px;
      line-height: 1.55;
      color: var(--text-secondary);
      margin-bottom: var(--space-xl);
    }}

    .hero-figures {{
      display: flex;
      flex-wrap: wrap;
      gap: var(--space-xl);
      padding-top: var(--space-lg);
      border-top: 1px solid var(--hairline);
    }}

    .hero-fig {{
      display: flex;
      flex-direction: column;
      gap: 4px;
    }}

    .hero-fig-value {{
      font-family: var(--font-mono);
      font-size: clamp(40px, 5vw, 60px);
      font-weight: 600;
      line-height: 1.0;
      color: var(--text-highlight);
      letter-spacing: -0.02em;
    }}

    .hero-fig-value.primary {{ color: var(--primary); }}

    .hero-fig-label {{
      font-family: var(--font-mono);
      font-size: 12px;
      font-weight: 500;
      color: var(--text-tertiary);
      letter-spacing: 0.08em;
      text-transform: uppercase;
      margin-top: 6px;
    }}

    /* ====== Summary cards row ====== */
    .summary {{
      position: relative;
      z-index: 1;
      max-width: var(--max-page);
      margin: 0 auto;
      padding: 0 40px var(--space-xl);
    }}

    .summary-grid {{
      display: grid;
      grid-template-columns: repeat(5, 1fr);
      gap: 0;
      border-top: 1px solid var(--hairline);
      border-bottom: 1px solid var(--hairline);
    }}

    .summary-card {{
      padding: var(--space-md) 20px;
      border-right: 1px solid var(--hairline);
      cursor: pointer;
      transition: background 180ms ease;
      display: flex;
      flex-direction: column;
      gap: 8px;
      min-height: 200px;
    }}

    .summary-card:last-child {{ border-right: none; }}

    .summary-card:hover {{
      background: var(--raise);
    }}

    .summary-card:hover .summary-title,
    .summary-card.is-active .summary-title {{
      color: var(--primary);
    }}

    .summary-index {{
      font-family: var(--font-mono);
      font-size: 11px;
      font-weight: 500;
      color: var(--text-tertiary);
      letter-spacing: 0.1em;
    }}

    .summary-flag {{
      font-size: 22px;
      line-height: 1;
    }}

    .summary-title {{
      font-family: var(--font-display);
      font-size: 20px;
      font-weight: 700;
      line-height: 1.2;
      color: var(--text-highlight);
      letter-spacing: -0.01em;
      transition: color 180ms ease;
    }}

    .summary-vi {{
      font-weight: 400;
      color: var(--text-tertiary);
      font-size: 14px;
    }}

    .summary-positioning {{
      font-size: 13px;
      font-weight: 500;
      color: var(--primary);
      line-height: 1.35;
      letter-spacing: -0.005em;
    }}

    .summary-tagline {{
      font-size: 13px;
      line-height: 1.45;
      color: var(--text-secondary);
      margin-top: auto;
    }}

    /* ====== Tab navigation ====== */
    .tab-nav-wrap {{
      position: sticky;
      top: 53px;
      z-index: 40;
      background: rgba(12, 12, 13, 0.92);
      backdrop-filter: blur(16px);
      -webkit-backdrop-filter: blur(16px);
      border-bottom: 1px solid var(--hairline);
    }}

    .tab-nav {{
      max-width: var(--max-page);
      margin: 0 auto;
      padding: 0 40px;
      display: grid;
      grid-template-columns: repeat(5, 1fr);
    }}

    .tab-btn {{
      appearance: none;
      background: transparent;
      border: none;
      padding: 18px 16px 16px;
      display: flex;
      flex-direction: column;
      align-items: flex-start;
      gap: 4px;
      cursor: pointer;
      font-family: var(--font-display);
      color: var(--text-secondary);
      text-align: left;
      position: relative;
      transition: color 180ms ease;
      border-right: 1px solid var(--hairline-2);
    }}

    .tab-btn:last-child {{ border-right: none; }}

    .tab-btn::after {{
      content: "";
      position: absolute;
      left: 16px;
      right: 16px;
      bottom: -1px;
      height: 2px;
      background: var(--primary);
      opacity: 0;
      transform: scaleX(0.4);
      transform-origin: left;
      transition: opacity 220ms ease, transform 220ms ease;
    }}

    .tab-btn:hover {{ color: var(--text-primary); }}

    .tab-btn.active {{ color: var(--text-highlight); }}

    .tab-btn.active::after {{
      opacity: 1;
      transform: scaleX(1);
    }}

    .tab-flag {{ font-size: 18px; line-height: 1; }}

    .tab-label {{
      font-size: 16px;
      font-weight: 700;
      letter-spacing: -0.01em;
    }}

    .tab-meta {{
      font-family: var(--font-mono);
      font-size: 11px;
      font-weight: 500;
      color: var(--text-tertiary);
      letter-spacing: 0.02em;
      line-height: 1.3;
    }}

    .tab-btn.active .tab-meta {{ color: var(--primary); }}

    /* ====== Tab panels (iframes) ====== */
    .tabs-main {{
      position: relative;
      z-index: 1;
      max-width: var(--max-page);
      margin: 0 auto;
      padding: 0 40px;
    }}

    .tab-panel {{
      display: none;
    }}

    .tab-panel.active {{
      display: block;
    }}

    .market-frame {{
      width: 100%;
      min-height: 90vh;
      height: 5000px;
      border: none;
      background: var(--bg);
      border-top: 1px solid var(--hairline);
      border-bottom: 1px solid var(--hairline);
      display: block;
    }}

    /* ====== Footer ====== */
    .footer {{
      position: relative;
      z-index: 1;
      max-width: var(--max-page);
      margin: 0 auto;
      padding: var(--space-xl) 40px var(--space-2xl);
      border-top: 1px solid var(--hairline);
    }}

    .footer-inner {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: var(--space-xl);
    }}

    .footer-section h4 {{
      font-family: var(--font-mono);
      font-size: 11px;
      font-weight: 500;
      color: var(--text-tertiary);
      letter-spacing: 0.12em;
      text-transform: uppercase;
      margin-bottom: var(--space-md);
    }}

    .footer-meta {{
      display: grid;
      grid-template-columns: 140px 1fr;
      gap: 10px 20px;
      font-size: 14px;
    }}

    .footer-meta dt {{
      color: var(--text-tertiary);
      font-weight: 500;
    }}

    .footer-meta dd {{
      color: var(--text-primary);
      font-family: var(--font-mono);
      font-size: 13px;
    }}

    .footer-sources {{
      list-style: none;
      display: flex;
      flex-direction: column;
      gap: var(--space-sm);
    }}

    .footer-sources li {{
      display: flex;
      align-items: center;
      gap: 10px;
      font-size: 13px;
      color: var(--text-secondary);
    }}

    .src-flag {{ font-size: 16px; }}

    .src-label {{
      font-weight: 600;
      color: var(--text-primary);
      min-width: 100px;
    }}

    .src-link {{
      color: var(--primary);
      text-decoration: none;
      font-family: var(--font-mono);
      font-size: 12px;
      border-bottom: 1px solid transparent;
      transition: border-color 160ms ease;
    }}

    .src-link:hover {{
      border-bottom-color: var(--primary);
    }}

    .src-size {{
      font-family: var(--font-mono);
      font-size: 11px;
      color: var(--text-tertiary);
      margin-left: auto;
    }}

    .footer-tail {{
      margin-top: var(--space-xl);
      padding-top: var(--space-md);
      border-top: 1px solid var(--hairline-2);
      font-family: var(--font-mono);
      font-size: 11px;
      color: var(--text-tertiary);
      letter-spacing: 0.04em;
      display: flex;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: var(--space-sm);
    }}

    /* ====== Reveal motion ====== */
    .reveal {{
      opacity: 0;
      transform: translateY(12px);
      transition: opacity 600ms cubic-bezier(0.22, 1, 0.36, 1),
                  transform 600ms cubic-bezier(0.22, 1, 0.36, 1);
    }}

    .reveal.in-view {{
      opacity: 1;
      transform: translateY(0);
    }}

    .reveal-stagger > * {{
      opacity: 0;
      transform: translateY(8px);
      transition: opacity 400ms cubic-bezier(0.22, 1, 0.36, 1),
                  transform 400ms cubic-bezier(0.22, 1, 0.36, 1);
    }}

    .reveal-stagger.in-view > * {{
      opacity: 1;
      transform: translateY(0);
    }}

    .reveal-stagger.in-view > *:nth-child(1) {{ transition-delay: 0ms; }}
    .reveal-stagger.in-view > *:nth-child(2) {{ transition-delay: 70ms; }}
    .reveal-stagger.in-view > *:nth-child(3) {{ transition-delay: 140ms; }}
    .reveal-stagger.in-view > *:nth-child(4) {{ transition-delay: 210ms; }}
    .reveal-stagger.in-view > *:nth-child(5) {{ transition-delay: 280ms; }}

    /* ====== Responsive ====== */
    @media (max-width: 1024px) {{
      .summary-grid {{ grid-template-columns: repeat(2, 1fr); }}
      .summary-card {{ border-bottom: 1px solid var(--hairline); min-height: auto; }}
      .summary-card:nth-child(2n) {{ border-right: none; }}
      .tab-nav {{ grid-template-columns: repeat(5, 1fr); overflow-x: auto; }}
      .tab-btn {{ min-width: 140px; }}
      .hero {{ padding: 64px 24px 48px; }}
      .summary, .tabs-main, .footer {{ padding-left: 24px; padding-right: 24px; }}
      .footer-inner {{ grid-template-columns: 1fr; gap: var(--space-lg); }}
    }}

    @media (max-width: 640px) {{
      .top-bar-inner {{ padding: 12px 20px; }}
      .summary-grid {{ grid-template-columns: 1fr; }}
      .summary-card {{ border-right: none; }}
      .tab-nav {{ grid-template-columns: repeat(5, minmax(120px, 1fr)); }}
      .tab-label {{ font-size: 14px; }}
      .tab-meta {{ display: none; }}
      .hero-figures {{ gap: var(--space-lg); }}
    }}

    /* ====== Print ====== */
    @media print {{
      .top-bar, .tab-nav-wrap {{ position: static; }}
      .tab-panel {{ display: block !important; page-break-before: always; }}
      .market-frame {{ height: auto; min-height: 0; }}
    }}
  </style>
</head>
<body>

  <!-- ====== Sticky top bar ====== -->
  <header class="top-bar">
    <div class="top-bar-inner">
      <div class="brand-mark">
        <span class="brand-dot"></span>
        <span>Mazii · Brand Strategy</span>
      </div>
      <div class="top-bar-meta">Q2/2026 · 5 Markets · Consolidated Action Plan</div>
    </div>
  </header>

  <!-- ====== Hero ====== -->
  <section class="hero reveal">
    <div class="eyebrow">
      Strategic Consolidation
      <span class="sep">·</span>
      April 2026
      <span class="sep">·</span>
      Q2/2026 Execution · Q3 Extension Milestones
    </div>

    <h1 class="hero-statement">
      Năm thị trường. Năm chiến lược <span class="accent">khác nhau</span>. Một brand Mazii.
    </h1>

    <p class="hero-lead">
      Tổng hợp 5 Multi-channel Action Plan đã approved cho Q2/2026 — mỗi market có psychology
      khác nhau, positioning khác nhau, channel mix khác nhau. Không copy-paste chiến lược.
      Click tab để xem chi tiết execution từng thị trường.
    </p>

    <div class="hero-figures reveal-stagger">
      <div class="hero-fig">
        <span class="hero-fig-value primary">05</span>
        <span class="hero-fig-label">Thị trường</span>
      </div>
      <div class="hero-fig">
        <span class="hero-fig-value">Q2</span>
        <span class="hero-fig-label">Execution window</span>
      </div>
      <div class="hero-fig">
        <span class="hero-fig-value">T4–T6</span>
        <span class="hero-fig-label">2026 (+ Q3 milestones)</span>
      </div>
      <div class="hero-fig">
        <span class="hero-fig-value">5×</span>
        <span class="hero-fig-label">Positioning riêng biệt</span>
      </div>
      <div class="hero-fig">
        <span class="hero-fig-value">~{total_size_kb}KB</span>
        <span class="hero-fig-label">Full narrative preserved</span>
      </div>
    </div>
  </section>

  <!-- ====== Summary cards (5 markets at a glance) ====== -->
  <section class="summary reveal">
    <div class="summary-grid reveal-stagger">
      {tab_summaries}
    </div>
  </section>

  <!-- ====== Tab navigation ====== -->
  <nav class="tab-nav-wrap">
    <div class="tab-nav" role="tablist" aria-label="Market action plans">
      {tabs_nav}
    </div>
  </nav>

  <!-- ====== Tab panels ====== -->
  <main class="tabs-main">
    {iframes}
  </main>

  <!-- ====== Footer ====== -->
  <footer class="footer">
    <div class="footer-inner">
      <div class="footer-section">
        <h4>Report Metadata</h4>
        <dl class="footer-meta">
          <dt>Report Date</dt><dd>16/04/2026</dd>
          <dt>Period</dt><dd>Q2/2026 (T4–T6) + Q3 milestones</dd>
          <dt>Scope</dt><dd>JP · TW · ID · VN · US</dd>
          <dt>Analyst</dt><dd>Strategic Consultant Mode C</dd>
          <dt>Synthesized by</dt><dd>Visualizer + Copywriter</dd>
          <dt>Requested by</dt><dd>Leader MKT · LuongTD</dd>
        </dl>
      </div>

      <div class="footer-section">
        <h4>Source Visual Reports</h4>
        <ul class="footer-sources">{source_list}
        </ul>

        <h4 style="margin-top: var(--space-lg);">Underlying Strategic Reports</h4>
        <ul class="footer-sources">{md_list}
        </ul>
      </div>
    </div>

    <div class="footer-tail">
      <span>Mazii — Language learning ecosystem</span>
      <span>Last consolidated 16/04/2026</span>
    </div>
  </footer>

  <script>
    // ====== Tab switching ======
    (function() {{
      const buttons = document.querySelectorAll('.tab-btn');
      const panels = document.querySelectorAll('.tab-panel');
      const summaryCards = document.querySelectorAll('[data-tab-peek]');

      function activate(slug) {{
        buttons.forEach(btn => {{
          const active = btn.dataset.tab === slug;
          btn.classList.toggle('active', active);
          btn.setAttribute('aria-selected', active ? 'true' : 'false');
        }});
        panels.forEach(panel => {{
          panel.classList.toggle('active', panel.dataset.panel === slug);
        }});
        summaryCards.forEach(card => {{
          card.classList.toggle('is-active', card.dataset.tabPeek === slug);
        }});
        // Lazy-load iframe on first activation (srcdoc is already set)
        const activePanel = document.querySelector(`.tab-panel[data-panel="${{slug}}"]`);
        if (activePanel) {{
          const frame = activePanel.querySelector('iframe');
          if (frame && frame.getAttribute('loading') === 'lazy') {{
            frame.setAttribute('loading', 'eager');
          }}
        }}
        // Scroll tab into view if needed
        const activeBtn = document.querySelector(`.tab-btn[data-tab="${{slug}}"]`);
        if (activeBtn && typeof activeBtn.scrollIntoView === 'function') {{
          activeBtn.scrollIntoView({{ behavior: 'smooth', block: 'nearest', inline: 'center' }});
        }}
      }}

      buttons.forEach(btn => {{
        btn.addEventListener('click', () => activate(btn.dataset.tab));
      }});

      summaryCards.forEach(card => {{
        card.addEventListener('click', () => {{
          const slug = card.dataset.tabPeek;
          activate(slug);
          // Scroll tab nav into view
          document.querySelector('.tab-nav-wrap').scrollIntoView({{ behavior: 'smooth', block: 'start' }});
        }});
      }});

      // Keyboard nav (← →)
      document.addEventListener('keydown', (e) => {{
        if (e.target.tagName === 'IFRAME') return;
        const slugs = Array.from(buttons).map(b => b.dataset.tab);
        const activeIdx = slugs.indexOf(document.querySelector('.tab-btn.active').dataset.tab);
        if (e.key === 'ArrowLeft' && activeIdx > 0) {{
          activate(slugs[activeIdx - 1]);
        }} else if (e.key === 'ArrowRight' && activeIdx < slugs.length - 1) {{
          activate(slugs[activeIdx + 1]);
        }}
      }});
    }})();

    // ====== Iframe auto-resize (same-origin srcdoc) ======
    (function() {{
      function resize(frame) {{
        try {{
          const doc = frame.contentDocument || frame.contentWindow.document;
          if (doc && doc.body) {{
            const h = Math.max(doc.body.scrollHeight, doc.documentElement.scrollHeight);
            if (h > 400) frame.style.height = (h + 40) + 'px';
          }}
        }} catch (e) {{ /* cross-origin — ignore */ }}
      }}

      document.querySelectorAll('iframe.market-frame').forEach(frame => {{
        frame.addEventListener('load', () => {{
          resize(frame);
          // Re-check after fonts + images settle
          setTimeout(() => resize(frame), 500);
          setTimeout(() => resize(frame), 1500);
        }});
      }});

      // Also resize on window resize (content may reflow)
      let resizeTimer;
      window.addEventListener('resize', () => {{
        clearTimeout(resizeTimer);
        resizeTimer = setTimeout(() => {{
          document.querySelectorAll('iframe.market-frame').forEach(resize);
        }}, 200);
      }});
    }})();

    // ====== Reveal on scroll ======
    (function() {{
      if (!('IntersectionObserver' in window)) {{
        document.querySelectorAll('.reveal, .reveal-stagger').forEach(el => el.classList.add('in-view'));
        return;
      }}
      const io = new IntersectionObserver((entries) => {{
        entries.forEach(entry => {{
          if (entry.isIntersecting) {{
            entry.target.classList.add('in-view');
            io.unobserve(entry.target);
          }}
        }});
      }}, {{ threshold: 0.12, rootMargin: '0px 0px -60px 0px' }});

      document.querySelectorAll('.reveal, .reveal-stagger').forEach(el => io.observe(el));
    }})();
  </script>
</body>
</html>
'''


if __name__ == '__main__':
    output = os.path.join(ROOT, 'Reports/Visual/global_visual_brand_20260416_5-markets-action-plan_2026-Q2.html')
    html = build_consolidated()
    with open(output, 'w', encoding='utf-8') as f:
        f.write(html)
    size_kb = os.path.getsize(output) // 1024
    print(f'Written: {output}')
    print(f'Size: {size_kb} KB')
