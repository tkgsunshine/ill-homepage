// 開発費用シミュレーター（/tools/development-cost-simulator）
// 計算はすべてブラウザの中で行い、入力内容はどこにも送信しない。
// 価格帯は .agents/AGENTS.md 項目12の3段階だけを使う（ほかの金額は出さない）。
(function () {
  var form = document.getElementById('sim-form');
  if (!form) return;

  var BANDS = [
    { key: 'mvp', max: 6, name: 'MVP（小さく試す版）に近い規模', price: '10万〜100万円・数日〜数週間', pct: 28 },
    { key: 'std', max: 14, name: '標準の規模', price: '100万〜300万円（目安・約1〜2ヶ月）', pct: 62 },
    { key: 'large', max: Infinity, name: '大規模', price: '要件により個別見積もり', pct: 96 }
  ];
  var KIND = {
    web: { pt: 0, label: 'Webアプリ' },
    app: { pt: 2, label: 'スマホアプリ（iPhone・Android）', why: 'iPhoneとAndroidの両方に対応する' },
    both: { pt: 3, label: 'Webとスマホアプリの両方', why: 'Webとスマホアプリの両方を作る' },
    internal: { pt: 0, label: '社内の業務システム' }
  };
  var CUT_HINT = {
    pay: '決済：最初は請求書払いや既製の決済ページで代わりにする',
    booking: '予約：最初は予約フォームと手作業の確認で始める',
    chat: 'チャット：最初はメールやLINE公式アカウントでやり取りする',
    notify: '通知：最初はメールだけにする',
    map: '地図：最初は住所の文字表示と地図サービスへのリンクにする',
    upload: 'アップロード：最初は写真だけ・枚数を絞る',
    ai: 'AI機能：まず人が対応して、よくある質問が分かってから入れる',
    integration: '連携：最初はCSVの書き出し・取り込みで代わりにする',
    i18n: '多言語：最初の市場を1つに決めて、日本語だけで始める',
    report: '集計・帳票：最初は表計算ソフトへの書き出しで代わりにする',
    design: 'デザイン：最初は既製の部品を使い、反応を見てから作り込む',
    migration: 'データ移行：最初は直近のデータだけを移す'
  };

  function val(name) {
    var el = form.querySelector('input[name="' + name + '"]:checked');
    return el ? el : null;
  }
  function labelOf(input) {
    var span = input.parentNode.querySelector('span');
    return span ? span.textContent : input.value;
  }

  function calc() {
    var score = 0;
    var factors = [];
    var cuts = [];
    var lines = [];

    var kind = val('kind').value;
    score += KIND[kind].pt;
    if (KIND[kind].why) factors.push({ pt: KIND[kind].pt, text: KIND[kind].why });
    lines.push('作るもの：' + KIND[kind].label);

    var goal = val('goal').value;
    if (goal === 'full') {
      score += 2;
      factors.push({ pt: 2, text: '最初から本格的な運用を前提にする（テストと運用の準備が増える）' });
    }
    lines.push('目的：' + labelOf(val('goal')));

    var screens = val('screens');
    var sp = parseInt(screens.value, 10);
    score += sp;
    if (sp >= 5) factors.push({ pt: sp, text: '画面の数が多い（' + labelOf(screens) + '）' });
    lines.push('画面の数：' + labelOf(screens));

    var feats = form.querySelectorAll('input[name="feat"]:checked');
    var featNames = [];
    Array.prototype.forEach.call(feats, function (f) {
      var p = parseInt(f.getAttribute('data-pt'), 10);
      score += p;
      featNames.push(labelOf(f));
      if (p >= 2) factors.push({ pt: p, text: labelOf(f) + 'の仕組み' });
      if (!f.getAttribute('data-core') && CUT_HINT[f.value]) cuts.push({ pt: p, text: CUT_HINT[f.value] });
    });
    lines.push('機能：' + (featNames.length ? featNames.join('、') : 'とくになし'));

    var roles = val('roles');
    var rp = parseInt(roles.value, 10);
    score += rp;
    if (rp >= 3) factors.push({ pt: rp, text: '使う人の種類が3種類以上あり、役割ごとに画面を分ける' });
    lines.push('使う人の種類：' + labelOf(roles));

    var strict = false;
    var extras = form.querySelectorAll('input[name="extra"]:checked');
    var extraNames = [];
    Array.prototype.forEach.call(extras, function (e) {
      var p = parseInt(e.getAttribute('data-pt'), 10);
      score += p;
      extraNames.push(labelOf(e));
      if (e.value === 'strict') strict = true;
      if (p >= 2) factors.push({ pt: p, text: labelOf(e) });
      if (CUT_HINT[e.value]) cuts.push({ pt: p, text: CUT_HINT[e.value] });
    });
    if (extraNames.length) lines.push('そのほか：' + extraNames.join('、'));

    var band = BANDS[0];
    for (var i = 0; i < BANDS.length; i++) { if (score <= BANDS[i].max) { band = BANDS[i]; break; } }
    // 業界の厳しい安全基準があるときは、MVPの価格帯には収めない
    if (strict && band.key === 'mvp') band = BANDS[1];

    factors.sort(function (a, b) { return b.pt - a.pt; });
    cuts.sort(function (a, b) { return b.pt - a.pt; });
    return { band: band, factors: factors.slice(0, 5), cuts: cuts.slice(0, 5), lines: lines, strict: strict };
  }

  var result = document.getElementById('sim-result');
  var last = null;

  function summaryText(r) {
    return ['【開発費用シミュレーターの結果】', '規模の目安：' + r.band.name + '（' + r.band.price + '）']
      .concat(r.lines)
      .concat(['', '※ シミュレーターの目安です。内容をもとに、お見積もりをお願いします。'])
      .join('\n');
  }

  function render(r) {
    document.getElementById('sim-band').textContent = r.band.name;
    document.getElementById('sim-price').textContent = 'Ill（イル）株式会社の価格帯：' + r.band.price;
    document.getElementById('sim-meter-bar').style.width = r.band.pct + '%';
    var fl = document.getElementById('sim-factors');
    fl.innerHTML = '';
    var fs = r.factors.length ? r.factors : [{ text: '大きく規模を押し上げている要素はありません。1つの悩みに絞った、小さく試しやすい計画です。' }];
    fs.forEach(function (f) { var li = document.createElement('li'); li.textContent = f.text; fl.appendChild(li); });
    var cl = document.getElementById('sim-cut');
    cl.innerHTML = '';
    var showCut = r.band.key !== 'mvp' && r.cuts.length;
    document.getElementById('sim-cut-wrap').hidden = !showCut;
    if (showCut) r.cuts.forEach(function (c) { var li = document.createElement('li'); li.textContent = c.text; cl.appendChild(li); });
    result.hidden = false;
    document.getElementById('sim-copied').hidden = true;
  }

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    last = calc();
    render(last);
    result.scrollIntoView({ behavior: 'smooth', block: 'start' });
    try { if (window.va) window.va('event', { name: 'cost_simulator_result', data: { band: last.band.key } }); } catch (err) {}
  });

  document.getElementById('sim-copy').addEventListener('click', function () {
    if (!last) return;
    var text = summaryText(last);
    var done = function () { document.getElementById('sim-copied').hidden = false; };
    var fallback = function () {
      var ta = document.createElement('textarea');
      ta.value = text;
      ta.setAttribute('readonly', '');
      ta.style.position = 'fixed';
      ta.style.opacity = '0';
      document.body.appendChild(ta);
      ta.select();
      try { document.execCommand('copy'); done(); } catch (err) {}
      document.body.removeChild(ta);
    };
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(done, fallback);
    } else {
      fallback();
    }
  });

  document.getElementById('sim-consult').addEventListener('click', function () {
    if (!last) return;
    // 問い合わせフォームの本文に入れるため、このタブの中だけに一時保存する（sessionStorage）。送信はフォームで本人が行う。
    try { sessionStorage.setItem('ill_sim_summary', summaryText(last)); } catch (err) {}
    try { if (window.va) window.va('event', { name: 'cost_simulator_consult', data: { band: last.band.key } }); } catch (err) {}
    location.href = '/?from=simulator#contact';
  });
})();
