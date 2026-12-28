#!/usr/bin/env python3
"""ツール・統計データ・業種別ページ（tools/ data/ industries/）を生成する。

- 中身は scripts/resource_pages_content.py に、1ページずつ手で書いている（量産用のひな形ではない）。
- このスクリプトは、ヘッダー・フッター・構造化データなど共通部分をそろえるだけ。
- 何度実行しても同じ結果になる。中身を直したら、このスクリプトを実行して HTML を作り直す。

使い方: python3 scripts/build_resource_pages.py
"""
import html
import json
import os
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(SCRIPT_DIR)
sys.path.insert(0, SCRIPT_DIR)

from resource_pages_content import PAGES  # noqa: E402

BASE = "https://www.ill-inc.net"
CSS_VER = "66"
JS_VER = "66"

CHECK_SVG = ('<svg class="check-icon" width="16" height="16" viewBox="0 0 20 20" fill="currentColor">'
             '<path fill-rule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 '
             '7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clip-rule="evenodd"/></svg>')


def esc(s):
    return html.escape(s, quote=True)


def page_url(p):
    path = p["path"]
    if path.endswith("/index"):
        return f"{BASE}/{path[:-len('index')]}"
    return f"{BASE}/{path}"


def json_ld(p):
    url = page_url(p)
    crumbs = [{"name": "Home", "item": f"{BASE}/"}]
    for name, href in p.get("breadcrumbs", []):
        crumbs.append({"name": name, "item": f"{BASE}{href}"})
    crumbs.append({"name": p["h1"], "item": url})
    graph = []
    main = {
        "@type": p.get("schema_type", "Article"),
        "headline": p["h1"],
        "description": p["description"],
        "image": f"{BASE}/ogp.png?v=1",
        "datePublished": p["published"],
        "dateModified": p["modified"],
        "author": {"@type": "Organization", "name": "Ill inc. 編集部", "url": f"{BASE}/"},
        "publisher": {
            "@type": "Organization",
            "name": "Ill（イル）株式会社",
            "logo": {"@type": "ImageObject", "url": f"{BASE}/logo-icon.png"},
        },
        "mainEntityOfPage": {"@type": "WebPage", "@id": url},
    }
    if p.get("schema_type") == "WebApplication":
        main = {
            "@type": "WebApplication",
            "name": p["h1"],
            "description": p["description"],
            "url": url,
            "datePublished": p["published"],
            "dateModified": p["modified"],
            "applicationCategory": "BusinessApplication",
            "operatingSystem": "Web",
            "inLanguage": "ja",
            "isAccessibleForFree": True,
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "JPY"},
            "provider": {"@type": "Organization", "name": "Ill（イル）株式会社", "url": f"{BASE}/"},
        }
    graph.append(main)
    graph.append({
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": c["name"], "item": c["item"]}
            for i, c in enumerate(crumbs)
        ],
    })
    if p.get("faqs"):
        graph.append({
            "@type": "FAQPage",
            "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                for q, a in p["faqs"]
            ],
        })
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=2)


def toc(p):
    items = [f'              <li><a href="#{sid}">{esc(title)}</a></li>' for sid, title, _ in p["sections"]]
    if p.get("faqs"):
        items.append('              <li><a href="#section-faq">よくある質問</a></li>')
    return ("          <div class=\"toc-box\">\n            <div class=\"toc-title\">目次</div>\n"
            "            <ul class=\"toc-list\">\n" + "\n".join(items) + "\n            </ul>\n          </div>\n")


def body(p):
    out = []
    out.append(
        '          <div class="answer-box" style="background: var(--glass-bg); border: 1px solid var(--glass-border); '
        'border-left: 4px solid var(--color-cyan); border-radius: 1.2rem; padding: 2rem 2.4rem; margin-bottom: 3.2rem;">\n'
        f'            <p style="font-weight: 700; font-size: 1.6rem; margin: 0 0 0.8rem;">{esc(p.get("answer_label", "このページの要点"))}</p>\n'
        f'            <p style="margin: 0; line-height: 1.9;">{p["answer"]}</p>\n'
        '          </div>\n')
    if p.get("before_toc"):
        out.append(p["before_toc"] + "\n")
    if not p.get("no_toc"):
        out.append(toc(p))
    for sid, title, content in p["sections"]:
        out.append(f'\n          <h2 id="{sid}">{esc(title)}</h2>\n          {content}\n')
    if p.get("faqs"):
        out.append('\n          <h2 id="section-faq">よくある質問</h2>\n          <div class="faq-container">\n')
        for q, a in p["faqs"]:
            out.append(f'            <div class="faq-item">\n              <h3>{esc(q)}</h3>\n              <p>{esc(a)}</p>\n            </div>\n')
        out.append('          </div>\n')
    out.append(f"""
          <div class="article-bottom-cta">
            <div class="cta-badge">
              <span class="badge-dot"></span>無料相談・相見積もり歓迎
            </div>
            <h3 class="cta-title">{esc(p.get("cta_title", "新規開発・業務システムの無料相談"))}</h3>
            <p class="cta-desc">
              Claude Codeを使ったAI駆動開発と、ベトナムのオフショア開発チームで作ります。MVPは10万〜100万円・数日〜数週間から。要件により個別にお見積もりします。
            </p>
            <div class="cta-check-pills">
              <span class="cta-check-pill">{CHECK_SVG}作る範囲の整理から相談できます</span>
              <span class="cta-check-pill">{CHECK_SVG}他社見積もりの見方も相談できます</span>
            </div>
            <div class="cta-buttons">
              <a href="/#contact" class="btn btn-primary btn-cta-primary">
                無料で相談する <span class="arrow">→</span>
              </a>
            </div>
            <p class="cta-microcopy">
              <span>🔒</span> オンライン相談対応・無理な営業はいたしません
            </p>
          </div>
""")
    return "".join(out)


def sidebar(p):
    links = "".join(
        f'              <li class="related-item"><a href="{href}"><span class="related-item-title">{esc(t)}</span></a></li>\n'
        for t, href in p.get("sidebar_links", []))
    related = ""
    if links:
        related = (f'          <div class="sidebar-box glass-card">\n            <h3 class="sidebar-title">{esc(p.get("sidebar_title", "あわせて読みたい"))}</h3>\n'
                   f'            <ul class="related-list">\n{links}            </ul>\n          </div>\n\n')
    return f"""        <aside class="sidebar">
          <div class="sidebar-box glass-card author-profile">
            <div class="author-avatar">Ill</div>
            <h3 class="author-name">Ill inc. 編集部</h3>
            <p class="author-role">Ill（イル）株式会社 編集部</p>
            <p class="author-bio">
              Ill（イル）株式会社の編集部です。Claude Codeを使ったAI駆動開発と、ベトナムのオフショア開発チームを組み合わせ、新規開発（Web・iOS/Android）と業務システムの進め方・費用の考え方を発信しています。
              <a href="/#profile">会社概要を見る</a>
            </p>
          </div>

{related}          <div class="sidebar-box glass-card sidebar-cta">
            <h3 class="sidebar-title">開発費用の目安</h3>
            <ul class="sidebar-cta-points">
              <li class="sidebar-cta-point">{CHECK_SVG}<span>MVP：10万〜100万円（数日〜数週間）</span></li>
              <li class="sidebar-cta-point">{CHECK_SVG}<span>標準：100万〜300万円（目安・約1〜2ヶ月）</span></li>
              <li class="sidebar-cta-point">{CHECK_SVG}<span>大規模：要件により個別見積もり</span></li>
            </ul>
            <a href="/tools/development-cost-simulator" class="btn sidebar-cta-btn">
              費用シミュレーターで調べる <span class="arrow">→</span>
            </a>
            <span class="sidebar-cta-note">無料・登録なしで使えます</span>
          </div>
        </aside>
"""


def render(p):
    url = page_url(p)
    title = p["title"]
    desc = p["description"]
    crumbs = ['        <span class="breadcrumb-item"><a href="/">Home</a></span>']
    for name, href in p.get("breadcrumbs", []):
        crumbs.append('        <span class="breadcrumb-separator">&gt;</span>')
        crumbs.append(f'        <span class="breadcrumb-item"><a href="{href}">{esc(name)}</a></span>')
    crumbs.append('        <span class="breadcrumb-separator">&gt;</span>')
    crumbs.append(f'        <span class="breadcrumb-item">{esc(p.get("crumb", p["h1"]))}</span>')
    extra_head = p.get("extra_head", "")
    extra_body_end = p.get("extra_body_end", "")
    nav_active = p.get("nav_active", "")

    def nav(href, label, key):
        cls = "nav-link active" if key == nav_active else "nav-link"
        return f'          <li><a href="{href}" class="{cls}">{label}</a></li>'

    return f"""<!DOCTYPE html>
<html lang="ja">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(desc)}">
  <meta name="author" content="Ill inc. 編集部">
  <meta name="robots" content="index, follow">
  <link rel="canonical" href="{url}">

  <meta property="og:type" content="{p.get('og_type', 'article')}">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(desc)}">
  <meta property="og:url" content="{url}">
  <meta property="og:site_name" content="Ill inc.">
  <meta property="og:image" content="{BASE}/ogp.png?v=1">
  <meta property="og:image:width" content="1024">
  <meta property="og:image:height" content="576">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{esc(title)}">
  <meta name="twitter:description" content="{esc(desc)}">
  <meta name="twitter:image" content="{BASE}/ogp.png?v=1">

  <link rel="icon" type="image/svg+xml" href="/favicon.svg">
  <link rel="apple-touch-icon" href="/favicon.png">
  <link rel="shortcut icon" href="/favicon.ico">

  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="preload" as="style" href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700&family=Outfit:wght@400;500;600;700;800&display=swap" onload="this.onload=null;this.rel='stylesheet'">
  <noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700&family=Outfit:wght@400;500;600;700;800&display=swap"></noscript>
  <link rel="stylesheet" href="/style.css?v={CSS_VER}">
  <link rel="stylesheet" href="/resources.css?v=1">
{extra_head}
  <script type="application/ld+json">
{json_ld(p)}
  </script>
  <script type="speculationrules">
  {{
    "prerender": [
      {{
        "where": {{ "and": [ {{ "href_matches": "/*" }}, {{ "not": {{ "href_matches": "/*#*" }} }} ] }},
        "eagerness": "moderate"
      }}
    ]
  }}
  </script>
  <!-- Vercel Web Analytics（アクセス計測） -->
  <script>window.va = window.va || function () {{ (window.vaq = window.vaq || []).push(arguments); }};</script>
  <script defer src="/_vercel/insights/script.js"></script>
</head>
<body class="theme-light resource-page">

  <div class="secondary-orbs"></div>

  <!-- HEADER -->
  <header class="header" id="header">
    <div class="container">
      <a href="/" class="logo" id="logo">
        <div class="logo-icon">
          <svg width="40" height="30" viewBox="0 0 40 30" fill="none" xmlns="http://www.w3.org/2000/svg">
            <defs>
              <linearGradient id="logo-grad" x1="0" y1="0" x2="40" y2="30" gradientUnits="userSpaceOnUse">
                <stop stop-color="var(--color-pink)" />
                <stop offset="0.5" stop-color="var(--color-purple)" />
                <stop offset="1" stop-color="var(--color-cyan)" />
              </linearGradient>
            </defs>
            <rect x="4" y="2" width="6" height="26" rx="3" fill="url(#logo-grad)" />
            <rect x="17" y="2" width="6" height="26" rx="3" fill="url(#logo-grad)" />
            <rect x="30" y="2" width="6" height="26" rx="3" fill="url(#logo-grad)" />
          </svg>
        </div>
        <div class="logo-text">ILL<span>INC.</span></div>
      </a>

      <nav class="nav" id="nav-menu">
        <ul class="nav-list">
{nav("/#hero", "ホーム", "")}
{nav("/#concept", "理念", "")}
{nav("/#services", "事業紹介", "")}
{nav("/cases/", "事例", "cases")}
{nav("/#offshore", "グローバル開発", "")}
{nav("/column/", "コラム", "column")}
{nav("/#profile", "会社概要", "")}
        </ul>
        <a href="/#contact" class="btn btn-secondary">お問い合わせ</a>
      </nav>

      <button class="menu-toggle" id="menu-toggle" aria-label="メニューを開く">
        <span class="menu-toggle-lines"></span>
      </button>
    </div>
  </header>

  <section class="section" style="padding-top: 10rem;">
    <div class="container">

      <div class="breadcrumbs">
{chr(10).join(crumbs)}
      </div>

      <header class="article-header">
        <span class="article-category">{esc(p["category"])}</span>
        <h1 class="article-title">{esc(p["h1"])}</h1>
        <div class="article-meta-info">
          <div class="article-meta-item"><span>更新日: {p["modified"].replace("-", ".")}</span></div>
          <div class="article-meta-item"><span>著者: Ill inc. 編集部</span></div>
        </div>
      </header>

      <div class="article-layout">
        <main class="article-body">
{p.get("lead_html", "")}{body(p)}
        </main>

{sidebar(p)}      </div>

    </div>
  </section>

  <!-- FOOTER -->
  <footer class="footer">
    <div class="container">
      <div class="footer-top">
        <div class="footer-brand">
          <a href="/" class="logo footer-logo">
            <div class="logo-icon">
              <svg width="40" height="30" viewBox="0 0 40 30" fill="none" xmlns="http://www.w3.org/2000/svg">
                <rect x="4" y="2" width="6" height="26" rx="3" fill="url(#logo-grad)" />
                <rect x="17" y="2" width="6" height="26" rx="3" fill="url(#logo-grad)" />
                <rect x="30" y="2" width="6" height="26" rx="3" fill="url(#logo-grad)" />
              </svg>
            </div>
            <div class="logo-text">ILL<span>INC.</span></div>
          </a>
          <p class="footer-desc">
            システム開発、インフラ構築、DX支援から生成AI戦略まで。本質価値にフォーカスし、スピーディーかつミニマルな設計でお客様の変革を実現します。
          </p>
        </div>

        <div class="footer-links-grid">
          <div>
            <h4 class="footer-list-title">Corporate</h4>
            <ul class="footer-list">
              <li><a href="/#hero" class="footer-link">ホーム</a></li>
              <li><a href="/#services" class="footer-link">事業紹介</a></li>
              <li><a href="/cases/" class="footer-link">事例</a></li>
              <li><a href="/column/" class="footer-link">コラム</a></li>
              <li><a href="/#profile" class="footer-link">会社概要</a></li>
            </ul>
          </div>
          <div>
            <h4 class="footer-list-title">Resources</h4>
            <ul class="footer-list">
              <li><a href="/tools/development-cost-simulator" class="footer-link">開発費用シミュレーター</a></li>
              <li><a href="/data/system-development-statistics" class="footer-link">システム開発・AI活用の統計データ</a></li>
              <li><a href="/industries/" class="footer-link">業種別のシステム開発</a></li>
            </ul>
          </div>
        </div>
      </div>

      <div class="footer-bottom">
        <p class="copyright">&copy; 2026 Ill inc. All rights reserved.</p>
      </div>
    </div>
  </footer>

  <script defer src="/script.js?v={JS_VER}"></script>
{extra_body_end}
  <button class="theme-switch-btn" id="theme-switch" aria-label="テーマ切り替え">
    <svg class="moon-icon" viewBox="0 0 24 24">
      <path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"></path>
    </svg>
    <svg class="sun-icon" viewBox="0 0 24 24">
      <circle cx="12" cy="12" r="5"></circle>
      <line x1="12" y1="1" x2="12" y2="3"></line>
      <line x1="12" y1="21" x2="12" y2="23"></line>
      <line x1="4.22" y1="4.22" x2="5.64" y2="5.64"></line>
      <line x1="18.36" y1="18.36" x2="19.78" y2="19.78"></line>
      <line x1="1" y1="12" x2="3" y2="12"></line>
      <line x1="21" y1="12" x2="23" y2="12"></line>
      <line x1="4.22" y1="19.78" x2="5.64" y2="18.36"></line>
      <line x1="18.36" y1="5.64" x2="19.78" y2="4.22"></line>
    </svg>
  </button>

</body>
</html>
"""


def main():
    for p in PAGES:
        out = os.path.join(ROOT, p["path"] + ".html")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(render(p))
        print("wrote", os.path.relpath(out, ROOT))


if __name__ == "__main__":
    main()
