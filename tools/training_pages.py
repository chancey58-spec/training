import sys, re, pathlib
sys.stdout.reconfigure(encoding='utf-8')
TR = pathlib.Path(__file__).resolve().parents[1]  # training 根目錄
BASE = 'https://chancey58-spec.github.io/training/'

def rd(n): return (TR / n).read_text(encoding='utf-8')
def wr(n, t): (TR / n).write_text(t, encoding='utf-8', newline='')
def once(t, old, new, where):
    c = t.count(old)
    if c != 1: raise SystemExit(f'{where}: {c} x {old[:50]}')
    return t.replace(old, new)

# ---------- 1. 案例頁：課程設計與實施的證據 ----------
CASES = {
 'local': ('導覽任務、規準與「認識家鄉」目標的對照表；課發會審議時的修正意見',
           '踏查與導覽練習實際節數、低年級或家長聽眾的安排紀錄、社區耆老協助名單',
           '課發會決議：「回應聽眾」落在起步最多，下學年增加一節提問練習課'),
 'reading': ('閱讀護照與深層提問任務的設計稿、各年級書單調整理由、共備紀錄',
             '晨讀與共讀實際進行的週數、圖書館借閱支援、無法在家閱讀學生的校內時段',
             '課發會決議：把「提出自己的問題」寫進中年級規準，書單減量、討論加深'),
 'international': ('跨文化任務與規準的對照、合作學校的課程對接文件、議題融入規劃',
                   '視訊交流實際場次與時差安排、英語教師協同紀錄、網路與設備的備援方案',
                   '課發會決議：交流前增加一節「準備提問」課，並調整交流次數'),
 'farming': ('觀察日誌、問題解決任務與規準的設計稿；食農議題融入與領域節數規劃',
             '田區作業的實際時程（含天候延誤）、家長與農友協助紀錄、安全措施',
             '課發會決議：在插秧到收割之間加入兩次「田間問題討論」節次'),
 'maker': ('除錯歷程紀錄單與規準的設計稿、材料與工具清單、資訊與自然領域協同規劃',
           '實際上課節數與分組方式、器材損耗與補充紀錄、跨領域教師協同紀錄',
           '課發會決議：作品展之前增加「除錯發表」，評量改看歷程而不只看成品'),
 'aesthetics': ('美感判斷任務與規準的設計稿、與藝術領域課程的分工、空間使用規劃',
                '改造時程與學生參與分工、校內空間與經費支援、師生共同決策的紀錄',
                '課發會決議：方案先由學生提案、全班票選，再交由學校大人執行'),
}
def evidence_block(d, i, u):
    return f'''<article class="rstep"><h3><span class="num">＋</span>課程設計與實施的證據</h3><p>總綱的學校課程評鑑涵蓋課程設計、實施與效果三個層面。上面的規準與學生證據看的是「效果」；課發會還要一起看課程本身設計得好不好、實際上有沒有照計畫做。</p>
<div class="tblw"><table class="rb"><thead><tr><th>層面</th><th>要回答的問題</th><th>可以蒐集的證據</th><th>本案例的例子</th></tr></thead><tbody>
<tr><th>課程設計</th><td>目標、學習任務與評量是否對齊？是否回應學校願景與學生需求？</td><td>課程計畫、學習單與規準、共備紀錄、課發會審議紀錄</td><td>{d}</td></tr>
<tr><th>課程實施</th><td>實際上了幾節、照計畫嗎？哪裡調整了、為什麼？資源與支援夠嗎？</td><td>教學進度與調整紀錄、觀課與議課紀錄、學生參與觀察、家長或社區協助紀錄</td><td>{i}</td></tr>
<tr><th>學習效果</th><td>學生學會了什麼？各向度落在哪個等級？</td><td>規準評分分布、學生作品與自評（見上方步驟三）</td><td>全班在各向度的等級分布</td></tr>
<tr><th>結果運用</th><td>評鑑結果怎麼回到課程修訂？</td><td>課發會決議、下學年課程計畫的修訂處</td><td>{u}</td></tr>
</tbody></table></div><p style="margin-top:10px;color:var(--muted);font-size:.95rem">提醒：表中「本案例的例子」與上方學生證據都是示意，學校請換成自己的紀錄；評鑑資料只用來改課程，不用來評比個別老師。</p></article>
  '''
for k, (d, i, u) in CASES.items():
    n = k + '.html'; t = rd(n)
    if '課程設計與實施的證據' in t: print('skip', n); continue
    t = once(t, '學生學習證據範例</p>', '學生學習證據範例（示意）</p>', n)
    t = once(t, '  <div class="sel">', evidence_block(d, i, u) + '<div class="sel">', n)
    wr(n, t); print('case', n)

# ---------- 2. 工具試用頁與 AI 規範頁（會整頁重建這四頁，手改過的內容會被覆蓋） ----------
tpl = rd('guide.html')
m1 = tpl.index('<main>'); m2 = tpl.index('</main>')
FOOT_NOTE = '<p class="note" style="text-align:left">這是公開試用版，方便學校先試做一次。完整的研習操作版（含分組流程、範例作品與教師手冊）在研習現場提供；歡迎從下方回到<a href="guide.html">總覽</a>，或寫信邀約研習。</p>'

def page(fname, title, desc, eyebrow, h1, sub, lede, body):
    t = tpl[:m1] + f'''<main>
<section class="hero"><div class="wrap"><p class="eyebrow">{eyebrow}</p><h1>{h1}<span class="dash">{sub}</span></h1><p class="lede">{lede}</p>
<div class="btns"><a class="btn btn-gold" href="guide.html">← 回到評鑑實戰網總覽</a></div></div></section>
<section class="sec"><div class="wrap">
{body}
{FOOT_NOTE}
<nav class="pager" aria-label="其他工具"><a class="btn btn-blue" href="five-steps.html">📝 五步走</a><a class="btn btn-blue" href="rubric-calibration.html">📏 用尺改課程</a><a class="btn btn-blue" href="sel-check.html">💞 SEL 檢核</a><a class="btn btn-sage" href="ai-review.html">🤖 AI 覆核規範</a></nav>
</div></section>
''' + tpl[m2:]
    full = f'{title}｜校訂課程評鑑實戰網'
    t = once(t, '<title>校訂課程評鑑實戰網｜評課程、不評老師，讓證據說話｜陳靜姿校長</title>', f'<title>{full}｜陳靜姿校長</title>', fname)
    t = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{desc}">', t, count=1)
    t = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{desc}">', t, count=1)
    t = once(t, '<meta property="og:title" content="校訂課程評鑑實戰網｜評課程、不評老師，讓證據說話">', f'<meta property="og:title" content="{full}">', fname)
    t = t.replace(BASE + 'guide.html">', BASE + fname + '">')  # canonical / og:url
    t = once(t, "var PAGE='校訂課程評鑑實戰網｜評課程、不評老師，讓證據說話'", f"var PAGE='{full}'", fname)
    t = t.replace('官方源頭網址：https://chancey58-spec.github.io/training/guide.html', '官方源頭網址：' + BASE + fname)
    t = t.replace('源頭：' + BASE + 'guide.html', '源頭：' + BASE + fname)
    t = t.replace('</head>', '<style>table.rb td:empty{height:2.6em}.copyable ul{list-style:none;padding-left:.2em!important}</style>\n</head>', 1)
    wr(fname, t); print('page', fname)

def copyable(label, inner):
    return f'<div class="copyable allow-copy"><span class="lbl">✂️ {label}</span>{inner}</div>'

def table(heads, rows):
    h = ''.join(f'<th>{x}</th>' for x in heads)
    b = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    return f'<div class="tblw"><table class="rb"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'

def step(n, title, inner):
    return f'<article class="rstep"><h3><span class="num">{n}</span>{title}</h3>{inner}</article>'

# 五步走
five = ''.join([
 step(1, '對準目標', '<p>把課程目標寫成學生「做得出來、別人看得到」的表現，並對照課程計畫的學習表現。</p>' +
      copyable('試用學習單：目標改寫（歡迎複製，請標示出處）', table(['原本的目標', '學生做得出來的表現', '對應的學習表現代碼'], [['例：認識家鄉', '能向第一次來的人介紹一個地點的由來，並回答一個問題', ''], ['', '', '']]))),
 step(2, '設計任務', '<p>設計一個能讓學生展現目標的真實任務，並寫出三個等級的規準（可搭配「用尺改課程」）。</p>' +
      copyable('試用學習單：任務檢核', '<ul style="margin:0;padding-left:1.2em"><li>□ 任務有真實的對象或情境</li><li>□ 學生需要用到目標裡的能力，不是只背答案</li><li>□ 規準描述的是學生做出了什麼，不是分數</li><li>□ 不同程度的學生都有機會展現</li></ul>')),
 step(3, '蒐集證據', '<p>決定要留下哪些學習證據，以及課程設計與實施的紀錄。看全班分布，不看個別老師。</p>' +
      copyable('試用學習單：證據清單', table(['證據', '來源', '誰負責、何時蒐集', '去識別化了嗎'], [['學生作品／影片', '', '', '□'], ['學生自評或回饋卡', '', '', '□'], ['教學進度與調整紀錄', '', '', '—'], ['觀課、議課紀錄', '', '', '—']]))),
 step(4, 'AI 協助覆核', '<p>可以請 AI 當「第二位評分者」，檢查規準用字是否清楚、評分是否一致。學生作品要先去識別化，最後由老師判斷。使用前請先讀<a href="ai-review.html">AI 覆核學生作品規範</a>。</p>' +
      copyable('試用紀錄：AI 與老師評分差異', table(['作品代號', '老師評的等級', 'AI 建議的等級', '差異原因', '老師最後決定'], [['A01', '', '', '', ''], ['A02', '', '', '', '']]))),
 step(5, '回饋修正', '<p>把結果帶回課發會：哪個向度落在起步最多？下學年課程要改哪一節、哪一張學習單？</p>' +
      copyable('試用學習單：課發會修正紀錄', table(['發現', '可能原因（設計？實施？）', '下學年要改什麼', '負責人與時程'], [['', '', '', ''], ['', '', '', '']]))),
])
page('five-steps.html', '課程評鑑五步走（公開試用版）', '課程評鑑五步走公開試用版：對準目標、設計任務、蒐集證據、AI 協助覆核、回饋修正，每一步附一張可複製的試用學習單。陳靜姿校長原創，免費公益採用。',
     '工具試用・課程評鑑五步走', '課程評鑑五步走', '——每一步都有一張試用學習單', '把評鑑拆成課發會做得到的五個步驟。下面每一步附一張精簡試用單，可以直接複製到學校文件中試做一次。', five)

# 用尺改課程
rub = ''.join([
 step(1, '選一個任務、寫出三個等級', '<p>從一個真實任務開始，針對 2～3 個向度寫出「起步、發展、精熟」三個等級，描述學生做出了什麼。</p>' +
      copyable('試用表：規準草稿', table(['向度', '起步', '發展', '精熟'], [['', '', '', ''], ['', '', '', ''], ['', '', '', '']]))),
 step(2, '同一份作品，各自評', '<p>學年老師拿同樣的 3 份學生作品（已去識別化），先不討論、各自評分。</p>' +
      copyable('試用表：校準紀錄', table(['作品代號', '老師 A', '老師 B', '老師 C', '差了幾級', '討論後的共識'], [['W1', '', '', '', '', ''], ['W2', '', '', '', '', ''], ['W3', '', '', '', '', '']]))),
 step(3, '對照差異，改規準的字', '<p>差異最大的地方，通常是規準用字不夠清楚。把造成爭議的詞換成看得見的行為，例如把「表達流暢」改成「能看著聽眾說明，順序清楚」。</p>' +
      copyable('試用表：規準修字', table(['原本的寫法', '爭議點', '改成看得見的行為'], [['', '', ''], ['', '', '']]))),
 step(4, '變成全校共通的尺', '<p>修好的規準放進課程計畫，下一輪教學前先給學生看。課發會看的是全班在各向度的分布，落在起步最多的向度就是要補的那一節課。</p>'),
])
page('rubric-calibration.html', '用尺改課程（公開試用版）', '用尺改課程公開試用版：寫出三等級規準、同一份作品各自評分、對照差異修改規準用字，讓規準成為全校共通的尺。陳靜姿校長原創，免費公益採用。',
     '工具試用・用尺改課程', '用尺改課程', '——規準校準四步驟', '「好」要先說清楚，才能拿來改課程。這頁帶學年老師用一節課做一次規準校準。', rub)

# SEL 檢核
sel_rows = [
 ['自我覺察', '能說出自己在任務中的感受與原因', '只說「還好」', '能說出一種感受', '能說出感受和原因，並連結到自己的表現'],
 ['自我管理', '遇到困難或緊張時，能用策略調整並完成任務', '放棄或需要大人接手', '在提醒下使用一種策略', '主動使用策略，並說明效果'],
 ['社會覺察', '能理解同學或聽眾的觀點與需要', '只關注自己的部分', '能說出別人的一種想法', '能根據別人的需要調整做法'],
 ['人際技巧', '能在小組中傾聽、合作、處理不同意見', '常打斷或不參與', '能輪流發言、完成分工', '能整合不同意見，協助小組前進'],
 ['負責任的決定', '能考慮後果與他人，做出並說明決定', '依喜好或從眾決定', '能說出一個考量', '能比較選項、說明理由與可能後果'],
]
sel = ''.join([
 step(1, '選 1～2 項，寫成看得見的行為', '<p>SEL 五大能力不必一次全評。挑和這門課最相關的 1～2 項，寫成老師觀察得到的行為，放進規準的一個向度。</p>' +
      copyable('試用表：SEL 觀察規準（可挑選使用）', table(['能力', '看得見的行為', '起步', '發展', '精熟'], sel_rows))),
 step(2, '用多種證據，不只靠自評', '<p>學生自評容易受「想當好學生」影響，只當作討論起點。請搭配老師觀察紀錄、同儕回饋、學生作品中的反思句，至少兩種來源。</p>' +
      copyable('試用表：證據來源', table(['能力', '老師觀察', '同儕回饋', '作品中的反思', '學生自評（參考）'], [['', '□', '□', '□', '□'], ['', '□', '□', '□', '□']]))),
 step(3, '看全班分布，回頭改課程', '<p>SEL 檢核的目的是改課程，不是幫孩子貼標籤。若「自我管理」多數落在起步，下一輪可以在任務前加入策略教學，例如緊張時的呼吸法、分段完成的計畫表。</p>'),
])
page('sel-check.html', 'SEL 融入成效檢核（公開試用版）', 'SEL 融入成效檢核公開試用版：把自我覺察、自我管理、社會覺察、人際技巧、負責任的決定寫成看得見的行為，搭配多種證據，回頭改課程。陳靜姿校長原創，免費公益採用。',
     '工具試用・SEL 檢核', 'SEL 融入成效檢核', '——寫成看得見的行為，不貼標籤', '課程成效不只看知識技能。這頁示範如何把社會情緒學習寫進規準，並用多種證據檢核。', sel)

# AI 規範
ai_rules = [
 ('目的限定', '只用來檢查規準用字是否清楚、評分是否一致，協助改課程；不用 AI 為個別學生打成績，也不用來評比老師。'),
 ('先去識別化', '上傳前移除姓名、座號、班級、校名、照片中的臉與制服名牌、聲音、筆跡簽名；以代號（如 A01）取代。'),
 ('不上傳敏感資料', '特殊教育資料、輔導紀錄、家庭與健康狀況、成績總表等，一律不交給 AI。'),
 ('告知與同意', '學期初讓學生與家長知道作品可能以去識別化方式用於課程評鑑；有疑慮的家庭可選擇不提供。並遵守《個人資料保護法》及學校、教育局處的相關規範。'),
 ('選擇合適工具', '優先使用學校或教育單位核可的工具，確認資料不會被用來訓練模型；不用個人帳號上傳學生資料。'),
 ('老師最後判斷', 'AI 只是第二位評分者。老師與 AI 的評分差一級以上時，由老師（最好兩位以上）重新看作品後決定，並記錄原因。'),
 ('留下紀錄', '記錄使用日期、工具、提示詞與處理了哪些作品代號，放進課程評鑑資料夾，方便課發會檢視。'),
]
ai = ('<article class="rstep"><h3><span class="num">📌</span>七項基本原則</h3>' + table(['原則', '做法'], [[f'<b>{a}</b>', b] for a, b in ai_rules]) + '</article>' +
 step('✓', '上傳前檢核表', copyable('檢核表（歡迎複製，請標示出處）', '<ul style="margin:0;padding-left:1.2em"><li>□ 已移除姓名、座號、班級、校名與可辨識的影像聲音</li><li>□ 不含特教、輔導、家庭或健康資料</li><li>□ 學生與家長已被告知，未同意者已排除</li><li>□ 使用的是學校核可、不拿資料訓練模型的工具</li><li>□ 已決定差異多大時要人工複核</li><li>□ 已準備好使用紀錄表</li></ul>')) +
 step('💬', '提示詞範例', '<p>下面的範例只請 AI 依規準提出建議，並要求說明依據，方便老師判斷。</p>' + copyable('提示詞範例（請依課程修改）', '<p style="margin:0">你是協助國小課發會檢核評分一致性的助理。以下是一份三等級規準，以及 3 份已去識別化的學生作品（代號 A01～A03）。請依規準為每份作品的每個向度建議一個等級，並引用作品中的具體內容說明理由。如果規準的用字讓你難以判斷，請指出是哪個詞、建議怎麼改寫。不要推測學生身分，也不要給總分。</p>')))
page('ai-review.html', 'AI 協助覆核學生作品規範', 'AI 協助覆核學生作品規範：目的限定、先去識別化、不上傳敏感資料、告知與同意、選擇合適工具、老師最後判斷、留下紀錄，附上傳前檢核表與提示詞範例。陳靜姿校長原創。',
     '課程評鑑五步走・第四步', 'AI 協助覆核學生作品規範', '——先保護學生，再談效率', 'AI 可以幫課發會檢查規準是否清楚、評分是否一致，但學生作品是個人資料。這頁整理使用前一定要做到的事。', ai)

# ---------- 3. guide.html 加入口 ----------
g = rd('guide.html')
if 'five-steps.html' not in g:
    g = once(g, '也看見孩子的成長。</p></article>\n  </div>',
             '也看見孩子的成長。</p></article>\n  </div>\n  <div class="btns" style="justify-content:center;margin-top:26px"><a class="btn btn-blue" href="five-steps.html">📝 試用：課程評鑑五步走</a><a class="btn btn-blue" href="rubric-calibration.html">📏 試用：用尺改課程</a><a class="btn btn-blue" href="sel-check.html">💞 試用：SEL 融入成效檢核</a><a class="btn btn-sage" href="ai-review.html">🤖 AI 覆核學生作品規範</a></div>', 'guide')
    wr('guide.html', g); print('guide links')
