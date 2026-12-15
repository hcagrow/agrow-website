#!/usr/bin/env python3
"""디자인 시안 v7 (새로 설계, 테스트 사이트 전용)
사용: python3 _tools/build_v7.py
- 기존 index.html의 틀을 쓰지 않고 새 구조로 만든 한 장짜리 시안입니다. 한국어만.
- 문구·사양·사진은 index.html에서 읽어 와서 씁니다(새로 지어낸 사양 없음). 새로 쓴 문구는 첫 화면 제목 1줄뿐입니다.
- 참고 구조: Priva(제품을 단계별로 나열, 한 줄 약속 + 사양), Ridder(왜 선택하는지 목록, 자료실).
- 검색 제외(noindex), build_release.py가 공식 업로드본에서 v7.html을 뺍니다."""
import os, re, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
if '<!--DRAFT-V9-->' in S[:1000]:  # 테스트 사이트에 v9를 적용한 동안은 원래 홈페이지(index_old.html)에서 읽음
    S = open(os.path.join(ROOT, 'index_old.html'), encoding='utf-8').read()
T = lambda x: re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', x or '')).strip()
KO = [l for l in S.split('\n') if l.startswith('ko:{')][0]
def ko(k):
    m = re.search(r'(?:"%s"|\b%s):"((?:[^"\\]|\\.)*)"' % (k, k), KO)
    return m.group(1).replace('\\"', '"') if m else ''
def sec(id_):
    a = S.index('id="%s"' % id_); return S[a:S.index('</section>', a)]
e = html.escape

# ---- 내용 읽기 ----
cards = []
for m in re.finditer(r'<div class="pc" data-c="(\d)">(.*?)</div>\s*</div>', S, re.S):
    b = m.group(2); g = lambda p: (re.search(p, b, re.S) or [None, ''])[1]
    cards.append(dict(c=m.group(1), slug=g(r'data-slug="([^"]+)"'), img=g(r'src="([^"]+)"'),
        bdg=T(g(r'<span class="bdg[^"]*"[^>]*>(.*?)</span>')), cat=T(g(r'class="cc"[^>]*>(.*?)</div>')),
        name=T(g(r'class="cn"[^>]*>(.*?)</h3>')), desc=T(g(r'class="cd"[^>]*>(.*?)</(?:p|div)>')),
        code=T(g(r'class="cm"[^>]*>(.*?)</span>'))))
assert len(cards) == 10
hx = {m.group(1): re.findall(r"\['([^']*)','([^']*)'", m.group(2))
      for m in re.finditer(r"\{s:'([^']+)'[^{}]*?c:\[(.*?)\]\]\}", S)}
remote = [(T(a), T(b)) for a, b in re.findall(r'class="dash-feat-name"[^>]*>(.*?)</div>\s*<div class="dash-feat-desc"[^>]*>(.*?)</div>', S, re.S)]
supp = [(T(a), T(b)) for a, b in re.findall(r'class="supp-name"[^>]*>(.*?)</div>\s*<div class="supp-desc"[^>]*>(.*?)</div>', S, re.S)]
hist = [(T(a), T(b), T(c)) for a, b, c in re.findall(r'<div class="hist-item">\s*<div class="hist-year">(.*?)</div>\s*<div class="hist-title"[^>]*>(.*?)</div>\s*(?:<div class="hist-desc"[^>]*>(.*?)</div>)?', S, re.S)]
ab = sec('about'); about = [T(x) for x in re.findall(r'<p[^>]*>(.*?)</p>', ab, re.S)][:2]
sp = sec('support')
parts = [(T(g), [(a, T(b), T(c)) for a, b, c in re.findall(r'<img src="([^"]+)"[^>]*><b[^>]*>(.*?)</b>(?:<span[^>]*>(.*?)</span>)?', ul)])
         for g, ul in re.findall(r'<div class="parts-gt"[^>]*>(.*?)</div><ul class="parts-grid">(.*?)</ul>', sp, re.S)]
supp_cta = T(re.search(r'data-i="supp_cta_t">(.*?)</span>', sp).group(1))
parts_sub = T(re.search(r'class="parts-sub"[^>]*>(.*?)</p>', sp, re.S).group(1))
pf = sec('performance')
reports = re.findall(r'(26-KOATMP-[\d · ]+\d)', T(pf))
ks = re.search(r'(KS B \d+ · KS X \d+)', T(pf)).group(1)
perf_models = T(re.search(r'※ 대상 모델: ([^<]+)', pf).group(1))
addr = T(re.search(r'data-i="con_addr">(.*?)</div>', S).group(1))
maps = re.findall(r'<a class="mb-(\w)" href="([^"]+)"[^>]*>(.*?)</a>', S)[:3]
fax = T(re.search(r'data-i="con_fax">(.*?)</div>', S).group(1))
mail = re.search(r'mailto:([^"]+)"', S).group(1)
tg = re.search(r'href="(https://t\.me/[^"]+)"[^>]*>([^<]+)<', S)
dls = [(T(n), T(d), h) for n, d, h in re.findall(r'class="dl-name"[^>]*>(.*?)</div>\s*<div class="dl-desc"[^>]*>(.*?)</div>.{0,600}?href="(downloads/[^"]+\.pdf)"', S, re.S)]
assert remote and supp and hist and parts and len(reports) == 2 and dls, (len(remote), len(supp), len(hist), len(parts), reports, dls)

CUT = {'7000plus': 'm_7000plus', '6000plus': 'm_6000plus', '5000master': 'm_5000master', '5000magic': 'm_5000magic', '2000b': 'm_2000star_b'}
LABEL = {k: ko(k) for k in ['hx_touch', 'hx_zones', 'hx_remote', 'hx_no1', 'hx_pid', 'hx_nutr', 'hx_prog', 'hx_direct', 'hx_mixing', 'hx_climate', 'hx_integ']}
byslug = {c['slug']: c for c in cards}

# ---- 화면 조각 ----
floor = ''.join(
    '<a class="unit" href="products/ko/{s}.html"><img src="images/sys/{f}.png" alt="{n}" width="320" height="320" fetchpriority="high"><span class="plate" translate="no"><b>{n}</b><small>{m}</small></span></a>'
    .format(s=s, f=f, n=e(byslug[s]['name']), m=e(byslug[s]['code'])) for s, f in CUT.items())

def specs(slug):
    return ''.join('<li><b>%s</b><span>%s</span></li>' % (e(v), e(LABEL.get(k, ''))) for v, k in hx.get(slug, []) if k != 'hx_no1')
GROUPS = [('0', ko('cat_n') or '양액공급기'), ('1', ko('cat_f') or '관비공급기'), ('2', ko('cat_e') or '복합환경제어')]
prows = ''
for cid, gname in GROUPS:
    rows = ''.join('''
      <li class="prow"><a href="products/ko/{slug}.html">
        <span class="pimg"><img src="{img}" alt="{name} {cat}" loading="lazy" width="400" height="300"{cls}></span>
        <span class="pbody"><span class="pmeta"><span class="pcode" translate="no">{code}</span>{bdg}</span>
          <span class="pname" translate="no">{name}</span><span class="pdesc">{desc}</span></span>
        <ul class="pspec">{specs}</ul><span class="pgo" aria-hidden="true">→</span></a></li>'''.format(
        slug=c['slug'], img=('images/sys/%s.png' % CUT[c['slug']]) if c['slug'] in CUT else c['img'],
        cls=' class="cut"' if c['slug'] in CUT else '', name=e(c['name']), cat=e(c['cat']), code=e(c['code']),
        bdg=('<span class="pbdg">%s</span>' % e(c['bdg'])) if c['bdg'] else '', desc=e(c['desc']), specs=specs(c['slug']))
        for c in cards if c['c'] == cid)
    prows += '<div class="pgroup"><h3 class="gname">%s <small>%d</small></h3><ul class="plist">%s</ul></div>' % (e(gname), sum(c['c'] == cid for c in cards), rows)

why = [('1995', '년부터', '국산 양액공급기를 직접 개발·제작'), ('17', '개국', 'Agrow 시리즈 수출'),
       ('4', '개 모델', '한국농업기술진흥원 성능시험·국가표준시험 완료'), ('부품', '', '소모품·교체 부품 자체 재고 보유'),
       ('ISO', '', '배관을 ISO 규격으로 자체 제작')]
whyh = ''.join('<li><b>%s<small>%s</small></b><span>%s</span></li>' % (e(a), e(b), e(c)) for a, b, c in why)
remh = ''.join('<li><b>%s</b><p>%s</p></li>' % (e(a), e(b)) for a, b in remote)
supph = ''.join('<li><span class="sn">%d</span><b>%s</b><p>%s</p></li>' % (i + 1, e(a), e(b)) for i, (a, b) in enumerate(supp))
partsh = ''.join('<div class="pgx"><h4>%s</h4><ul>%s</ul></div>' % (e(g), ''.join(
    '<li><img src="%s" alt="%s" loading="lazy" width="360" height="360"><b>%s</b>%s</li>' % (a, e(b), e(b), ('<span>%s</span>' % e(c)) if c else '') for a, b, c in items))
    for g, items in parts)
histh = ''.join('<li><b>%s</b><span>%s</span>%s</li>' % (e(y), e(t), ('<p>%s</p>' % e(d)) if d else '') for y, t, d in hist)
dlh = ''.join('<li><a href="%s" download><b>%s</b><span>%s</span><em>PDF</em></a></li>' % (h, e(n), e(d)) for n, d, h in dls)
maph = ''.join('<a href="%s" target="_blank" rel="noopener">%s</a>' % (h, T(t)) for _, h, t in maps)

CSS = r'''
:root{--cob:#17337A;--cob2:#0F2353;--pipe:#EDF0F2;--line:#D5DAE0;--ink:#0E1726;--t2:#3E4A5C;--mut:#5B6678;--drop:#007A4D;--drop2:#00A86B;--paper:#fff;
--mono:'IBM Plex Mono',ui-monospace,'SFMono-Regular',Menlo,Consolas,monospace;--disp:'Pretendard','Noto Sans KR',system-ui,sans-serif;--body:'Noto Sans KR','Pretendard',system-ui,sans-serif;--w:1200px}
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth;scroll-padding-top:72px;-webkit-text-size-adjust:100%}
body{font-family:var(--body);color:var(--ink);background:var(--paper);line-height:1.65;font-size:16px;-webkit-tap-highlight-color:rgba(0,122,77,.15);touch-action:manipulation}
a{color:inherit}img{display:block;max-width:100%;height:auto}ul,ol{list-style:none}
:focus-visible{outline:3px solid var(--drop2);outline-offset:3px;border-radius:4px}
.wrap{max-width:var(--w);margin:0 auto;padding:0 24px}
.skip{position:absolute;left:-999px;top:8px;background:#fff;padding:10px 14px;z-index:99}.skip:focus{left:8px}
h1,h2,h3{word-break:keep-all;font-family:var(--disp);font-weight:800;letter-spacing:-.03em;line-height:1.15;text-wrap:balance}
.eyebrow{font-family:var(--mono);font-size:12px;font-weight:600;letter-spacing:.1em;text-transform:uppercase;color:var(--cob)}
.sec{padding:96px 0}.sec h2{font-size:clamp(28px,3.6vw,44px);margin:10px 0 14px}.lead{color:var(--t2);max-width:640px}
.btn{display:inline-flex;align-items:center;gap:8px;min-height:48px;padding:0 22px;border-radius:6px;font-weight:700;font-size:15px;text-decoration:none;transition:background-color .15s,color .15s,border-color .15s}
.btn-go{background:var(--drop);color:#fff}.btn-go:hover{background:#00663F}
.btn-line{border:1.5px solid currentColor}
/* 상단 */
.top{position:sticky;top:0;z-index:50;background:rgba(255,255,255,.96);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
.top .wrap{display:flex;align-items:center;gap:28px;height:64px}
.logo{display:flex;align-items:center;gap:10px;text-decoration:none;font-family:var(--disp);font-weight:800;font-size:20px;letter-spacing:-.02em}
.logo small{display:block;font-size:10px;font-weight:700;color:var(--mut);letter-spacing:.02em;line-height:1}
.nav{display:flex;gap:22px;margin-left:auto}.nav a{text-decoration:none;font-size:14.5px;font-weight:600;color:var(--t2);padding:10px 0}.nav a:hover{color:var(--cob)}
.tel{font-family:var(--mono);font-weight:600;font-size:15px;text-decoration:none;background:var(--cob);color:#fff;border-radius:6px;padding:10px 14px;white-space:nowrap}
/* 첫 화면: 전시장 바닥 */
.hero{background:var(--cob);color:#fff;padding:72px 0 0;overflow:hidden;position:relative}
.hero::before{content:'';position:absolute;inset:0;background:linear-gradient(rgba(255,255,255,.05) 1px,transparent 1px) 0 0/100% 56px;pointer-events:none}
.hero .wrap{position:relative}
.hero .eyebrow{color:#BFD3FF}
.hero h1{font-size:clamp(36px,5.6vw,70px);margin:14px 0 18px;max-width:14em}
.hero h1 em{white-space:nowrap;font-style:normal;background:linear-gradient(transparent 64%,var(--drop2) 64%,var(--drop2) 90%,transparent 90%)}
.hero p{color:rgba(255,255,255,.82);max-width:560px;font-size:17px}
.cta{display:flex;flex-wrap:wrap;gap:10px;margin-top:28px}.hero .btn-line{color:#fff;border-color:rgba(255,255,255,.45)}.hero .btn-line:hover{background:rgba(255,255,255,.1)}
.floor{display:flex;align-items:flex-end;justify-content:space-between;gap:12px;margin-top:56px;padding:0 0 0;position:relative}
.floor::after{content:'';position:absolute;left:-50vw;right:-50vw;bottom:0;height:64px;background:linear-gradient(#DDE3EA,#C9D1DB);z-index:0}
.unit{position:relative;z-index:1;flex:1 1 0;display:flex;flex-direction:column;align-items:center;text-decoration:none;color:var(--ink);transition:transform .2s ease}
.unit img{height:clamp(130px,17vw,220px);width:auto;filter:drop-shadow(0 14px 14px rgba(5,12,32,.35))}
.unit:hover{transform:translateY(-6px)}
.plate{margin:10px 0 14px;background:linear-gradient(#FAFBFC,#E2E7ED);border:1px solid #AEB8C4;border-radius:3px;padding:5px 10px;text-align:center;line-height:1.25;box-shadow:inset 0 1px 0 #fff}
.plate b{display:block;font-size:13px;font-weight:700}.plate small{font-family:var(--mono);font-size:11px;color:var(--cob)}
/* 왜 */
.why{border-bottom:1px solid var(--line)}
.why ul{display:grid;grid-template-columns:repeat(5,1fr)}
.why li{padding:26px 18px 26px 0}.why li+li{padding-left:18px;border-left:1px solid var(--line)}
.why b{display:block;font-family:var(--mono);font-size:30px;font-weight:600;color:var(--cob);letter-spacing:-.02em;line-height:1.1;font-variant-numeric:tabular-nums}
.why b small{font-family:var(--body);font-size:14px;font-weight:700;margin-left:2px;color:var(--ink)}
.why span{display:block;margin-top:8px;font-size:14px;color:var(--t2);line-height:1.5}
/* 제품 목록 */
#products{background:var(--pipe)}
.pfilter{display:flex;gap:8px;flex-wrap:wrap;margin:26px 0 8px}
.pfilter button{font:inherit;font-size:14px;font-weight:700;min-height:44px;padding:0 16px;border-radius:6px;border:1.5px solid var(--line);background:#fff;color:var(--t2);cursor:pointer}
.pfilter button[aria-pressed="true"]{background:var(--ink);border-color:var(--ink);color:#fff}
.pgroup{margin-top:34px}.gname{font-size:20px;margin-bottom:12px}.gname small{font-family:var(--mono);font-size:13px;color:var(--mut);font-weight:600}
.plist{display:grid;gap:10px}
.prow a{display:grid;grid-template-columns:200px minmax(0,1fr) 300px 28px;gap:24px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:8px;padding:14px 22px 14px 14px;text-decoration:none;transition:border-color .15s,box-shadow .15s}
.prow a:hover{border-color:var(--cob);box-shadow:0 10px 30px rgba(14,23,38,.08)}
.pimg{background:#fff;border-radius:6px;aspect-ratio:4/3;display:flex;align-items:center;justify-content:center;overflow:hidden}
.pimg img{width:100%;height:100%;object-fit:contain}.pimg img.cut{padding:10px}
.pmeta{display:flex;align-items:center;gap:8px;margin-bottom:6px}
.pcode{font-family:var(--mono);font-size:12px;font-weight:600;color:var(--cob);background:linear-gradient(#FAFBFC,#E6EAEF);border:1px solid #BCC5CF;border-radius:3px;padding:1px 7px}
.pbdg{font-size:12px;font-weight:700;color:var(--drop)}
.pname{display:block;font-family:var(--disp);font-size:21px;font-weight:800;letter-spacing:-.02em;margin-bottom:4px}
.pdesc{display:block;word-break:keep-all;font-size:14px;color:var(--t2);line-height:1.6;word-break:keep-all}
.pspec{display:grid;gap:6px;border-left:1px solid var(--line);padding-left:20px}
.pspec li{display:grid;grid-template-columns:64px 1fr;gap:10px;align-items:baseline}
.pspec b{font-family:var(--mono);font-size:17px;font-weight:600;font-variant-numeric:tabular-nums}.pspec span{font-size:13px;color:var(--mut)}
.pgo{font-size:22px;color:var(--cob);transition:transform .15s}.prow a:hover .pgo{transform:translateX(4px)}
/* 시험 */
.koat{background:var(--cob2);color:#fff}
.koat .eyebrow{color:#BFD3FF}.koat .lead{color:rgba(255,255,255,.78)}
.kg{display:grid;grid-template-columns:repeat(3,1fr);gap:1px;background:rgba(255,255,255,.14);border:1px solid rgba(255,255,255,.14);border-radius:8px;overflow:hidden;margin-top:34px}
.kg>div{background:var(--cob2);padding:26px}
.kg h3{font-size:14px;font-weight:700;color:#BFD3FF;letter-spacing:0}
.kg strong{display:block;font-family:var(--disp);font-size:30px;margin:10px 0 8px}
.kg p{font-family:var(--mono);font-size:13px;color:rgba(255,255,255,.85)}
.knote{margin-top:16px;font-size:14px;color:rgba(255,255,255,.78)}
/* 원격 */
.rg{display:grid;grid-template-columns:1.1fr 1fr;gap:56px;align-items:center;margin-top:30px}
.rg ol{display:grid;gap:4px}.rg li{padding:16px 0;border-bottom:1px solid var(--line)}
.rg li b{font-size:17px}.rg li p{font-size:14.5px;color:var(--t2);margin-top:4px}
/* A/S */
#as{background:var(--pipe)}
.steps{display:grid;grid-template-columns:repeat(3,1fr);gap:0;margin-top:30px;counter-reset:s}
.steps li{position:relative;padding:0 28px 0 0}
.steps li+li{padding-left:28px;border-left:1px solid var(--line)}
.sn{display:inline-flex;width:34px;height:34px;border-radius:50%;background:var(--cob);color:#fff;font-family:var(--mono);font-weight:600;align-items:center;justify-content:center;margin-bottom:12px}
.steps b{display:block;font-size:18px;margin-bottom:6px}.steps p{font-size:14.5px;color:var(--t2)}
.ascta{margin-top:26px;font-size:15px}.ascta a{color:var(--drop);font-weight:700}
.parts{margin-top:56px}.parts h3{font-size:22px}.parts>p{color:var(--t2);font-size:14.5px;margin:6px 0 18px}
.pgx{display:grid;grid-template-columns:110px 1fr;gap:16px;padding:16px 0;border-top:1px solid var(--line)}
.pgx h4{font-size:14px;color:var(--cob)}
.pgx ul{display:grid;grid-template-columns:repeat(auto-fill,minmax(112px,1fr));gap:12px}
.pgx li{font-size:13px;line-height:1.4}.pgx img{background:#fff;border-radius:6px;border:1px solid var(--line);aspect-ratio:1;object-fit:contain;margin-bottom:6px}
.pgx li b{display:block;font-size:13px}.pgx li span{color:var(--mut);font-size:12px}
/* 회사 */
.cg{display:grid;grid-template-columns:1fr 1fr;gap:56px;align-items:start;margin-top:30px}
.cg img{border-radius:8px}.cg p{color:var(--t2);margin-bottom:12px}
.tl{display:flex;gap:0;overflow-x:auto;margin-top:44px;border-top:2px solid var(--ink);scroll-snap-type:x mandatory;overscroll-behavior-x:contain}
.tl li{flex:0 0 220px;padding:18px 20px 8px 0;scroll-snap-align:start}.tl li+li{padding-left:20px;border-left:1px solid var(--line)}
.tl b{display:block;font-family:var(--mono);font-size:24px;font-weight:600;color:var(--cob)}.tl span{display:block;font-weight:700;font-size:14.5px;margin:6px 0 4px}.tl p{font-size:13px;color:var(--t2)}
/* 자료·문의 */
.dl{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-top:26px}
.dl a{display:flex;flex-direction:column;gap:6px;min-height:100%;border:1px solid var(--line);border-radius:8px;padding:20px;text-decoration:none;transition:border-color .15s}
.dl a:hover{border-color:var(--cob)}.dl b{font-size:16px}.dl span{font-size:13.5px;color:var(--t2)}.dl em{font-style:normal;font-family:var(--mono);font-size:12px;color:var(--cob);margin-top:auto}
.more{margin-top:14px;font-size:14px;color:var(--t2)}.more a{color:var(--drop);font-weight:700}
#contact{background:var(--cob);color:#fff}#contact .eyebrow{color:#BFD3FF}
.big-tel{display:inline-block;font-family:var(--mono);font-weight:600;font-size:clamp(34px,6vw,64px);color:#fff;text-decoration:none;letter-spacing:-.02em;margin:8px 0 6px}
.cinfo{display:grid;grid-template-columns:repeat(4,1fr);gap:24px;margin-top:34px;border-top:1px solid rgba(255,255,255,.2);padding-top:26px}
.cinfo h3{font-size:13px;color:#BFD3FF;font-weight:700;letter-spacing:0;margin-bottom:6px}
.cinfo p,.cinfo a{font-size:15px;color:#fff}.cinfo p a{display:inline-block;padding:10px 0}.cinfo small{display:block;color:rgba(255,255,255,.72);font-size:13px}
.maps{display:flex;gap:8px;flex-wrap:wrap;margin-top:8px}.maps a{display:inline-flex;align-items:center;min-height:44px;font-size:13px;border:1px solid rgba(255,255,255,.35);border-radius:6px;padding:8px 10px;text-decoration:none}
#contact .cta .btn-go{background:#fff;color:var(--cob)}#contact .cta .btn-go:hover{background:#E6ECF8}
footer{background:var(--ink);color:rgba(255,255,255,.75);font-size:13px;padding:32px 0 96px}
footer .wrap{display:flex;flex-wrap:wrap;gap:12px 28px;justify-content:space-between}footer a{color:#fff}
.mbar{display:none}
@media (max-width:980px){
 .nav{display:none}.top .wrap{gap:12px}.tel{margin-left:auto}
 .why ul{grid-template-columns:1fr 1fr}.why li,.why li+li{padding:18px 12px 18px 0;border-left:0;border-top:1px solid var(--line)}
 .prow a{grid-template-columns:120px minmax(0,1fr) 20px;gap:14px;padding:12px}
 .pspec{grid-column:1/-1;grid-row:2;border-left:0;padding-left:0;border-top:1px solid var(--line);padding-top:10px;grid-template-columns:repeat(3,1fr)}
 .pspec li{grid-template-columns:1fr;gap:0}.pspec b{font-size:16px}.pspec span{font-size:12px;line-height:1.35}
 .pgo{grid-column:3;grid-row:1}
 .kg,.rg,.cg,.steps,.dl,.cinfo{grid-template-columns:1fr}.rg,.cg{gap:28px}
 .steps li,.steps li+li{padding:20px 0;border-left:0;border-top:1px solid var(--line)}
 .floor{overflow-x:auto;justify-content:flex-start;gap:20px;padding-bottom:0;scroll-snap-type:x mandatory}
 .unit{flex:0 0 46%;scroll-snap-align:center}
 .floor::after{left:0;right:auto;width:max(100%,calc(5 * 46% + 80px))}
 .pgx{grid-template-columns:1fr;gap:10px}
 .pgx ul{display:flex;overflow-x:auto;gap:10px;scroll-snap-type:x proximity;overscroll-behavior-x:contain;padding-bottom:6px}
 .pgx li{flex:0 0 104px;scroll-snap-align:start}
}
@media (max-width:600px){
 .sec{padding:64px 0}.wrap{padding:0 18px}
 .tel{font-size:14px;padding:10px 12px}
 .pdesc{display:none}.pname{font-size:17px}.prow a{grid-template-columns:96px minmax(0,1fr) 16px}
 .mbar{display:grid;grid-template-columns:1fr 1fr;position:fixed;left:0;right:0;bottom:0;z-index:60;background:#fff;border-top:1px solid var(--line);padding:8px 10px calc(8px + env(safe-area-inset-bottom));gap:8px}
 .mbar a{display:flex;align-items:center;justify-content:center;min-height:48px;border-radius:6px;font-weight:700;text-decoration:none;font-size:15px}
 .mbar .m1{background:var(--drop);color:#fff}.mbar .m2{background:var(--pipe);color:var(--ink)}
}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}*{transition:none!important}}
'''

PAGE = '''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>[시안 v7] 한가람농업개발 Agrow – 양액공급기·관비공급기 제조</title>
<meta name="theme-color" content="#17337A">
<link rel="icon" href="favicon.ico">
<link rel="stylesheet" href="fonts/pretendard/pretendard-subset.css">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@500;600&family=Noto+Sans+KR:wght@400;500;700&display=swap" rel="stylesheet">
<style>{css}</style>
</head>
<body>
<a class="skip" href="#main">본문으로 건너뛰기</a>
<header class="top"><div class="wrap">
  <a class="logo" href="#main" translate="no"><img src="favicons/icon-192.png" alt="" width="34" height="34" onerror="this.remove()"><span><small>한가람농업개발</small>Agrow</span></a>
  <nav class="nav" aria-label="주 메뉴"><a href="#products">제품</a><a href="#koat">시험 결과</a><a href="#remote">원격제어</a><a href="#as">A/S·부품</a><a href="#company">회사</a><a href="#downloads">자료실</a></nav>
  <a class="tel" href="tel:+82337475114">033-747-5114</a>
</div></header>
<main id="main">
<section class="hero"><div class="wrap">
  <p class="eyebrow">강원 원주 · 1995년부터</p>
  <h1>양액공급기,<br><em>직접 만들고</em> 직접 고칩니다</h1>
  <p>{hero_desc}</p>
  <div class="cta"><a class="btn btn-go" href="#products">제품 보기</a><a class="btn btn-line" href="tel:+82337475114">전화 상담 033-747-5114</a></div>
  <div class="floor" aria-label="대표 모델">{floor}</div>
</div></section>

<section class="why" aria-label="Agrow를 고르는 이유"><div class="wrap"><ul>{why}</ul></div></section>

<section class="sec" id="products"><div class="wrap">
  <p class="eyebrow">Products</p><h2>제품</h2>
  <p class="lead">양액공급기 7종, 관비공급기 2종, 복합환경제어기 1종입니다. 모델을 누르면 상세 사양을 볼 수 있습니다.</p>
  <div class="pfilter" role="group" aria-label="분류">
    <button type="button" aria-pressed="true" data-f="all">전체</button>{fbtns}
  </div>
  {prows}
</div></section>

<section class="sec koat" id="koat"><div class="wrap">
  <p class="eyebrow">Tested by KOAT</p><h2>{perf_t}</h2>
  <p class="lead">{perf_sub}</p>
  <div class="kg">
    <div><h3>농업기계 성능시험</h3><strong>시험 완료</strong><p>성적서 {r1}</p></div>
    <div><h3>농업기계 국가표준시험</h3><strong>시험 완료</strong><p>{ks}<br>성적서 {r2}</p></div>
    <div><h3>시험 기관</h3><strong>한국농업기술진흥원</strong><p>KOAT</p></div>
  </div>
  <p class="knote">대상 모델: <span translate="no">{perf_models}</span></p>
</div></section>

<section class="sec" id="remote"><div class="wrap">
  <p class="eyebrow">Remote control</p><h2>스마트폰과 PC로 원격 관리</h2>
  <div class="rg">
    <img src="images/remote_system.png" alt="스마트폰 앱과 PC 프로그램 화면" loading="lazy" width="1200" height="800">
    <div><ol>{remote}</ol><div class="cta"><a class="btn btn-go" href="index.html#downloads">앱·PC 프로그램 받기</a></div></div>
  </div>
</div></section>

<section class="sec" id="as"><div class="wrap">
  <p class="eyebrow">After-sales</p><h2>고장 나면 이렇게 처리합니다</h2>
  <ol class="steps">{supp}</ol>
  <p class="ascta">{supp_cta} <a href="#contact">연락처 보기</a></p>
  <div class="parts"><h3>교체 부품 · 소모품</h3><p>{parts_sub}</p>{parts}</div>
</div></section>

<section class="sec" id="company"><div class="wrap">
  <p class="eyebrow">Company</p><h2>1995년부터 원주에서 만듭니다</h2>
  <div class="cg"><div>{about}</div><img src="images/agrow_company.jpg" alt="한가람농업개발 원주 본사" loading="lazy" width="900" height="436"></div>
  <ol class="tl" aria-label="연혁">{hist}</ol>
</div></section>

<section class="sec" id="downloads"><div class="wrap">
  <p class="eyebrow">Downloads</p><h2>자료실</h2>
  <ul class="dl">{dl}</ul>
  <p class="more">앱(APK)과 PC 프로그램은 <a href="index.html#downloads">기존 자료실</a>에서 받으세요. 비밀번호가 필요합니다.</p>
</div></section>

<section class="sec" id="contact"><div class="wrap">
  <p class="eyebrow">Contact</p><h2>제품 문의 · 견적</h2>
  <a class="big-tel" href="tel:+82337475114">033-747-5114</a>
  <div class="cta"><a class="btn btn-go" href="index.html#contact">문의 양식 쓰기</a></div>
  <div class="cinfo">
    <div><h3>주소</h3><p>{addr}</p><div class="maps">{maps}</div></div>
    <div><h3>전화 · 팩스</h3><p><a href="tel:+82337475114">033-747-5114</a></p><small>{fax}</small></div>
    <div><h3>이메일 · 텔레그램</h3><p><a href="mailto:{mail}">{mail}</a></p><p><a href="{tgh}" target="_blank" rel="noopener">{tgn}</a></p></div>
    <div><h3>A/S 시간</h3><p>{as_h}</p><small>{as_h2}</small></div>
  </div>
</div></section>
</main>
<footer><div class="wrap"><span>© 1995–2026 한가람농업개발 (Agrow)</span><span>{addr}</span><a href="privacy.html">개인정보처리방침</a></div></footer>
<nav class="mbar" aria-label="빠른 연락"><a class="m1" href="tel:+82337475114">전화 033-747-5114</a><a class="m2" href="#contact">문의하기</a></nav>
<script>
(function(){{var bs=[].slice.call(document.querySelectorAll('.pfilter button')),gs=[].slice.call(document.querySelectorAll('.pgroup'));
bs.forEach(function(b){{b.addEventListener('click',function(){{bs.forEach(function(x){{x.setAttribute('aria-pressed',x===b)}});var f=b.dataset.f;
gs.forEach(function(g,i){{g.hidden=!(f==='all'||String(i)===f)}})}})}})}})();
</script>
</body></html>'''
fbtns = ''.join('<button type="button" aria-pressed="false" data-f="%s">%s</button>' % (cid, e(n)) for cid, n in GROUPS)
out = PAGE.format(css=CSS, hero_desc=e(T(ko('hero_desc').replace('<br>', ' ').replace('\\n', ' '))) or '1995년부터 시설원예·스마트팜 농가에 양액공급기와 관비기를 공급합니다.',
    floor=floor, why=whyh, fbtns=fbtns, prows=prows, perf_t=e(ko('perf_t')), perf_sub=e(ko('perf_sub')), r1=reports[0], r2=reports[1], ks=ks,
    perf_models=e(perf_models), remote=remh, supp=supph, supp_cta=e(supp_cta), parts_sub=e(parts_sub), parts=partsh,
    about=''.join('<p>%s</p>' % e(x) for x in about), hist=histh, dl=dlh, addr=e(addr), maps=maph, fax=e(fax), mail=mail,
    tgh=tg.group(1), tgn=e(tg.group(2)), as_h=e(ko('con_as') or '평일 09:00–18:00'), as_h2=e(ko('con_as2') or ''))
open(os.path.join(ROOT, 'v7.html'), 'w', encoding='utf-8').write(out)
print('v7.html', len(out), '| cards', len(cards), 'remote', len(remote), 'supp', len(supp), 'hist', len(hist), 'parts groups', len(parts), 'dl', len(dls))
