"""tools/ data/ industries/ の各ページの中身（手書き）。

書き方のルール（.agents/AGENTS.md）:
- Ill（イル）株式会社の価格は「MVP 10万〜100万円（数日〜数週間）／標準 100万〜300万円（目安・約1〜2ヶ月）／大規模 個別見積もり」だけを使う。
- 実績は cases/ に書いてある事実だけを使い、数字を足さない。
- 統計は、出典（公的機関などの公表資料）を確認できたものだけを、出典と一緒に書く。
- 不動産業界のページは作らない。
- 地域別のページは作らない（実際に拠点や実績がある地域しか書けないため。2026-12-28 判断）。
"""

TODAY = "2026-12-28"

# ---------------------------------------------------------------------------
# 1. 開発費用シミュレーター
# ---------------------------------------------------------------------------

SIMULATOR_FORM = """          <div class="sim" id="cost-sim">
            <form class="sim-form" id="sim-form" novalidate>
              <fieldset class="sim-q">
                <legend><span class="sim-num">1</span>何を作りますか？</legend>
                <label class="sim-opt"><input type="radio" name="kind" value="web" checked><span>Webアプリ（ブラウザで使うサービス）</span></label>
                <label class="sim-opt"><input type="radio" name="kind" value="app"><span>スマホアプリ（iPhone・Androidの両方）</span></label>
                <label class="sim-opt"><input type="radio" name="kind" value="both"><span>Webとスマホアプリの両方</span></label>
                <label class="sim-opt"><input type="radio" name="kind" value="internal"><span>社内で使う業務システム</span></label>
              </fieldset>

              <fieldset class="sim-q">
                <legend><span class="sim-num">2</span>最初の目的は？</legend>
                <label class="sim-opt"><input type="radio" name="goal" value="mvp" checked><span>まず小さく作って、需要を確かめたい</span></label>
                <label class="sim-opt"><input type="radio" name="goal" value="full"><span>最初から本格的に運用したい</span></label>
              </fieldset>

              <fieldset class="sim-q">
                <legend><span class="sim-num">3</span>画面の数は、だいたいいくつですか？</legend>
                <p class="sim-hint">ログイン、一覧、詳細、入力など、1ページを1つと数えます。管理用の画面も含みます。</p>
                <label class="sim-opt"><input type="radio" name="screens" value="0" checked><span>5画面まで</span></label>
                <label class="sim-opt"><input type="radio" name="screens" value="2"><span>6〜15画面</span></label>
                <label class="sim-opt"><input type="radio" name="screens" value="5"><span>16〜30画面</span></label>
                <label class="sim-opt"><input type="radio" name="screens" value="9"><span>31画面以上</span></label>
                <label class="sim-opt"><input type="radio" name="screens" value="2" data-unknown="1"><span>まだ分からない</span></label>
              </fieldset>

              <fieldset class="sim-q">
                <legend><span class="sim-num">4</span>必要な機能を選んでください（いくつでも）</legend>
                <div class="sim-grid">
                  <label class="sim-opt"><input type="checkbox" name="feat" value="login" data-pt="1" data-core="1"><span>ログイン・会員登録</span></label>
                  <label class="sim-opt"><input type="checkbox" name="feat" value="admin" data-pt="1" data-core="1"><span>運営者用の管理画面</span></label>
                  <label class="sim-opt"><input type="checkbox" name="feat" value="pay" data-pt="2"><span>決済（カード払い・月額課金）</span></label>
                  <label class="sim-opt"><input type="checkbox" name="feat" value="booking" data-pt="2"><span>予約・カレンダー</span></label>
                  <label class="sim-opt"><input type="checkbox" name="feat" value="chat" data-pt="2"><span>チャット・メッセージ</span></label>
                  <label class="sim-opt"><input type="checkbox" name="feat" value="notify" data-pt="1"><span>通知（メール・プッシュ通知）</span></label>
                  <label class="sim-opt"><input type="checkbox" name="feat" value="map" data-pt="1"><span>地図・位置情報</span></label>
                  <label class="sim-opt"><input type="checkbox" name="feat" value="upload" data-pt="1"><span>写真・動画のアップロード</span></label>
                  <label class="sim-opt"><input type="checkbox" name="feat" value="ai" data-pt="2"><span>AI機能（文章の作成・要約・回答など）</span></label>
                  <label class="sim-opt"><input type="checkbox" name="feat" value="integration" data-pt="2"><span>ほかのサービス・社内システムとの連携</span></label>
                  <label class="sim-opt"><input type="checkbox" name="feat" value="i18n" data-pt="1"><span>多言語対応</span></label>
                  <label class="sim-opt"><input type="checkbox" name="feat" value="report" data-pt="1"><span>集計・グラフ・帳票の出力</span></label>
                </div>
              </fieldset>

              <fieldset class="sim-q">
                <legend><span class="sim-num">5</span>使う人の種類は？</legend>
                <p class="sim-hint">「お客様」と「運営者」なら2種類です。役割ごとに見える画面が変わるほど、作る量が増えます。</p>
                <label class="sim-opt"><input type="radio" name="roles" value="0" checked><span>1種類</span></label>
                <label class="sim-opt"><input type="radio" name="roles" value="1"><span>2種類（例：お客様と運営者）</span></label>
                <label class="sim-opt"><input type="radio" name="roles" value="3"><span>3種類以上（例：利用者・店舗・運営者）</span></label>
              </fieldset>

              <fieldset class="sim-q">
                <legend><span class="sim-num">6</span>そのほか、当てはまるもの（いくつでも）</legend>
                <label class="sim-opt"><input type="checkbox" name="extra" value="design" data-pt="1"><span>デザインを一から作りたい（既製の部品は使わない）</span></label>
                <label class="sim-opt"><input type="checkbox" name="extra" value="migration" data-pt="2"><span>今あるシステムやExcelからデータを移したい</span></label>
                <label class="sim-opt"><input type="checkbox" name="extra" value="strict" data-pt="3"><span>医療・金融など、業界の厳しい安全基準を守る必要がある</span></label>
              </fieldset>

              <button type="submit" class="btn btn-primary sim-submit">結果を見る</button>
            </form>

            <div class="sim-result" id="sim-result" hidden aria-live="polite">
              <p class="sim-result-label">あなたの計画の規模の目安</p>
              <p class="sim-band" id="sim-band"></p>
              <p class="sim-price" id="sim-price"></p>
              <div class="sim-meter" aria-hidden="true"><span id="sim-meter-bar"></span></div>
              <div class="sim-block">
                <h3>規模を大きくしている要素</h3>
                <ul id="sim-factors"></ul>
              </div>
              <div class="sim-block" id="sim-cut-wrap">
                <h3>MVPに近づけるなら、後回しにできるもの</h3>
                <ul id="sim-cut"></ul>
              </div>
              <p class="sim-note">結果は、Ill（イル）株式会社の価格帯に当てはめた目安です。実際の金額は、内容を伺ってから個別にお見積もりします。選んだ内容は、このブラウザの外には送信していません。</p>
              <div class="sim-actions">
                <button type="button" class="btn btn-primary" id="sim-consult">この内容で相談する</button>
                <button type="button" class="btn btn-secondary" id="sim-copy">内容をコピーする</button>
              </div>
              <p class="sim-copied" id="sim-copied" hidden>コピーしました。見積もりの依頼メールに貼り付けて使えます。</p>
            </div>
          </div>
"""

SIMULATOR = {
    "path": "tools/development-cost-simulator",
    "title": "アプリ・システム開発費用シミュレーター｜画面と機能を選ぶだけで規模の目安がわかる（無料）",
    "h1": "アプリ・システム開発費用シミュレーター",
    "crumb": "開発費用シミュレーター",
    "category": "無料ツール",
    "description": "作りたいアプリやシステムの画面数・機能・使う人の種類を選ぶだけで、開発の規模と費用の目安（MVP・標準・大規模）がわかる無料のシミュレーターです。登録不要。後回しにできる機能も表示します。",
    "schema_type": "WebApplication",
    "og_type": "website",
    "published": TODAY,
    "modified": TODAY,
    "answer_label": "このツールでわかること",
    "answer": "6つの質問に答えると、作りたいものが「MVP（10万〜100万円・数日〜数週間）」「標準（100万〜300万円・目安・約1〜2ヶ月）」「大規模（個別見積もり）」のどれに近いかがわかります。規模を大きくしている機能と、最初は後回しにできる機能も表示します。登録は不要で、入力した内容は送信されません。",
    "before_toc": SIMULATOR_FORM,
    "extra_body_end": '  <script defer src="/tools/cost-simulator.js?v=1"></script>',
    "cta_title": "結果をもとに、作る範囲を一緒に決めませんか",
    "sections": [
        ("sec-1", "1. このシミュレーターの考え方", """<p>開発費は、<strong>何を、いくつ作るか</strong>でほぼ決まります。このツールは、次の4つを数えて点数にし、規模の目安を出します。</p>
          <div class="article-table-wrapper"><table class="article-table"><thead><tr><th>数えるもの</th><th>理由</th></tr></thead><tbody>
          <tr><td><strong>画面の数</strong></td><td>画面ごとに、見た目と動きを作る作業が発生します。</td></tr>
          <tr><td><strong>機能の種類</strong></td><td>決済・予約・チャット・AIなどは、画面の裏の仕組みが大きくなります。</td></tr>
          <tr><td><strong>使う人の種類</strong></td><td>役割ごとに、見せる情報と操作できることを分ける必要があります。</td></tr>
          <tr><td><strong>作り方の条件</strong></td><td>スマホアプリの両OS対応、データ移行、業界の安全基準は、確認とテストの量を増やします。</td></tr>
          </tbody></table></div>
          <p>数え方の詳しい手順は、<a href="/column/145-estimate-development-cost-by-screens-and-features">画面の数と機能の数を数えて、開発費の見当をつける方法</a>で解説しています。</p>"""),
        ("sec-2", "2. 結果の3つの規模と、価格帯", """<div class="article-table-wrapper"><table class="article-table"><thead><tr><th>規模</th><th>よくある内容</th><th>Ill（イル）株式会社の価格帯</th></tr></thead><tbody>
          <tr><td><strong>MVP（小さく試す版）</strong></td><td>1つの悩みに絞った、5〜10画面ほどのサービス。ログインと簡単な管理画面まで。</td><td>10万〜100万円・数日〜数週間</td></tr>
          <tr><td><strong>標準</strong></td><td>決済や予約などの仕組みがあり、お客様と運営者で画面が分かれる。</td><td>100万〜300万円（目安・約1〜2ヶ月）</td></tr>
          <tr><td><strong>大規模</strong></td><td>多くの画面、複数の役割、社内システムとの連携、業界の厳しい基準がある。</td><td>要件により個別見積もり</td></tr>
          </tbody></table></div>
          <p>同じ画面数でも、中の処理が複雑だと費用は上がります。<strong>結果は「どの価格帯の話になりそうか」をつかむための目安</strong>として使ってください。</p>"""),
        ("sec-3", "3. 結果が「標準」「大規模」だったときの考え方", """<p>結果が大きく出ても、すぐに予算を増やす必要はありません。新しい事業なら、<strong>最初に確かめたいことに必要な機能だけ</strong>を残すと、MVPに収まることがよくあります。</p>
          <ul>
          <li><strong>決済</strong>：最初は請求書払いや、既製の決済ページへのリンクで代わりにできることがあります。</li>
          <li><strong>チャット</strong>：最初はメールやLINEの公式アカウントでやり取りし、利用が増えてから作ります。</li>
          <li><strong>多言語</strong>：最初の市場を1つに決め、反応を見てから広げます。</li>
          <li><strong>管理画面</strong>：最初は表計算ソフトで管理し、作業が増えてから画面にします。</li>
          </ul>
          <p>後回しにする考え方は、<a href="/column/133-mvp-not-to-do-list-scope-control">MVPの「やらないことリスト」</a>と<a href="/column/109-mvp-use-existing-services-auth-payment">MVP開発で自作しない方がよい機能</a>で詳しく書いています。</p>
          <p>社内の業務システムで結果が大きく出たときは、<strong>いちばん時間がかかっている作業から1つずつ</strong>システムにする進め方があります（<a href="/column/128-smb-systemization-priority-where-to-start">業務システム化の優先順位</a>）。</p>"""),
        ("sec-4", "4. 見積もりを依頼するときの使い方", """<p>結果の画面で「内容をコピーする」を押すと、選んだ内容が文章になります。開発会社への最初の依頼メールに貼り付けると、<strong>何を作りたいかが伝わりやすくなり</strong>、見積もりの比較もしやすくなります。</p>
          <p>複数の会社に頼むときは、同じ内容を渡して比べましょう（<a href="/column/151-multiple-quotes-compare-same-conditions">相見積もりは条件をそろえて比べる</a>）。依頼メールの書き方は<a href="/column/118-first-request-email-to-dev-company-for-individuals">開発会社への最初の依頼メールの書き方</a>にまとめています。</p>"""),
        ("sec-5", "5. 費用に入らないもの（あとからかかるお金）", """<p>このツールの結果は、<strong>作る費用</strong>の目安です。公開したあとには、次のような費用が毎月かかります。</p>
          <ul>
          <li>サーバー・データベースなどの利用料</li>
          <li>AI機能の利用料（使った回数に応じて増えます。<a href="/column/163-ai-feature-monthly-usage-cost-estimate">AI機能の毎月の利用料の見積もり方</a>）</li>
          <li>アプリストアの登録料、決済サービスの手数料</li>
          <li>不具合の修正やOSの更新への対応（<a href="/column/085-app-maintenance-operation-cost-annual">アプリの保守・運用費用</a>）</li>
          </ul>
          <p>Ill（イル）株式会社には、月額数万円からの継続保守プランがあります（条件は個別にご案内します）。</p>"""),
    ],
    "faqs": [
        ("シミュレーターの結果は、そのまま見積もり金額になりますか？", "なりません。結果は、Ill（イル）株式会社の価格帯に当てはめた目安です。同じ画面数でも中の処理によって費用は変わるため、実際の金額は内容を伺ってから個別にお見積もりします。"),
        ("入力した内容は、どこかに送信されますか？", "送信されません。計算はすべてお使いのブラウザの中で行います。「この内容で相談する」を押したときだけ、選んだ内容を問い合わせフォームの本文に入れます。送るかどうかは、フォームで確認してから決められます。"),
        ("画面の数が分からないときは、どうすればよいですか？", "「まだ分からない」を選ぶと、6〜15画面として計算します。お客様が最初に使う場面を、朝から順に書き出すと、必要な画面が見えてきます。"),
        ("結果が大規模になりました。小さく始めることはできますか？", "できます。最初に確かめたいことに必要な機能だけを残せば、MVPとして始められることがよくあります。結果の画面に、後回しにしやすい機能を表示しています。"),
    ],
    "sidebar_title": "費用を考えるときに役立つ記事",
    "sidebar_links": [
        ("画面の数と機能の数を数えて、開発費の見当をつける方法", "/column/145-estimate-development-cost-by-screens-and-features"),
        ("MVP開発は10万〜100万円で何が作れる？", "/column/095-mvp-development-cost-10-to-100man-what-you-can-build"),
        ("アプリ開発の費用相場を規模別に解説", "/column/081-app-development-cost-ios-android-market-price"),
        ("業務システム・Webシステムの開発費用相場", "/column/083-web-system-development-cost-market-price"),
        ("システム開発費用を抑える方法", "/column/how-to-reduce-system-development-cost"),
    ],
}

# ---------------------------------------------------------------------------
# 2. 統計データ
# ---------------------------------------------------------------------------

def src(text, url):
    return f'<p class="stat-source">出典：<a href="{url}" target="_blank" rel="noopener">{text}</a></p>'


STATS = {
    "path": "data/system-development-statistics",
    "title": "システム開発・DX・生成AI活用の統計データまとめ【2026年版】IT人材不足・AI導入率・開発の工期",
    "h1": "システム開発・DX・生成AI活用の統計データまとめ【2026年版】",
    "crumb": "システム開発・AI活用の統計データ",
    "category": "統計データ",
    "description": "IT人材の不足見込み、日本企業のDXの成果、AI・生成AIの導入率、システム開発の工期と遅れの割合を、経済産業省・IPA・総務省・JUASの公表資料からまとめました。出典つきで、新規事業や社内のシステム化を考えるときの判断材料に使えます。",
    "published": TODAY,
    "modified": TODAY,
    "answer_label": "このページの要点",
    "answer": "IT人材は2030年に約16万〜79万人不足する見込みで（経済産業省の試算）、DX推進人材が足りない企業は8割を超えます（IPA）。生成AIは日本企業の68.9%が活用する方針を持つ一方、従業員101人以下の企業のAI導入率は16.6%にとどまります。開発の工期は規模の3乗根に比例し、約半数のプロジェクトが標準の工期を超えています（JUAS）。",
    "before_toc": '          <p class="stat-lead">このページの数字は、すべて公的機関・業界団体が公表している資料から引用しています。各項目の下に出典を載せています。数字は資料の公表時点のもので、<strong>2026年12月28日に出典を確認</strong>しました。引用・転載するときは、このページではなく元の資料を出典として示してください。</p>',
    "sections": [
        ("sec-1", "1. IT人材の不足：2030年に最大約79万人", """<div class="stat-cards">
            <div class="stat-card"><span class="stat-num">約16.4万人</span><span class="stat-cap">IT需要の伸びが低い場合</span></div>
            <div class="stat-card"><span class="stat-num">約44.9万人</span><span class="stat-cap">中くらいの場合</span></div>
            <div class="stat-card"><span class="stat-num">約78.7万人</span><span class="stat-cap">高い場合</span></div>
          </div>
          <p>経済産業省の調査では、2030年のIT人材の不足（需要と供給の差）を、IT需要の伸び方ごとに試算しています。上の数字は、働く人1人あたりの生産性が年0.7%上がると仮定した場合です。</p>
          <p><strong>事業にとっての意味：</strong>エンジニアを自社で採用するのは、今後さらに難しくなる見込みです。採用と外注の比べ方は<a href="/column/012-hiring-vs-outsourcing-cost-comparison">エンジニア採用と開発外注のコスト比較</a>で解説しています。</p>
          """ + src("経済産業省「IT人材需給に関する調査 調査報告書」（2019年3月、みずほ情報総研株式会社）", "https://www.meti.go.jp/policy/it_policy/jinzai/houkokusyo.pdf")),
        ("sec-2", "2. DXの成果と人材：日本は「人材不足」が8割超", """<h3 id="sec-2-1">2-1. 日本・米国・ドイツの比較（IPA「DX動向2025」）</h3>
          <div class="article-table-wrapper"><table class="article-table"><thead><tr><th>項目</th><th>日本</th><th>米国・ドイツ</th></tr></thead><tbody>
          <tr><td>DXの「成果が出ている」</td><td>6割弱</td><td>8割超</td></tr>
          <tr><td>成果を「わからない」と答えた割合</td><td>26.2%</td><td>5〜6%</td></tr>
          <tr><td>成果を測る指標を設定している</td><td>3割以下</td><td>8割以上</td></tr>
          <tr><td>DXを進める人材が不足</td><td>8割超</td><td>米国は約7割、ドイツは約5割が「不足していない」側</td></tr>
          </tbody></table></div>
          <p>調査対象は日本1,535社、米国509社、ドイツ537社（2025年2〜3月）です。</p>
          """ + src("独立行政法人情報処理推進機構（IPA）「DX動向2025」プレスリリース（2025年6月26日）", "https://www.ipa.go.jp/pressrelease/2025/press20250626.html") + """
          <h3 id="sec-2-2">2-2. 最新の国内調査（IPA、2026年7月公表）</h3>
          <p>国内1,799社を対象にした調査（2026年4〜6月）では、DXに取り組む企業は8割近く、「成果が出ている」は6割でした。DXを進める人材の「量」が「やや不足」「大幅に不足」と答えた企業は<strong>85.5%</strong>で、前の年度とほぼ同じ水準です。</p>
          """ + src("IPA「国内企業のDX動向・AI活用動向のポイントを公開」プレスリリース資料（2026年7月16日）", "https://www.ipa.go.jp/pressrelease/2026/rcu1hd0000016yh4-att/press20260716.pdf") + """
          <p><strong>事業にとっての意味：</strong>成果が「わからない」企業が多いのは、導入前に<strong>何で効果を測るか</strong>を決めていないためと考えられます。測り方は<a href="/column/157-measure-effect-of-systemization-time-mistakes">システム化の効果を「時間・ミス・手間」で測る</a>で紹介しています。</p>"""),
        ("sec-3", "3. AIの導入：大企業は8割近く、従業員101人以下は16.6%", """<div class="article-table-wrapper"><table class="article-table"><thead><tr><th>項目</th><th>数字</th></tr></thead><tbody>
          <tr><td>AIの導入率（従業員1,001人以上）</td><td>8割近く</td></tr>
          <tr><td>AIの導入率（従業員101人以下）</td><td>16.6%</td></tr>
          <tr><td>導入の効果が「期待以上」「期待どおり」</td><td>31.8%</td></tr>
          <tr><td>「一定の効果はあった」</td><td>50.6%</td></tr>
          </tbody></table></div>
          <h3 id="sec-3-1">3-1. AIを何に使っているか</h3>
          <div class="article-table-wrapper"><table class="article-table"><thead><tr><th>使い道</th><th>割合</th></tr></thead><tbody>
          <tr><td>文書・音声の要約・翻訳・校正</td><td>82.5%</td></tr>
          <tr><td>文書・レポートの作成</td><td>80.5%</td></tr>
          <tr><td>情報の検索・収集・分析</td><td>77.0%</td></tr>
          <tr><td>自社の製品・サービスの高度化</td><td>10.9%</td></tr>
          <tr><td>生産・物流・サービス提供の計画支援</td><td>6.0%</td></tr>
          </tbody></table></div>
          <h3 id="sec-3-2">3-2. AIで得られた効果</h3>
          <p>「業務の効率化・迅速化」が<strong>91.6%</strong>と最も多く、「売上や利益の向上」は<strong>3.9%</strong>でした。今のAI活用は、社内の作業を速くする使い方が中心です。</p>
          """ + src("IPA「国内企業のDX動向・AI活用動向のポイントを公開」プレスリリース資料（2026年7月16日）", "https://www.ipa.go.jp/pressrelease/2026/rcu1hd0000016yh4-att/press20260716.pdf") + """
          <p><strong>事業にとっての意味：</strong>小さな会社ほど、AIはまだ使われていません。裏を返せば、<strong>議事録・問い合わせの返信・社内の質問対応</strong>など、効果が出やすい作業から始める余地が大きいということです（<a href="/column/how-to-use-generative-ai-in-business">生成AIで業務効率化を進める</a>）。</p>"""),
        ("sec-4", "4. 生成AI：日本企業の68.9%が活用する方針", """<div class="stat-cards">
            <div class="stat-card"><span class="stat-num">68.9%</span><span class="stat-cap">生成AIを活用する方針がある（2025年度）</span></div>
            <div class="stat-card"><span class="stat-num">49.7%</span><span class="stat-cap">同じ質問の前年度（2024年度）</span></div>
            <div class="stat-card"><span class="stat-num">86.4%</span><span class="stat-cap">いずれかの業務で生成AIを使っている</span></div>
          </div>
          <h3 id="sec-4-1">4-1. 会社の規模による差</h3>
          <p>活用する方針がある企業は、<strong>大企業で74.0%、中小企業で58.1%</strong>でした。どちらも前年度より増え、増え方は中小企業のほうが大きくなっています。ただし、米国・ドイツ・中国と比べると、日本はまだ低い水準です。</p>
          <h3 id="sec-4-2">4-2. よく使われている業務</h3>
          <p>議事録・メールの作成補助が約7割で最も多く、営業・販売が約6割、社内のヘルプデスクが約5割と続きます。議事録・メールの作成補助は、効果を感じている割合も約7割と高くなっています。</p>
          <p>※「86.4%」は、生成AIの活用方針について「わからない」と答えた企業を除いた割合です。</p>
          """ + src("総務省「令和8年版 情報通信白書」生成AIの活用方針等", "https://www.soumu.go.jp/johotsusintokei/whitepaper/ja/r08/html/nd121110.html") + src("総務省「令和8年版 情報通信白書」生成AIの業務利用状況", "https://www.soumu.go.jp/johotsusintokei/whitepaper/ja/r08/html/nd121130.html") + """
          <p><strong>事業にとっての意味：</strong>生成AIを自社のサービスに組み込むなら、費用は「作る費用」と「毎月の利用料」に分けて考えます（<a href="/column/087-generative-ai-app-development-cost-guide">AIアプリの開発費用と相場</a>）。</p>"""),
        ("sec-5", "5. 開発の工期と遅れ：約半数が標準の工期を超える", """<h3 id="sec-5-1">5-1. 工期は「工数の3乗根」に比例する</h3>
          <p>日本情報システム・ユーザー協会（JUAS）の調査では、システム開発の工期（月）と工数（人月）の間に、次の関係があると報告されています。</p>
          <p class="stat-formula">工期（月）＝ 3.23 × 工数（人月）の3乗根</p>
          <p>たとえば工数が125人月なら、3乗根は5なので、標準の工期は約16か月です。工数が8倍になっても、工期は2倍にしかなりません。<strong>人を増やしても、工期は思ったほど縮まらない</strong>ということです。</p>
          <h3 id="sec-5-2">5-2. 遅れの割合</h3>
          <div class="article-table-wrapper"><table class="article-table"><thead><tr><th>項目</th><th>数字</th></tr></thead><tbody>
          <tr><td>標準の工期を超えたプロジェクト</td><td>232件中114件（49%）</td></tr>
          <tr><td>うち50人月未満の小さなプロジェクト</td><td>56%が超過</td></tr>
          <tr><td>実際の工期 ÷ 標準の工期（平均）</td><td>約1.08倍</td></tr>
          <tr><td>納期を優先したプロジェクトのうち、計画どおりか早く終わった割合</td><td>74.5%</td></tr>
          </tbody></table></div>
          <h3 id="sec-5-3">5-3. 費用と工数の関係</h3>
          <p>同じ調査では、総費用はおおむね工数に比例し（総費用 ≒ 127.14万円 × 工数）、1人月あたりの平均はスクラッチ開発で96万円、パッケージを使う開発で144万円でした。これは<strong>大企業を含む、企業のシステム開発プロジェクトの平均</strong>で、Ill（イル）株式会社の価格ではありません。</p>
          """ + src("一般社団法人日本情報システム・ユーザー協会（JUAS）「ソフトウェア・メトリクス調査2025」（2025年4月）", "https://juas.or.jp/cms/media/2025/03/25swm.pdf") + """
          <p><strong>事業にとっての意味：</strong>小さなプロジェクトほど遅れやすいのは、途中の追加・変更や、確認待ちが工期に響きやすいためと考えられます。発注者が<strong>早く確認し、早く決める</strong>ことが、工期を守るいちばんの近道です（<a href="/column/185-client-quick-decisions-shorten-ai-development">AI駆動開発で納期を短縮するには</a>、<a href="/column/092-system-development-period-schedule-estimate">システム開発の期間の目安</a>）。</p>"""),
        ("sec-6", "6. このページの数字の使い方", """<ul>
          <li>数字は、それぞれの資料の調査時期・対象のものです。比べるときは、調査の年と対象（会社の規模・国）をそろえてください。</li>
          <li>社内の資料や記事に引用するときは、このページではなく、各項目の下にある<strong>元の資料</strong>を出典として示してください。</li>
          <li>新しい資料が公表されたら、このページを更新します。最終確認日は上の「更新日」です。</li>
          </ul>
          <p>自社の計画の規模を知りたいときは、<a href="/tools/development-cost-simulator">開発費用シミュレーター</a>で、画面と機能を選ぶだけで目安がわかります。</p>"""),
    ],
    "faqs": [
        ("IT人材は、2030年にどれくらい不足しますか？", "経済産業省の2019年の試算では、IT需要の伸びが低い場合で約16.4万人、中くらいで約44.9万人、高い場合で約78.7万人の不足とされています（生産性が年0.7%上がる仮定）。"),
        ("中小企業のAI導入率は、どれくらいですか？", "IPAの2026年7月公表の調査では、従業員101人以下の企業のAI導入率は16.6%で、従業員1,001人以上の企業（8割近く）と大きな差があります。"),
        ("システム開発の工期の目安は、どう計算しますか？", "JUASの調査では、工期（月）は「3.23 × 工数（人月）の3乗根」で近似できると報告されています。ただし、これは大企業を含む平均で、小さなサービスをAI駆動開発で作る場合は、より短くなることがあります。"),
    ],
    "sidebar_title": "数字とあわせて読みたい記事",
    "sidebar_links": [
        ("エンジニア採用と開発外注のコスト比較", "/column/012-hiring-vs-outsourcing-cost-comparison"),
        ("生成AIで業務効率化を進める", "/column/how-to-use-generative-ai-in-business"),
        ("システム開発の期間はどのくらい？", "/column/092-system-development-period-schedule-estimate"),
        ("AI駆動開発とは？Claude Codeで開発期間と費用を抑える仕組み", "/column/096-ai-driven-development-claude-code-explained"),
    ],
}

# ---------------------------------------------------------------------------
# 3. 業種別ページ（実績がある業種だけ。1ページずつ中身を書く）
# ---------------------------------------------------------------------------

def case_list(items):
    """items: (slug, 名前, 作ったもの) のリスト。cases/ の記載から書く。"""
    lis = "".join(
        f'<li><a href="/cases/{slug}"><strong>{name}</strong></a>：{what}</li>' for slug, name, what in items)
    return f'<ul class="industry-cases">{lis}</ul>'


INDUSTRY_STAFFING = {
    "path": "industries/staffing-recruitment",
    "title": "人材派遣・人材紹介・求人サイトのシステム開発｜派遣管理・CRM・マッチングの作り方と費用の目安",
    "h1": "人材派遣・人材紹介・求人サービスのシステム開発",
    "crumb": "人材・採用",
    "category": "業種別のシステム開発",
    "breadcrumbs": [("業種別のシステム開発", "/industries/")],
    "nav_active": "cases",
    "description": "人材派遣・人材紹介会社の管理システム、求人サイト、スポットワークのマッチングアプリを作るときの要点を、Ill（イル）株式会社の開発事例5件をもとに解説します。法律で求められる記録、高額な月額SaaSとの比べ方、費用の目安もまとめました。",
    "published": TODAY,
    "modified": TODAY,
    "answer": "人材業界のシステムは、①求人と求職者を結びつける仕組み、②派遣・紹介の記録と請求、③応募から稼働までの連絡、の3つに分けて考えると整理できます。Ill（イル）株式会社では、求人ポータル、派遣会社向けCRM、スポットバイトのアプリなど、人材業界の開発事例が5件あります。費用はMVPで10万〜100万円、標準で100万〜300万円（目安）、それ以上は個別見積もりです。",
    "sections": [
        ("sec-1", "1. 人材業界で多い、システムの悩み", """<p>人材派遣・人材紹介・求人メディアの会社から、よく聞く悩みは次の3つです。</p>
          <ul>
          <li><strong>月額SaaSの費用が、人数とともに増え続ける</strong>：営業やコーディネーターが増えるたびに、1人ごとの月額料金が足されていきます。</li>
          <li><strong>同じ情報を、何度も入力している</strong>：求職者の情報、勤怠、請求書が別々の仕組みにあり、転記の手間とミスが発生します。</li>
          <li><strong>マッチングの精度が上がらない</strong>：キーワード検索だけでは、希望条件やスキルに合う人・仕事を探しきれません。</li>
          </ul>
          <p>月額料金と自社開発の比べ方は、<a href="/column/182-per-user-monthly-fees-vs-custom-system">SaaSと自社開発の費用比較｜人数で増える月額料金を5年の総額で比べる方法</a>で解説しています。</p>"""),
        ("sec-2", "2. 法律で求められる記録を、システムで管理する", """<p>人材業界のシステムでは、<strong>法律で作成・保存が求められている帳簿</strong>を、日々の業務の中で自然に記録できるように作ることが大切です。代表的なものは次のとおりです。</p>
          <div class="article-table-wrapper"><table class="article-table"><thead><tr><th>事業</th><th>帳簿</th><th>保存の期間</th></tr></thead><tbody>
          <tr><td>労働者派遣事業</td><td>派遣元管理台帳（派遣先、派遣期間、就業日、始業・終業時刻、苦情の処理など）</td><td>派遣が終わった日から3年間</td></tr>
          <tr><td>職業紹介事業</td><td>求人管理簿・求職管理簿</td><td>求人・求職の有効期間が終わってから2年間</td></tr>
          </tbody></table></div>
          <p>記載が必要な項目は、事業の内容や法改正で変わることがあります。<strong>システムを作る前に、最新の要領を必ず確認</strong>し、記録漏れが起きない入力画面にします。</p>
          <p class="stat-source">出典：<a href="https://www.mhlw.go.jp/general/seido/anteikyoku/jukyu/haken/youryou/dl/8.pdf" target="_blank" rel="noopener">厚生労働省「労働者派遣事業関係業務取扱要領」（派遣元管理台帳）</a>／<a href="https://jsite.mhlw.go.jp/nagasaki-roudoukyoku/content/contents/shokai-jitsumu-25040905.pdf" target="_blank" rel="noopener">長崎労働局「職業紹介事業の実務」（求人管理簿・求職管理簿）</a></p>
          <p>Ill（イル）株式会社の派遣会社向けCRMの事例では、派遣法に関わるスタッフの稼働と、抵触日（派遣できる期間の上限）を自動で追いかける機能を作りました。</p>"""),
        ("sec-3", "3. Ill（イル）株式会社の人材業界の開発事例", case_list([
            ("staffing-crm", "人材派遣・紹介会社向けの自社専用CRM", "Salesforceからのデータ移行、スタッフの稼働と抵触日の管理、勤怠と連動した請求書・支払明細の一括発行（開発期間 約3ヶ月）"),
            ("recruitment-portal", "AIで職歴書を読み取る求人ポータル", "PDF・Wordの職歴書をAIで項目ごとに整理し、求人と照らし合わせる仕組みと、企業向けの管理画面（約3.5ヶ月）"),
            ("restaurant-recruitment", "飲食店のスポットバイトのマッチングアプリ", "iOS/Androidアプリ、店舗向けのWeb画面、地図からの求人検索、相互評価（約3.5ヶ月）"),
            ("security-recruitment", "警備業界の求人マッチングサイトの全面刷新", "Next.jsでの作り直しと、GCP・Cloudflareへのサーバー移行（約3.5ヶ月）"),
            ("foreign-matching", "外国人材と受け入れ企業をつなぐ多言語システム", "自動翻訳つきのチャット、在留資格の期限のお知らせ、申請書類のPDF出力（約4ヶ月）"),
        ]) + """
          <p>どの事例も、<strong>最初から全部を作らず、いちばん困っている作業から</strong>作り始めています。"""),
        ("sec-4", "4. 作るものごとの、規模の目安", """<div class="article-table-wrapper"><table class="article-table"><thead><tr><th>作るもの</th><th>最初に作る範囲の例</th><th>規模の目安</th></tr></thead><tbody>
          <tr><td>自社の求人サイト</td><td>求人の一覧・詳細、応募フォーム、管理画面</td><td>MVP〜標準</td></tr>
          <tr><td>求人と求職者のマッチングサイト</td><td>企業と求職者の2種類の登録、検索、応募・連絡</td><td>標準〜大規模</td></tr>
          <tr><td>派遣・紹介の管理システム（CRM）</td><td>スタッフ・案件・稼働の管理、帳簿の出力</td><td>標準〜大規模</td></tr>
          <tr><td>スポットワークのアプリ</td><td>地図からの検索、即時の応募、出退勤の記録</td><td>標準〜大規模</td></tr>
          </tbody></table></div>
          <p>Ill（イル）株式会社の価格帯は、MVPが10万〜100万円（数日〜数週間）、標準が100万〜300万円（目安・約1〜2ヶ月）、大規模は要件により個別見積もりです。自社の計画の目安は<a href="/tools/development-cost-simulator">開発費用シミュレーター</a>で確かめられます。求人サイトの詳しい費用は<a href="/column/191-job-posting-site-development-cost">求人サイト制作の費用相場</a>にまとめています。</p>"""),
        ("sec-5", "5. 人材業界のシステムで、最初に決めておくこと", """<ul>
          <li><strong>個人情報の扱い</strong>：職歴書や在留カードなど、扱う情報が多い業界です。誰がどの情報を見られるかを、役割ごとに決めます（<a href="/column/138-smb-access-permission-design-who-sees-what">社内システムの権限の決め方</a>）。</li>
          <li><strong>今のデータの移し方</strong>：SaaSや表計算ソフトにある求職者・企業のデータは、重複をそろえてから移します（<a href="/column/176-customer-list-duplicates-cleanup-before-migration">顧客データの名寄せのやり方</a>）。</li>
          <li><strong>求人情報の検索対策</strong>：求人サイトなら、Google の求人検索に表示されるための情報（構造化データ）を最初から入れておきます。</li>
          </ul>"""),
    ],
    "faqs": [
        ("派遣会社向けの管理システムは、どれくらいの期間で作れますか？", "Ill（イル）株式会社の事例では、Salesforceからの移行を含む自社専用CRMを約3ヶ月で作りました。最初に作る範囲を絞れば、より短い期間で使い始めることもできます。"),
        ("今使っているSaaSのデータは、移せますか？", "多くの場合、CSVなどで書き出して移せます。移す前に、重複や表記のゆれをそろえる作業が必要です。データの量と状態を見てから、移し方と費用をご案内します。"),
        ("求人サイトとマッチングサイトは、何が違いますか？", "求人サイトは、自社や掲載企業の求人に応募してもらう仕組みです。マッチングサイトは、企業と求職者の両方が登録し、お互いを探して連絡できる仕組みで、作る画面と機能が多くなります。"),
    ],
    "sidebar_title": "人材業界の関連記事",
    "sidebar_links": [
        ("求人サイト制作の費用相場", "/column/191-job-posting-site-development-cost"),
        ("SaaSと自社開発の費用比較", "/column/182-per-user-monthly-fees-vs-custom-system"),
        ("Salesforceから独自CRM移行の費用相場", "/column/custom-crm-development-cost"),
        ("マッチングプラットフォームのMVP開発", "/column/010-matching-platform-mvp-cost"),
    ],
}

INDUSTRY_HEALTHCARE = {
    "path": "industries/healthcare",
    "title": "医療・ヘルスケアのシステム開発｜オンライン診療アプリ・薬局の在庫管理の作り方と安全対策",
    "h1": "医療・ヘルスケアのシステム開発",
    "crumb": "医療・ヘルスケア",
    "category": "業種別のシステム開発",
    "breadcrumbs": [("業種別のシステム開発", "/industries/")],
    "nav_active": "cases",
    "description": "オンライン診療のアプリや、調剤薬局の在庫管理システムを作るときの要点を、Ill（イル）株式会社の開発事例をもとに解説します。守るべき国のガイドライン、既存の電子カルテ・レセコンとの連携、費用の目安もまとめました。",
    "published": TODAY,
    "modified": TODAY,
    "answer": "医療・ヘルスケアのシステムは、一般の業務システムと比べて、国のガイドラインに沿った安全対策と、電子カルテやレセコンなど既存の仕組みとの連携が加わります。Ill（イル）株式会社では、オンライン診療のシステムと、調剤薬局の在庫管理・需要予測システムの開発事例があります。安全基準への対応が入るため、多くは標準〜大規模の規模になり、費用は要件により個別にお見積もりします。",
    "sections": [
        ("sec-1", "1. 医療・ヘルスケアのシステムで多い依頼", """<ul>
          <li><strong>オンライン診療・オンライン相談</strong>：予約、問診、ビデオ通話、支払いを1つの流れにまとめたい。</li>
          <li><strong>薬局・クリニックの在庫管理</strong>：使用期限の近い薬の廃棄を減らしたい。店舗の間で在庫を融通したい。</li>
          <li><strong>予約と受付</strong>：電話の予約を減らし、待ち時間を短くしたい。</li>
          </ul>
          <p>ビデオ通話を使うサービス全般の費用は、<a href="/column/192-video-call-online-consultation-app-cost">ビデオ通話アプリの開発費用｜オンライン相談・レッスンの予約と決済を作る方法</a>で解説しています。</p>"""),
        ("sec-2", "2. 守るべきガイドラインと、作るときの注意", """<h3 id="sec-2-1">2-1. 医療情報の安全管理（いわゆる3省2ガイドライン）</h3>
          <p>医療情報を扱うシステムでは、厚生労働省の「医療情報システムの安全管理に関するガイドライン」と、システムやサービスを提供する事業者向けに経済産業省・総務省が定めるガイドラインに沿って設計します。この2つを合わせて「3省2ガイドライン」と呼びます。</p>
          <p>ガイドラインは改定されます。<strong>作り始める前に、その時点の最新版を確認</strong>し、どの項目にどう対応するかを、医療機関と開発会社で一覧にしておきます。</p>
          <p class="stat-source">出典：<a href="https://www.mhlw.go.jp/stf/shingi/0000516275_00006.html" target="_blank" rel="noopener">厚生労働省「医療情報システムの安全管理に関するガイドライン」</a></p>
          <h3 id="sec-2-2">2-2. オンライン診療の指針</h3>
          <p>オンライン診療には、厚生労働省の「オンライン診療の適切な実施に関する指針」があります。システムは、診療の進め方そのものを決めるものではありませんが、<strong>本人確認や、診療の記録の残し方</strong>など、指針に沿った運用ができる作りにしておく必要があります。</p>
          <h3 id="sec-2-3">2-3. 作るときによく入れる安全対策</h3>
          <ul>
          <li>通信とデータベースの暗号化</li>
          <li>誰が、いつ、どの情報を見たかの記録（アクセスログ）</li>
          <li>ログインの2段階認証と、役割ごとの見られる範囲の制限</li>
          </ul>
          <p>個人情報を預かるサービス全般の基本は、<a href="/column/148-mvp-personal-data-minimum-security">個人情報を預かるMVPで、最初に決めておく安全対策5つ</a>と<a href="/column/web-system-security">Webシステムのセキュリティ対策入門</a>にまとめています。</p>"""),
        ("sec-3", "3. Ill（イル）株式会社の医療・ヘルスケアの開発事例", case_list([
            ("telemedicine", "オンライン診療・電子処方箋のシステム", "アプリを入れずにブラウザで使えるビデオ通話、主訴に応じて質問が変わる問診票、診察後のカード決済、電子カルテとの連携（開発期間 約4ヶ月）"),
            ("pharmacy-inventory", "調剤薬局の在庫管理・需要予測システム", "レセコンのデータ（NSIPS）の自動収集、処方の傾向からの需要予測、近くの店舗の間で在庫を融通する仕組み、バーコードでの検品（約4ヶ月）"),
        ]) + """
          <p>どちらの事例も、<strong>既存の電子カルテやレセコンを置き換えずに、データをつないで使う</strong>作り方をしています。現場の操作を大きく変えずに始められるためです。"""),
        ("sec-4", "4. 既存のシステムとの連携", """<p>医療機関では、電子カルテ、レセコン（会計のシステム）、予約システムなど、すでに使っている仕組みがあります。新しく作るシステムは、これらとデータをやり取りできるかが、費用と期間を大きく左右します。</p>
          <div class="article-table-wrapper"><table class="article-table"><thead><tr><th>連携の方法</th><th>特徴</th></tr></thead><tbody>
          <tr><td>標準の形式（HL7 FHIR など）</td><td>対応している製品同士なら、つなぎやすい</td></tr>
          <tr><td>薬局向けの共通形式（NSIPS）</td><td>対応しているレセコンから、調剤のデータを受け取れる</td></tr>
          <tr><td>CSVファイルの受け渡し</td><td>多くの製品で使えるが、自動化には工夫が必要</td></tr>
          </tbody></table></div>
          <p>どの方法が使えるかは、お使いの製品によって異なります。<strong>製品名と、書き出せるデータの形式</strong>を最初に確認すると、見積もりが正確になります。</p>"""),
        ("sec-5", "5. 費用と進め方の目安", """<p>医療・ヘルスケアのシステムは、ガイドラインへの対応と連携のテストが入るため、一般の業務システムより規模が大きくなりやすい分野です。Ill（イル）株式会社では、多くの場合、標準（100万〜300万円・目安）から大規模（個別見積もり）の規模になります。</p>
          <p>まず需要を確かめたい新しいヘルスケアサービスなら、<strong>医療情報を扱わない範囲（予約や情報提供など）から小さく始める</strong>方法もあります。自社の計画の規模は、<a href="/tools/development-cost-simulator">開発費用シミュレーター</a>で「業界の厳しい安全基準」を選ぶと、目安がわかります。</p>"""),
    ],
    "faqs": [
        ("オンライン診療のシステムは、どれくらいの期間で作れますか？", "Ill（イル）株式会社の事例では、ビデオ通話、問診票、決済、電子カルテ連携を含むシステムを約4ヶ月で作りました。連携する製品や、必要な機能によって期間は変わります。"),
        ("今使っている電子カルテやレセコンと、つなげられますか？", "製品が対応している形式（HL7 FHIR、NSIPS、CSVなど）によります。製品名と書き出せるデータの形式を確認してから、つなぎ方と費用をご案内します。"),
        ("3省2ガイドラインへの対応は、開発会社に任せられますか？", "技術的な対策（暗号化、アクセスログ、認証など）は開発会社が設計します。ただし、運用のルールや責任の分担は医療機関が決める部分もあるため、対応表を一緒に作って確認します。"),
    ],
    "sidebar_title": "医療・ヘルスケアの関連記事",
    "sidebar_links": [
        ("ビデオ通話アプリの開発費用", "/column/192-video-call-online-consultation-app-cost"),
        ("予約システムの独自開発費用", "/column/089-reservation-system-custom-development-cost"),
        ("個人情報を預かるMVPで、最初に決めておく安全対策5つ", "/column/148-mvp-personal-data-minimum-security"),
        ("Webシステムのセキュリティ対策入門", "/column/web-system-security"),
    ],
}

INDUSTRY_RESTAURANT = {
    "path": "industries/restaurant",
    "title": "飲食店のシステム開発｜採用管理・シフト・予約の仕組みを自社専用で小さく作る",
    "h1": "飲食店・外食業のシステム開発",
    "crumb": "飲食・外食",
    "category": "業種別のシステム開発",
    "breadcrumbs": [("業種別のシステム開発", "/industries/")],
    "nav_active": "cases",
    "description": "飲食店・外食業で多い「人が集まらない」「シフト調整が大変」「予約や注文の手間」を、自社専用のシステムで小さく解決する方法を、Ill（イル）株式会社の事例（スポットバイトのアプリ、飲食店向けLP）をもとに解説します。既製サービスとの使い分けと費用の目安も紹介します。",
    "published": TODAY,
    "modified": TODAY,
    "answer": "飲食店のシステムは、まず既製のサービス（予約台帳、POSレジ、求人媒体など）で足りるかを確かめ、足りない部分だけを自社専用で作るのが、費用を抑える近道です。Ill（イル）株式会社では、飲食店とスキマ時間のワーカーをつなぐスポットバイトのアプリと、飲食店向けサービスのLPを作った事例があります。小さな仕組みならMVP（10万〜100万円・数日〜数週間）から始められます。",
    "sections": [
        ("sec-1", "1. 飲食店で多い、仕組みの悩み", """<ul>
          <li><strong>急な欠員が埋まらない</strong>：当日の欠勤に、すぐ代わりの人を見つける手段がない。</li>
          <li><strong>シフトの調整に時間がかかる</strong>：希望の回収と調整を、紙やLINEで行っている。</li>
          <li><strong>予約・注文の受け付けが分散している</strong>：電話、グルメサイト、SNSから別々に入ってくる。</li>
          </ul>"""),
        ("sec-2", "2. 既製サービスで足りるもの、自社専用で作るもの", """<div class="article-table-wrapper"><table class="article-table"><thead><tr><th>やりたいこと</th><th>まず試すもの</th><th>自社専用で作る価値があるとき</th></tr></thead><tbody>
          <tr><td>予約の受け付け</td><td>予約台帳のサービス</td><td>複数店舗の空き状況や、独自のコース・会員の割引を1つの画面で扱いたい</td></tr>
          <tr><td>シフトの共有</td><td>シフト管理のアプリ</td><td>店舗をまたいだ応援や、自社の給与計算との連携が必要</td></tr>
          <tr><td>人の募集</td><td>求人媒体・スポットワークのサービス</td><td>自社や加盟店のネットワークの中で、人を融通し合いたい</td></tr>
          <tr><td>集客</td><td>グルメサイト・SNS</td><td>自社の会員に直接お知らせを届けたい</td></tr>
          </tbody></table></div>
          <p>人数で月額料金が増えるサービスを使い続けるか、自社で作るかの判断は、<a href="/column/182-per-user-monthly-fees-vs-custom-system">5年の総額で比べる方法</a>が参考になります。シフトを紙とLINEから移す手順は<a href="/column/167-shift-schedule-sharing-from-paper-and-line">シフトと勤務予定の共有を、自社専用の画面に移す</a>で解説しています。</p>"""),
        ("sec-3", "3. 飲食店の採用管理システム（ATS）", """<p>採用管理システム（ATS）は、応募の受け付けから、面接の日程調整、連絡、採用・不採用の記録までを1つの画面で管理する仕組みです。アルバイトの応募が多い飲食店では、<strong>応募への返事の遅れが、そのまま採用の取りこぼし</strong>につながります。</p>
          <div class="article-table-wrapper"><table class="article-table"><thead><tr><th>よくある課題</th><th>仕組みでできること</th></tr></thead><tbody>
          <tr><td>求人媒体ごとに応募が届き、見落とす</td><td>応募を1つの一覧に集め、担当の店舗に知らせる</td></tr>
          <tr><td>面接の日程調整の連絡が何往復もする</td><td>空いている面接枠から、応募者が自分で選ぶ</td></tr>
          <tr><td>店舗ごとに採用状況が分からない</td><td>店舗別の応募数・面接数・採用数を本部で見る</td></tr>
          </tbody></table></div>
          <p>1〜2店舗なら、既製の採用管理サービスで足りることがほとんどです。<strong>多店舗で、店舗間の応援や、自社のシフト・給与の仕組みとつなぎたい</strong>場合に、自社専用で作る価値が出てきます。求人ページそのものの作り方は<a href="/column/191-job-posting-site-development-cost">求人サイト制作の費用相場</a>で解説しています。</p>"""),
        ("sec-4", "4. Ill（イル）株式会社の飲食業界の開発事例", case_list([
            ("restaurant-recruitment", "飲食店のスポットバイトのマッチングアプリ", "当日の欠員を埋めるため、地図から近くの求人を探して面接なしで応募できるアプリ。iOS/Androidアプリと店舗向けのWeb画面、相互評価の仕組み（開発期間 約3.5ヶ月）"),
            ("meshi-drive-lp", "飲食店向けデリバリー支援サービスのLP", "飲食店のオーナーが短い時間で申し込める入力フォームと、伝えたい内容がすぐ分かる構成のLP（制作期間 約2日）"),
        ])),
        ("sec-5", "5. 小さく始める例と、規模の目安", """<div class="article-table-wrapper"><table class="article-table"><thead><tr><th>作るもの</th><th>最初に作る範囲の例</th><th>規模の目安</th></tr></thead><tbody>
          <tr><td>店舗のLP・申込フォーム</td><td>サービス紹介と申込の受け付け</td><td>MVP</td></tr>
          <tr><td>シフト共有の画面</td><td>希望の提出、確定シフトの表示</td><td>MVP</td></tr>
          <tr><td>多店舗の採用管理</td><td>応募の一覧、面接枠の予約、店舗別の集計</td><td>MVP〜標準</td></tr>
          <tr><td>複数店舗の予約管理</td><td>店舗ごとの空き状況、予約の一覧</td><td>MVP〜標準</td></tr>
          <tr><td>スポットワークのアプリ</td><td>地図からの検索、応募、出退勤の記録、評価</td><td>標準〜大規模</td></tr>
          </tbody></table></div>
          <p>Ill（イル）株式会社の価格帯は、MVPが10万〜100万円（数日〜数週間）、標準が100万〜300万円（目安・約1〜2ヶ月）、大規模は要件により個別見積もりです。予約の仕組みの費用は<a href="/column/089-reservation-system-custom-development-cost">予約システムの独自開発費用</a>、LINEの中で予約や会員証を使う方法は<a href="/column/187-line-mini-app-development-cost">LINEミニアプリの開発費用</a>で解説しています。</p>"""),
        ("sec-6", "6. 飲食店のシステムで、最初に決めておくこと", """<ul>
          <li><strong>使う人は誰か</strong>：店長、アルバイト、本部、お客様。役割ごとに見せる画面を決めます。</li>
          <li><strong>スマホで使うか、店のパソコンで使うか</strong>：現場の作業はスマホ、集計はパソコン、と分けると作りすぎを防げます（<a href="/column/180-smartphone-or-pc-decide-by-task">作業ごとにスマホとパソコンを使い分ける</a>）。</li>
          <li><strong>今のデータの置き場所</strong>：POSレジや予約台帳から、データを書き出せるかを確認します。</li>
          </ul>"""),
    ],
    "faqs": [
        ("小さな飲食店でも、自社専用のシステムを作る意味はありますか？", "既製のサービスで足りるなら、まずはそれを使うのがおすすめです。複数店舗をまとめて管理したい、独自の会員の仕組みがあるなど、既製のサービスで対応できない部分があるときに、その部分だけを作る価値があります。"),
        ("スポットバイトのアプリは、どれくらいの期間で作れますか？", "Ill（イル）株式会社の事例では、iOS/Androidアプリ、店舗向けのWeb画面、地図検索、相互評価を含むアプリを約3.5ヶ月で作りました。最初の機能を絞れば、より短い期間で試せます。"),
        ("POSレジや予約台帳のデータと、つなげられますか？", "製品がデータの書き出し（CSVやAPI）に対応していれば、つなげられることが多いです。製品名を伺ってから、つなぎ方と費用をご案内します。"),
    ],
    "sidebar_title": "飲食店の関連記事",
    "sidebar_links": [
        ("シフトと勤務予定の共有を、自社専用の画面に移す", "/column/167-shift-schedule-sharing-from-paper-and-line"),
        ("予約システムの独自開発費用", "/column/089-reservation-system-custom-development-cost"),
        ("LINEミニアプリの開発費用と作り方", "/column/187-line-mini-app-development-cost"),
        ("求人サイト制作の費用相場", "/column/191-job-posting-site-development-cost"),
    ],
}

INDUSTRY_HUB = {
    "path": "industries/index",
    "title": "業種別のシステム開発・アプリ開発｜人材・医療・飲食の事例と進め方 | Ill（イル）株式会社",
    "h1": "業種別のシステム開発・アプリ開発",
    "crumb": "業種別のシステム開発",
    "category": "業種別のシステム開発",
    "nav_active": "cases",
    "og_type": "website",
    "description": "Ill（イル）株式会社が開発実績を持つ業種（人材派遣・人材紹介、医療・ヘルスケア、飲食）ごとに、よくある悩み、守るべき決まり、作るものと規模の目安をまとめました。",
    "published": TODAY,
    "modified": TODAY,
    "answer_label": "このページについて",
    "no_toc": True,
    "answer": "業界ごとに、守るべき法律やガイドライン、すでに使われている仕組み、現場の働き方が違います。ここでは、Ill（イル）株式会社が実際に開発した事例がある業種に絞って、システムを作るときの要点をまとめています。",
    "sections": [
        ("sec-1", "1. 業種別のページ", """<div class="industry-hub">
          <a class="industry-hub-card glass-card" href="/industries/staffing-recruitment"><span class="industry-hub-name">人材派遣・人材紹介・求人</span><span class="industry-hub-desc">派遣・紹介の管理システム、求人サイト、マッチングアプリ。開発事例5件。</span></a>
          <a class="industry-hub-card glass-card" href="/industries/healthcare"><span class="industry-hub-name">医療・ヘルスケア</span><span class="industry-hub-desc">オンライン診療、薬局の在庫管理。3省2ガイドラインへの対応。開発事例2件。</span></a>
          <a class="industry-hub-card glass-card" href="/industries/restaurant"><span class="industry-hub-name">飲食・外食</span><span class="industry-hub-desc">スポットバイト、シフト、予約、LP。既製サービスとの使い分け。開発事例2件。</span></a>
          </div>"""),
        ("sec-2", "2. どの業種でも共通する進め方", """<ol>
          <li><strong>いちばん困っている作業を1つ決める</strong>（<a href="/column/128-smb-systemization-priority-where-to-start">業務システム化の優先順位</a>）</li>
          <li><strong>既製のサービスで足りるかを確かめる</strong>（<a href="/column/182-per-user-monthly-fees-vs-custom-system">SaaSと自社開発の費用比較</a>）</li>
          <li><strong>足りない部分だけを、小さく作る</strong>（<a href="/column/095-mvp-development-cost-10-to-100man-what-you-can-build">MVP開発は10万〜100万円で何が作れる？</a>）</li>
          </ol>
          <p>ここにない業種のご相談も受け付けています。開発事例の一覧は<a href="/cases/">開発実績・導入事例</a>をご覧ください。</p>"""),
    ],
    "faqs": [],
    "sidebar_title": "はじめに読みたい記事",
    "sidebar_links": [
        ("業務システム・Webシステムの開発費用相場", "/column/083-web-system-development-cost-market-price"),
        ("システム開発会社の選び方", "/column/084-system-development-company-selection-checklist"),
        ("中小企業の業務システム化の優先順位", "/column/128-smb-systemization-priority-where-to-start"),
    ],
}

PAGES = [SIMULATOR, STATS, INDUSTRY_HUB, INDUSTRY_STAFFING, INDUSTRY_HEALTHCARE, INDUSTRY_RESTAURANT]
