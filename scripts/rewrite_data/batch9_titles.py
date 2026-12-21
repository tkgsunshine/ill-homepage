"""第9弾の2本の題名と説明文を、検索された言葉に合わせて変える（2026-12-21）。

使い方: python3 scripts/rewrite_data/batch9_titles.py [--check]

変える場所: <title>、meta description、og:/twitter: の title と description、JSON-LD の headline と description、
h1、バナーの aria-label、コラム一覧（column/index.html）のカード、記事キュー（editorial_calendar.json）。
<title> の末尾は「 | Ill（イル）株式会社」にそろえる（og:title は「 | Ill inc. コラム」のまま）。
古い題名・説明文が見つからない記事は、すでに変更済みとみなす（何度実行しても同じ結果になる）。
"""
import html
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SUFFIX = " | Ill（イル）株式会社"

NEW = {
    "how-to-use-generative-ai-in-business.html": (
        "生成AIで業務効率化を進める｜すぐ使える活用例と、導入前に決める3つのルール",
        "生成AIで業務効率化を進める方法を、メール作成・要約・アイデア出し・校正・Excel関数の5つの活用例と、そのまま使える指示文で解説。部署別の使い方、導入前に決めておく3つのルール、自社専用のAIツールを作るときの費用の目安もまとめました。",
    ),
    "069-b2b-customer-portal-development.html": (
        "取引先がWebで注文できるB2B発注ポータルを作る｜必要な機能と費用の目安",
        "取引先がFAXや電話の代わりにWebで注文できる、B2B発注ポータルの作り方を解説。取引先ごとの価格や注文履歴など最初に入れる機能、既製のサービスとの比べ方、費用と期間の目安、作る前に決めておく5つのことをまとめました。",
    ),
}


def main():
    write = "--check" not in sys.argv
    idx_path = os.path.join(ROOT, "column", "index.html")
    idx = open(idx_path, encoding="utf-8").read()
    cal_path = os.path.join(ROOT, "scripts", "editorial_calendar.json")
    cal = json.load(open(cal_path, encoding="utf-8"))
    for fn, (title, desc) in NEW.items():
        path = os.path.join(ROOT, "column", fn)
        s = open(path, encoding="utf-8").read()
        old_title = html.unescape(re.search(r'<h1 class="article-title">(.*?)</h1>', s, re.S).group(1)).strip()
        old_desc = re.search(r'<meta name="description" content="([^"]*)">', s).group(1)
        if old_title == title and old_desc == desc:
            print("変更済み", fn)
            continue
        n_t, n_d = s.count(old_title), s.count(old_desc)
        s = s.replace(old_title, title).replace(old_desc, desc)
        s = re.sub(r"<title>.*?</title>", f"<title>{title}{SUFFIX}</title>", s, count=1, flags=re.S)
        slug = fn.removesuffix(".html")
        card = re.search(r'<article class="column-card[^"]*"[^>]*>\s*<a href="/column/' + re.escape(slug) + r'".*?</article>', idx, re.S)
        if not card:
            raise SystemExit(f"{fn}: 一覧のカードが見つかりません")
        c = card.group(0)
        c_new = c.replace(old_title, title).replace(old_desc, desc)
        idx = idx[:card.start()] + c_new + idx[card.end():]
        for e in cal:
            if e["filename"] == fn:
                e["title"] = title + SUFFIX
                e["headline"] = title
                e["description"] = desc
        for need in (f"<title>{title}{SUFFIX}</title>", f'<h1 class="article-title">{title}</h1>',
                     f'"headline": "{title}"', f'<meta name="description" content="{desc}">',
                     f'<meta property="og:title" content="{title} | Ill inc. コラム">',
                     f'<meta property="og:description" content="{desc}">'):
            if need not in s:
                raise SystemExit(f"{fn}: 反映されていない: {need[:40]}")
        if old_title in s or old_desc in s:
            raise SystemExit(f"{fn}: 古い題名か説明文が残っています")
        if f'column-card-title">{title}<' not in c_new or f'column-card-excerpt">{desc}<' not in c_new:
            raise SystemExit(f"{fn}: 一覧のカードが変わっていません")
        print(f"{fn}: 題名 {n_t}か所・説明文 {n_d}か所")
        if write:
            open(path, "w", encoding="utf-8").write(s)
    if write:
        open(idx_path, "w", encoding="utf-8").write(idx)
        open(cal_path, "w", encoding="utf-8").write(json.dumps(cal, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    main()
