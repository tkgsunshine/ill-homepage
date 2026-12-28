"""第10弾：題名の最適化（2026-12-28）。

使い方: python3 scripts/rewrite_data/batch10_titles.py [--check]

1. NEW の記事の題名（と、必要なら説明文）を、検索される言葉が先に来る形に変える。
   - 「〜できる。」のような文の題名（句点つき）11本: 検索語が先頭に来ず、何の記事か分かりにくかった。
     不動産の記事（008）は、不動産を狙わない方針（.agents/AGENTS.md 項目3）なので、句点を取るだけにする。
   - 019（Shopify）: 本文の書き直し（batch10.py）に合わせ、検索された「Shopify 構築費用」に合わせる。
   - そのほか、Search Console の検索語に合わせた分（ファイル内のコメント参照）。
2. コラムの <title> の末尾を「 | Ill（イル）株式会社」にそろえる（「 | Ill inc. コラム」「 | Ill inc.」が混在していた）。

変える場所: <title>、meta description、og:/twitter: の title と description、JSON-LD の headline と description、
h1、バナーの aria-label、コラム一覧（column/index.html）のカード、記事キュー（editorial_calendar.json）。
古い題名・説明文が見つからない記事は、すでに変更済みとみなす（何度実行しても同じ結果になる）。
"""
import glob
import html
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SUFFIX = " | Ill（イル）株式会社"

NEW = {
    # --- 句点で終わる文の題名 ---
    "008-real-estate-crm-custom-development.html": (
        "不動産業特有のフローに適合した独自CRM開発は成約率と業務効率を極限まで高める", None),
    "009-logistics-matching-system-cost.html": (
        "物流・配送マッチングシステムの開発費用｜運行効率を上げる機能と、低コストで作る方法", None),
    "010-matching-platform-mvp-cost.html": (
        "マッチングサイト・アプリのMVP開発費用｜最小限の機能に絞って低コストで検証する", None),
    "061-ai-agent-custom-workflow-automation.html": (
        "AIエージェントでバックオフィス業務を自動化する｜導入費用の相場と進め方", None),
    "062-local-llm-on-premise-security-cost.html": (
        "ローカルLLM（社内専用AI）の構築費用とメリット｜機密データを外に出さずにAIを使う", None),
    "064-multi-tenant-saas-architecture-mvp.html": (
        "マルチテナント設計とMVP開発費用｜B2B SaaSを立ち上げるときの勘所", None),
    "065-cloud-cost-reduction-serverless.html": (
        "サーバーレス移行でAWS・GCPの月額インフラ費用を下げる｜移行の設計と進め方", None),
    "066-non-it-dx-automation-tools-selection.html": (
        "業務自動化ツールの選び方｜非IT企業がDXで失敗しないための選定基準", None),
    "067-api-first-microservices-cost-advantage.html": (
        "APIファースト設計とは｜システムの拡張性を高め、開発コストを下げるメリット", None),
    "068-ai-ocr-document-pipeline-cost.html": (
        "AI-OCRで請求書・帳票をデータ化するシステムの開発費用｜LLMと組み合わせる方法", None),
    "070-agile-sprint-cost-control-method.html": (
        "アジャイル開発で予算オーバーを防ぐ｜納期通りに納品するスプリント管理の進め方", None),
    # --- 検索上位との差分で本文を書き直した記事（batch10.py） ---
    "019-smb-ec-site-development-shopify-cost.html": (
        "Shopify構築の費用相場｜月額料金・決済手数料・構築費の内訳と、規模別の目安",
        "Shopifyでネットショップを作る費用を、毎月の利用料・決済手数料・構築費に分けて解説。公式の料金プラン（2026年12月時点）、月商ごとの毎月の費用の計算例、構築費の内訳と規模別の目安、費用を抑えるコツ、自社開発との使い分けをまとめました。"),
    # --- Search Console（2026-09-27〜12-25 の90日）で、検索された言葉と題名がずれていた記事 ---
    # 「レガシーマイグレーション」系の語句で表示240回/28日・26位。題名に「マイグレーション」が先頭になかった。
    "legacy-system-modernization.html": (
        "レガシーマイグレーションとは？古いシステムの移行・刷新の進め方と、失敗しにくい5つの手順",
        "レガシーマイグレーション（古くなったシステムの移行・刷新）の意味と、放置したときに困ること、入れ替えの3つの方法、失敗しにくい5つの手順、費用の目安を解説。業務を止めずに少しずつ入れ替える進め方もまとめました。"),
    # 「新サービス開発」70回・43位、「サービス開発」10回・29位。題名は「新規サービス開発」だった。
    "new-service-success.html": (
        "新サービス開発の進め方｜成功する5つのコツと、失敗しないための実践ガイド", None),
    # 「アプリ開発 期間」18回・52位、「システム開発 トラブル 納期」11回・28位。題名に「アプリ開発」がなかった。
    "092-system-development-period-schedule-estimate.html": (
        "システム開発・アプリ開発の期間はどのくらい？規模別の目安と、納期の短縮・遅れを防ぐポイント", None),
    # 「システム 運用 引継ぎ 項目」42回・30位。題名に「運用」「引継ぎ項目」がなかった。
    "144-smb-system-manual-handover-documents.html": (
        "システム運用の引継ぎ項目｜納品時にそろえる説明書・引き継ぎ資料のチェックリスト", None),
    # 「mvp開発」「mvp 開発」は失敗パターンの記事（110）に出ていた。MVP開発そのものを説明する記事の題名を、言葉に合わせる。
    "mvp-development-startup-speed.html": (
        "MVP開発とは？数日〜数週間で出す進め方と費用の目安、失敗しない発注前チェックリスト",
        "MVP開発（必要最小限の機能だけで作る、試すための版）の意味と、早く出すと費用が抑えられる理由、MVPを決める3つの問い、数日〜数週間で出す進め方、出したあとに見ること、費用の目安を解説します。"),
    # 本文を書き直した（batch10.py）ので、説明文を本文に合わせる。題名は「システム開発会社の選び方」で始まる今のままにする。
    "084-system-development-company-selection-checklist.html": (
        "システム開発会社の選び方｜会社の種類・探し方・比較ポイント12項目と、避けたい会社のサイン",
        "システム開発会社の選び方を、会社の種類と向き不向き、探し方、比較ポイント12項目、依頼までの流れ、見積もりの比べ方、避けたい会社のサインで解説。新規事業のMVPと中小企業の業務システム、それぞれの選び方の違いもまとめました。"),
}

OLD_SUFFIXES = (" | Ill inc. コラム", " | Ill inc.")


def unify_suffix(write):
    """コラムの <title> の末尾をそろえる。og:title などは変えない。"""
    n = 0
    for path in sorted(glob.glob(os.path.join(ROOT, "column", "*.html"))):
        if path.endswith("index.html"):
            continue
        s = open(path, encoding="utf-8").read()
        m = re.search(r"<title>(.*?)</title>", s, re.S)
        t = m.group(1)
        for suf in OLD_SUFFIXES:
            if t.endswith(suf):
                s = s[:m.start(1)] + t[: -len(suf)] + SUFFIX + s[m.end(1):]
                n += 1
                if write:
                    open(path, "w", encoding="utf-8").write(s)
                break
    print(f"<title> の末尾をそろえた記事: {n}本")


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
        if desc is None:
            desc = old_desc
        if old_title == title and old_desc == desc:
            print("変更済み", fn)
            continue
        # <title> の題名が h1 と違う記事（古い記事に多い）は、その題名も置き換える
        old_core = html.unescape(re.search(r"<title>(.*?)</title>", s, re.S).group(1)).split(" | ")[0].strip()
        n_t, n_d = s.count(old_title), s.count(old_desc)
        s = s.replace(old_title, title).replace(old_desc, desc)
        if old_core != old_title and len(old_core) >= 10:
            s = s.replace(old_core, title)
        s = re.sub(r"<title>.*?</title>", f"<title>{title}{SUFFIX}</title>", s, count=1, flags=re.S)
        s = re.sub(r'(<meta (?:property="og:title"|name="twitter:title") content=")[^"]*(")', lambda m: f"{m.group(1)}{title} | Ill inc. コラム{m.group(2)}", s)
        s = re.sub(r'("@type": "BlogPosting",\s*"headline": ")[^"]*(")', lambda m: m.group(1) + title + m.group(2), s)
        slug = fn.removesuffix(".html")
        card = re.search(r'<article class="column-card[^"]*"[^>]*>\s*<a href="/column/' + re.escape(slug) + r'".*?</article>', idx, re.S)
        if not card:
            raise SystemExit(f"{fn}: 一覧のカードが見つかりません")
        c = card.group(0)
        c_new = c.replace(old_title, title).replace(old_desc, desc)
        if old_core != old_title and len(old_core) >= 10:
            c_new = c_new.replace(old_core, title)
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
        if old_title in s or (old_desc != desc and old_desc in s):
            raise SystemExit(f"{fn}: 古い題名か説明文が残っています")
        if f'column-card-title">{title}<' not in c_new or f'column-card-excerpt">{desc}<' not in c_new:
            raise SystemExit(f"{fn}: 一覧のカードが変わっていません")
        print(f"{fn}: 題名 {n_t}か所・説明文 {n_d}か所")
        if write:
            open(path, "w", encoding="utf-8").write(s)
    unify_suffix(write)
    if write:
        open(idx_path, "w", encoding="utf-8").write(idx)
        open(cal_path, "w", encoding="utf-8").write(json.dumps(cal, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    main()
