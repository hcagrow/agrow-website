#!/usr/bin/env python3
"""디자인 시안 v9 (테스트 사이트 전용, 한국어)
사용: python3 _tools/build_v9.py
- v7a 첫 화면(회사 소개 문장, 1995·17개국 같은 사실, 대표 모델 사진)에 v8의 '펼친 카탈로그' 보기를 합친 안.
- 2026-12-15 평가에서 나온 v8의 약점을 고침: 첫 제목이 회사가 아니라 화면 사용법을 말함, 공지 띠 없음,
  'PC 한 대로 통합 관리' 설명 문장 없음, 교체 부품을 옛 페이지로 보냄.
- 문구·사양·사진은 index.html에서 읽음(build_v7.py 읽기 부분, build_v8.py 화면 조각 재사용).
  새 문구는 첫 화면 제목(v7a와 같은 시안 문구)과 제품 구역 안내 문장뿐.
- 카탈로그 미리보기는 v8/cat/을 같이 씀. v9.html은 build_release.py가 공식 업로드본에서 뺌."""
import os, json, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V8 = os.path.join(ROOT, '_tools', 'build_v8.py')
src = open(V8, encoding='utf-8').read().split('\nout = PAGE_HTML.format(')[0]
ns = {'__file__': V8, '__name__': 'v8read'}
exec(src, ns)
g = ns['g']; e = html.escape; ko = ns['ko']; T = ns['T']
P, first, CUT, cards = ns['P'], ns['first'], ns['CUT'], ns['cards']
byslug = {c['slug']: c for c in cards}

# 첫 화면 대표 모델(배경을 뺀 사진이 있는 5개) — 누르면 아래 카탈로그 보기에서 그 모델이 열림
floor = ''.join(
    '<a class="unit" href="#{s}" data-go="{s}"><img src="images/sys/{f}.png" alt="{n}" width="320" height="320" fetchpriority="high">'
    '<span class="plate" translate="no"><b>{n}</b><small>{m}</small></span></a>'
    .format(s=s, f=f, n=e(byslug[s]['name']), m=e(byslug[s]['code'])) for s, f in CUT.items())
# 사실 띠 (v7a와 같음. 근거: index.html 연혁·수출·KOAT·A/S s2_d·제품 설명 'ISO규격 자체제작')
why = [('1995', '년부터', '국산 양액공급기를 직접 개발·제작'), ('17', '개국', 'Agrow 시리즈 수출'),
       ('4', '개 모델', '한국농업기술진흥원 성능시험·국가표준시험 완료'), ('부품', '', '소모품·교체 부품 자체 재고 보유'),
       ('ISO', '', '배관을 ISO 규격으로 자체 제작')]
whyh = ''.join('<li><b>%s<small>%s</small></b><span>%s</span></li>' % (e(a), e(b), e(c)) for a, b, c in why)
# 교체 부품 (지금 사이트의 A/S 구역 목록)
partsh = ''.join('<div class="pgx"><h4>%s</h4><ul>%s</ul></div>' % (e(gn), ''.join(
    '<li><img src="%s" alt="%s" loading="lazy" width="360" height="360"><b>%s</b>%s</li>' % (a, e(b), e(b), ('<span>%s</span>' % e(c)) if c else '')
    for a, b, c in items)) for gn, items in g['parts'])
nparts = sum(len(items) for _, items in g['parts'])
cnt = {gid: sum(p['g'] == gid for p in P) for gid in '012'}
hero_desc = e(T(ko('hero_desc').replace('<br>', ' ').replace('\\n', ' ').replace('\n', ' ')))

CSS = ns['CSS'] + r'''
/* v9: 공지 띠 */
.ntc{position:sticky;top:0;z-index:45;background:var(--ink);color:#fff;font-size:14px;line-height:1.45}
.ntc .w{display:flex;align-items:center;gap:12px;min-height:44px}
.ntc b{color:#00E5A0;flex:0 0 auto}.ntc span{flex:1;padding:6px 0}
.ntc a{color:#00E5A0;font-weight:700;text-decoration:underline;text-underline-offset:.15em;margin-left:8px;display:inline-block;padding:12px 0}
.ntc button{background:none;border:0;color:#fff;min-width:44px;min-height:44px;cursor:pointer;font-size:16px}
body.has-ntc .top{top:var(--nh,44px)}body.has-ntc .list{top:calc(82px + var(--nh,44px))}
/* v9: 첫 화면 (v7a 밝은 바탕) */
.hero{background:var(--bg);padding:64px 0 0;overflow:hidden}
.hero .lab{font-size:13px}
.hero h1{font-size:clamp(34px,5.2vw,64px);margin:12px 0 16px;max-width:14em}
.hero h1 em{font-style:normal;white-space:nowrap;text-decoration:underline;text-decoration-color:var(--or);text-decoration-thickness:.14em;text-underline-offset:.14em;text-decoration-skip-ink:none}
.hero p.d{color:var(--t2);font-size:17px;max-width:34em}
.cta{display:flex;flex-wrap:wrap;align-items:center;gap:10px 14px;margin-top:26px}
.cta .btn{min-height:48px;padding:0 22px}
.cta .usr{font-size:14.5px;font-weight:700;color:var(--t2);text-decoration:none;padding:12px 2px;border-bottom:2px solid var(--or)}
.cta .usr:hover{color:var(--ink)}
.floor{display:flex;align-items:flex-end;justify-content:space-between;gap:12px;margin-top:48px;position:relative}
.floor::after{content:'';position:absolute;left:-50vw;right:-50vw;bottom:0;height:60px;background:#DCE2E9;z-index:0}
.unit{position:relative;z-index:1;flex:1 1 0;display:flex;flex-direction:column;align-items:center;text-decoration:none;color:var(--ink)}
.unit img{height:clamp(130px,16vw,210px);width:auto;filter:drop-shadow(0 12px 12px rgba(12,26,46,.22))}
.unit .plate{margin:10px 0 12px;text-align:center;line-height:1.25;padding:5px 10px}
.unit .plate b{display:block;font-family:var(--disp);font-size:13px}.unit .plate small{font-size:12px;color:var(--t2)}
.unit:hover .plate{border-color:var(--go)}
/* v9: 사실 띠 */
.why{background:#fff;border-bottom:1px solid var(--line)}
.why ul{display:grid;grid-template-columns:repeat(5,1fr)}
.why li{padding:24px 18px 24px 0}.why li+li{padding-left:18px;border-left:1px solid var(--line)}
.why b{display:block;font-family:var(--num);font-size:28px;font-weight:700;letter-spacing:-.02em;line-height:1.1;font-variant-numeric:tabular-nums}
.why b small{font-family:var(--body);font-size:14px;font-weight:700;margin-left:2px}
.why span{display:block;margin-top:6px;font-size:14px;color:var(--t2);line-height:1.5}
/* v9: 제품 구역 머리 */
.phead{padding:72px 0 22px}.phead h2{font-size:clamp(26px,3vw,38px);margin:6px 0 8px}.phead p{color:var(--t2);max-width:62ch}
/* v9: 교체 부품 */
.parts{margin-top:40px;border:1px solid var(--line);border-radius:8px;background:#fff}
.parts summary{cursor:pointer;list-style:none;display:flex;align-items:center;justify-content:space-between;gap:12px;padding:16px 20px;min-height:56px;font-weight:700;font-size:16px}
.parts summary::-webkit-details-marker{display:none}
.parts summary::after{content:'+';font-size:22px;color:var(--go);line-height:1}.parts[open] summary::after{content:'−'}
.parts summary small{font-weight:600;font-size:13.5px;color:var(--mut);margin-left:8px}
.parts .in{padding:4px 20px 20px;display:grid;gap:18px}
.pgx{display:grid;grid-template-columns:120px 1fr;gap:16px;align-items:start}
.pgx h4{font-size:14px;color:var(--t2);padding-top:6px}
.pgx ul{display:grid;grid-template-columns:repeat(auto-fill,minmax(112px,1fr));gap:12px}
.pgx li{font-size:13px;line-height:1.35}.pgx img{border-radius:6px;border:1px solid var(--line);margin-bottom:6px;aspect-ratio:1;object-fit:cover}
.pgx li b{display:block;font-size:13.5px}.pgx li span{color:var(--mut);font-size:12.5px}
.sysl{color:var(--t2);max-width:62ch;margin-top:-2px}
.grp h3 small{font-size:12px}.logo{min-height:44px}.logo small{font-size:12px}
footer a{display:inline-block;padding:12px 0}
@media (max-width:980px){
 .why ul{grid-template-columns:1fr 1fr}.why li,.why li+li{padding:16px 12px 16px 0;border-left:0;border-top:1px solid var(--line)}
 .floor{overflow-x:auto;justify-content:flex-start;gap:18px;scroll-snap-type:x mandatory;overscroll-behavior-x:contain}
 .unit{flex:0 0 44%;scroll-snap-align:center}
 .floor::after{left:0;right:auto;width:max(100%,calc(5 * 44% + 80px))}
 .pgx{grid-template-columns:1fr;gap:8px}
 .pgx ul{display:flex;overflow-x:auto;gap:10px;scroll-snap-type:x proximity;overscroll-behavior-x:contain;padding-bottom:6px}
 .pgx li{flex:0 0 104px;scroll-snap-align:start}
}
@media (max-width:560px){
 .hero{padding-top:36px}.hero p.d{font-size:16px}.cta .btn{flex:1 1 auto}
 .why li:last-child{grid-column:1/-1}
 .ntc{font-size:13px}.ntc .w{min-height:0;gap:8px}.ntc span{padding:8px 0}.ntc a{padding:4px 0;margin-left:4px}
 .phead{padding:52px 0 16px}.parts summary{padding:14px 16px}.parts .in{padding:4px 16px 16px}
}
'''

PAGE = ns['PAGE_HTML']
def rep(old, new):
    global PAGE
    assert PAGE.count(old) == 1, old[:60]
    PAGE = PAGE.replace(old, new)

rep('<title>[시안 v8] Agrow 제품 설명과 카탈로그 · 한가람농업개발</title>', '<title>[시안 v9] 한가람농업개발 Agrow 양액공급기·관비공급기</title>')
# 공지 띠: 머리 위 (notice.json이 show일 때만 보임)
rep('<header class="top">', '<div class="ntc" id="ntc" role="status" hidden><div class="w"><b>공지</b><span id="ntcT"></span><button type="button" aria-label="공지 닫기">✕</button></div></div>\n<header class="top">')
# 첫 화면: v8의 안내 줄 → 회사 소개 + 대표 모델 + 사실 띠
i0 = PAGE.index('<section class="intro">'); i1 = PAGE.index('</section>', i0) + len('</section>')
PAGE = PAGE[:i0] + '''<section class="hero"><div class="w">
 <p class="lab">강원 원주 · 1995년부터</p>
 <h1>양액공급기,<br><em>직접 만들고</em> 직접 고칩니다</h1>
 <p class="d">{hero_desc}</p>
 <div class="cta"><a class="btn go" href="#products">제품과 카탈로그 보기</a><a class="btn line" href="tel:+82337475114">전화 상담 033-747-5114</a><a class="usr" href="#users">쓰고 계신 분: A/S·자료실</a></div>
 <div class="floor" aria-label="대표 모델">{floor}</div>
</div></section>
<section class="why" aria-label="Agrow를 고르는 이유"><div class="w"><ul>{whyh}</ul></div></section>''' + PAGE[i1:]
# 제품 구역 머리
rep('<section id="products" aria-label="제품과 카탈로그"><div class="w viewer">',
    '<section id="products" aria-labelledby="pT"><div class="w phead"><p class="lab">제품</p><h2 id="pT">제품과 카탈로그</h2>'
    '<p>양액공급기 {n0}종, 관비공급기 {n1}종, 복합환경제어기 {n2}종입니다. 모델을 고르면 설명·주요 사양과 그 모델의 카탈로그 원본 페이지가 함께 바뀝니다.</p></div>'
    '<div class="w viewer">')
rep('<img id="vImg" src="{img}" alt="{name}" width="400" height="300" fetchpriority="high"{cut}>', '<img id="vImg" src="{img}" alt="{name}" width="400" height="300" loading="lazy"{cut}>')
# 원격 관리: 지금 사이트의 'PC 한 대로 통합 관리' 설명 문장
rep('<h2>스마트폰으로 보고, 여러 대를 PC 한 대로</h2>', '<h2>스마트폰으로 보고, 여러 대를 PC 한 대로</h2><p class="sysl">{sys_d}</p>')
# A/S: 교체 부품을 이 페이지 안에서
rep(' · <a href="index.html#support">교체 부품 목록</a></p></div>', ' · <a href="#parts">교체 부품 보기</a></p></div>')
rep('''  <div><h3>앱·PC 프로그램</h3><ul class="dl">{dlh}</ul></div>
 </div>''', '''  <div><h3>앱·PC 프로그램</h3><ul class="dl">{dlh}</ul></div>
 </div>
 <details class="parts" id="parts"><summary><span>교체 부품<small>{nparts}종 · 자체 재고 보유</small></span></summary><div class="in">{partsh}</div></details>''')
rep('<a class="skip" href="#products">제품 보기로 건너뛰기</a>', '<a class="skip" href="#top">본문으로 건너뛰기</a>')
# 스크립트: 첫 화면 모델 → 카탈로그 보기, 공지 띠, #parts 열기
rep("var h=location.hash.slice(1);if(h&&P.some(function(x){{return x.slug===h}})){{show(h,false)}}",
    "var h=location.hash.slice(1);if(h&&P.some(function(x){{return x.slug===h}})){{show(h,false)}}\n"
    "[].forEach.call(document.querySelectorAll('[data-go]'),function(a){{a.addEventListener('click',function(ev){{ev.preventDefault();show(a.dataset.go,true);$('products').scrollIntoView();var b=btns.filter(function(x){{return x.dataset.s===a.dataset.go}})[0];if(b)b.focus({{preventScroll:true}})}})}});\n"
    "function openParts(){{if(location.hash==='#parts')$('parts').open=true}}openParts();addEventListener('hashchange',openParts);\n"
    "[].forEach.call(document.querySelectorAll('a[href=\"#parts\"]'),function(a){{a.addEventListener('click',function(){{$('parts').open=true}})}});\n"
    "(function(){{if(location.hostname!=='agrow.hpagrow.com')return;window.ntcOld=true;var el=$('ntc'),T=$('ntcT');"
    "el.querySelector('b').textContent='안내';T.textContent='이 주소는 테스트용 사이트입니다. 공식 홈페이지는 www.agrow.co.kr 입니다.';"
    "var a=document.createElement('a');var pa=location.pathname;a.href='https://www.agrow.co.kr'+(/^\\/(index\\.html)?$/.test(pa)?pa+location.search:'/');a.textContent='공식 홈페이지 www.agrow.co.kr 로 이동';T.appendChild(a);"
    "el.querySelector('button').hidden=true;el.hidden=false;document.body.classList.add('has-ntc');"
    "function fit(){{var h=el.offsetHeight;document.body.style.setProperty('--nh',h+'px');document.documentElement.style.scrollPaddingTop=(76+h)+'px'}}fit();addEventListener('resize',fit)}})();\n"
    "(function(){{if(window.ntcOld)return;var el=$('ntc');fetch('notice.json',{{cache:'no-store'}}).then(function(r){{return r.json()}}).then(function(N){{if(!N||!N.show||!N.ko)return;"
    "var d=new Date(),ds=d.getFullYear()+'-'+('0'+(d.getMonth()+1)).slice(-2)+'-'+('0'+d.getDate()).slice(-2);if((N.start&&ds<N.start)||(N.end&&ds>N.end))return;"
    "var id='ntc:'+(N.start||'')+N.ko.slice(0,20);try{{if(localStorage.getItem('ag-ntc')===id)return}}catch(e){{}}"
    "$('ntcT').textContent=N.ko;el.hidden=false;document.body.classList.add('has-ntc');document.body.style.setProperty('--nh',el.offsetHeight+'px');el.querySelector('button').onclick=function(){{el.hidden=true;document.body.classList.remove('has-ntc');try{{localStorage.setItem('ag-ntc',id)}}catch(e){{}}}}}}).catch(function(){{}})}})();")

out = PAGE.format(css=CSS, logo=ns['LOGO'], listh=ns['listh'], img=first['img'], cut=' class="cut"' if first['cut'] else '',
    name=e(first['name']), cat=e(first['cat']), code=e(first['code']), bdg=e(first['bdg']), bdgh='' if first['bdg'] else ' hidden',
    desc=e(first['desc']), specs=ns['spec_html'](first), slug=first['slug'], page=first['page'],
    s1=e(ns['size']('downloads/agrow_catalog.pdf')), s2=e(ns['size']('downloads/agreen_catalog.pdf')), s3=e(ns['size']('downloads/agrow_intro_1page.pdf')),
    book=ns['book'], remh=ns['remh'], units=ns['units'], perf_t=e(ko('perf_t')), perf_sub=e(ko('perf_sub')), r1=g['reports'][0], r2=g['reports'][1], ks=g['ks'],
    perf_models=e(g['perf_models']), supph=ns['supph'], supp_cta=e(g['supp_cta']), dlh=ns['dlh'], about=''.join('<p>%s</p>' % e(x) for x in g['about']),
    histh=ns['histh'], fax=e(g['fax']), addr=e(g['addr']), maps=ns['maph'], mail=g['mail'], tgh=g['tg'].group(1), tgn=e(g['tg'].group(2)),
    pjson=json.dumps(P, ensure_ascii=False).replace('</', '<\\/'),
    hero_desc=hero_desc, floor=floor, whyh=whyh, n0=cnt['0'], n1=cnt['1'], n2=cnt['2'], sys_d=e(ko('sys_d')), nparts=nparts, partsh=partsh)
open(os.path.join(ROOT, 'v9.html'), 'w', encoding='utf-8').write(out)
print('v9.html', len(out), '| products', len(P), '| parts', nparts)

# --apply: 테스트 사이트 첫 화면(index.html)을 v9로 바꿈 (2026-12-15 사용자 요청 "v9으로 적용해봐")
# - 지금까지의 홈페이지는 index_old.html로 남김(비밀번호 자료실·문의 양식·10개 언어는 그쪽에서 씀)
# - 머리(head)의 검색·공유·방문 통계 설정은 지금 index.html에서 가져옴(언어별 주소 hreflang은 v9가 한국어뿐이라 뺌)
# - <!--DRAFT-V9--> 표시가 있으면 build_release.py가 공식 업로드본을 만들지 않음
import sys, re
if '--apply' in sys.argv:
    OLD = os.path.join(ROOT, 'index_old.html')
    if not os.path.exists(OLD):
        raise SystemExit('index_old.html이 없습니다. 먼저 지금 index.html을 index_old.html로 복사하세요.')
    old = open(OLD, encoding='utf-8').read()
    head = old[old.index('<meta name="robots"'):old.index('<link rel="preconnect" href="https://fonts.googleapis.com">')]
    head = re.sub(r'<link rel="alternate" hreflang="[^"]+" href="[^"]+">\n', '', head)
    head = head.replace('<script src="js/logo-fit.js" defer></script>\n', '')
    head = re.sub(r'<meta name="theme-color" content="[^"]+">', '<meta name="theme-color" content="#FFFFFF">', head)
    assert '<!--TEST-ONLY-->' in head and 'js/ga.js' in head and 'application/ld+json' in head, '머리 설정을 못 찾음'
    a = out
    i0 = a.index('<meta name="viewport"'); i1 = a.index('<link rel="stylesheet" href="fonts/pretendard/pretendard-subset.css">')
    a = a[:i0] + head + a[i1:]
    a = a.replace('<!doctype html>', '<!doctype html><!--DRAFT-V9-->', 1)
    for x, y in [('index.html#downloads', 'index_old.html#downloads'), ('index.html#contact', 'index_old.html#contact')]:
        assert x in a, x; a = a.replace(x, y)
    a = a.replace('<a href="privacy.html">개인정보처리방침</a>', '<a href="privacy.html">개인정보처리방침</a><a href="index_old.html">이전 홈페이지 보기</a>', 1)
    assert a.count('<meta name="robots"') == 1 and 'noindex,nofollow' not in a
    open(os.path.join(ROOT, 'index.html'), 'w', encoding='utf-8').write(a)
    print('index.html ← v9 적용', len(a))
