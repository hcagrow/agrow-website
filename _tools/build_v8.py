#!/usr/bin/env python3
"""디자인 시안 v8 (새 설계, 테스트 사이트 전용, 한국어)
사용: python3 _tools/build_v8.py
- 지금 홈페이지의 용도 4가지(제품 설명·사양 / 카탈로그·앱·PC 프로그램 받기 / 신뢰 근거 / 문의·A/S)를 기준으로 새로 짠 한 장짜리 시안.
- 서명 요소: 모델을 고르면 웹 설명·주요 사양과 그 모델의 실제 카탈로그 페이지가 나란히 바뀌는 '펼친 카탈로그' 보기.
- 문구·사양·사진은 index.html에서 읽어 옴(build_v7.py의 읽기 부분 재사용). 새 문구는 첫 화면 제목·안내 문장뿐(시안 문구).
- 카탈로그 미리보기 이미지는 v8/ 폴더에 줄여서 만듦. v8.html, v8/는 build_release.py가 공식 업로드본에서 뺌."""
import os, re, json, html
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V7 = os.path.join(ROOT, '_tools', 'build_v7.py')
ns = {'__file__': V7, '__name__': 'v7read'}
exec(open(V7, encoding='utf-8').read().split('# ---- 화면 조각 ----')[0], ns)
g = ns; e = html.escape; ko = g['ko']; T = g['T']
cards, hx, remote, supp, hist, about = g['cards'], g['hx'], g['remote'], g['supp'], g['hist'], g['about']
CUT, LABEL = g['CUT'], g['LABEL']
S = g['S']

# 카탈로그 페이지 ↔ 모델 (catalog_images, 2026-12-15 페이지 제목으로 확인)
PAGE = {'7000plus': 'k_p03', '6000plus': 'k_p04', '7000': 'k_p05', '6000': 'k_p06', '5000master': 'k_p07',
        '5000magic': 'k_p08', '2000b': 'k_p09', '2000a': 'k_p10', 'perfect': 'p3', 'aplus': 'g3'}
BOOK = ['k_front', 'k_intro', 'k_p01', 'k_p02', 'k_p03', 'k_p04', 'k_p05', 'k_p06', 'k_p07', 'k_p08', 'k_p09', 'k_p10', 'k_back']
os.makedirs(os.path.join(ROOT, 'v8', 'cat'), exist_ok=True)
for pid in set(BOOK) | set(PAGE.values()) | {'g2'}:
    dst = os.path.join(ROOT, 'v8', 'cat', pid + '.jpg')
    if not os.path.exists(dst):
        im = Image.open(os.path.join(ROOT, 'catalog_images', pid + '.jpg')).convert('RGB')
        im.thumbnail((560, 800)); im.save(dst, quality=78, optimize=True)

# 자료실 목록
seg = S[S.index('id="downloads"'):]; seg = seg[:seg.index('</section>')]
dls = []
for m in re.finditer(r'<div class="dl-card[^"]*"[^>]*>(.*?)</a>', seg, re.S):
    b = m.group(1)
    name = T((re.search(r'class="dl-name"[^>]*>(.*?)</div>', b, re.S) or [0, ''])[1]).replace(' NEW', '')
    desc = T((re.search(r'class="dl-desc"[^>]*>(.*?)</div>', b, re.S) or [0, ''])[1])
    meta = T((re.search(r'class="dl-meta"[^>]*>(.*?)</div>', b, re.S) or [0, ''])[1])
    href = (re.search(r'href="([^"#][^"]*)"', b) or [0, ''])[1]
    dls.append(dict(name=name, desc=desc, meta=meta, href=href, pw='data-pw' in b))
assert len(dls) >= 6, dls

GROUPS = [('0', ko('cat_n') or '양액공급기'), ('1', ko('cat_f') or '관비공급기'), ('2', ko('cat_e') or '복합환경제어')]
P = []
for c in cards:
    s = c['slug']
    P.append(dict(slug=s, g=c['c'], cat=c['cat'], name=c['name'], code=c['code'], bdg=c['bdg'], desc=c['desc'],
                  img=('images/sys/%s.png' % CUT[s]) if s in CUT else c['img'], cut=s in CUT,
                  page=PAGE[s], specs=[[v, LABEL.get(k, '')] for v, k in hx.get(s, []) if k != 'hx_no1']))
first = next(p for p in P if p['slug'] == '7000plus')

listh = ''
for gid, gname in GROUPS:
    items = ''.join('<li><button type="button" class="mdl" data-s="{s}" aria-pressed="{on}"><b translate="no">{n}</b><span translate="no">{c}</span></button></li>'
                    .format(s=p['slug'], n=e(p['name']), c=e(p['code']), on='true' if p is first else 'false') for p in P if p['g'] == gid)
    listh += '<div class="grp"><h3>%s <small>%d</small></h3><ul>%s</ul></div>' % (e(gname), sum(p['g'] == gid for p in P), items)

def spec_html(p):
    return ''.join('<li><b>%s</b><span>%s</span></li>' % (e(v), e(l)) for v, l in p['specs'])

book = ''.join('<li><button type="button" class="pg" data-full="catalog_images/{i}.jpg" data-i="{n}"><img src="v8/cat/{i}.jpg" alt="양액공급기 카탈로그 {n}쪽" loading="lazy" width="280" height="399"><span>{n}</span></button></li>'
               .format(i=i, n=n + 1) for n, i in enumerate(BOOK))
dlh = ''.join('<li><div><b>{n}</b><span>{d}</span><small>{m}</small></div>{a}</li>'.format(
    n=e(d['name']), d=e(d['desc']), m=e(d['meta']),
    a=('<a class="btn line" href="index.html#downloads">자료실에서 받기<small>비밀번호</small></a>' if d['pw'] or not d['href']
       else '<a class="btn line" href="%s" download>내려받기</a>' % d['href'])) for d in dls if not d['href'].endswith('.pdf'))
remh = ''.join('<li><b>%s</b><p>%s</p></li>' % (e(a), e(b)) for a, b in remote)
supph = ''.join('<li><span class="n">%d</span><b>%s</b><p>%s</p></li>' % (i + 1, e(a), e(b)) for i, (a, b) in enumerate(supp))
histh = ''.join('<li><b>%s</b><span>%s</span></li>' % (e(y), e(t)) for y, t, d in hist)
units = ''.join('<li><img src="images/sys/%s.png" alt="%s" loading="lazy" width="320" height="320"><span translate="no">%s</span></li>'
                % (CUT[s], e(n), e(n)) for s, n in [('7000plus', 'Agrow-7000 Plus'), ('6000plus', 'Agrow-6000 Plus'), ('5000master', 'Agrow-5000 Master'), ('5000magic', 'Agrow-5000 Magic'), ('2000b', 'Agrow-2000 Star')])
maph = ''.join('<a href="%s" target="_blank" rel="noopener">%s</a>' % (h, T(t)) for _, h, t in g['maps'])

CSS = r'''
:root{--bg:#F4F6F9;--pn:#fff;--ink:#0C1A2E;--t2:#3D5068;--mut:#56657A;--line:#D9DFE6;--go:#007A4D;--go2:#00663F;--deco:#00C87A;--leaf:#00A86B;--or:#E8892B;
--disp:'Pretendard','Noto Sans KR',system-ui,sans-serif;--body:'Noto Sans KR','Pretendard',system-ui,sans-serif;--num:'Inter','Pretendard',system-ui,sans-serif}
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth;scroll-padding-top:76px}
body{word-break:keep-all;overflow-wrap:anywhere;font-family:var(--body);color:var(--ink);background:var(--bg);line-height:1.65;-webkit-tap-highlight-color:rgba(0,122,77,.15);touch-action:manipulation}
::selection{background:#CDEFE0}
a{color:inherit}img{display:block;max-width:100%;height:auto}ul,ol{list-style:none}button{font:inherit;color:inherit}
:focus-visible{outline:3px solid var(--go);outline-offset:3px;border-radius:4px}
.w{max-width:1240px;margin:0 auto;padding:0 28px}
.skip{position:absolute;left:-999px;top:8px;background:#fff;padding:10px 14px;z-index:99}.skip:focus{left:8px}
h1,h2,h3{font-family:var(--disp);font-weight:800;letter-spacing:-.03em;line-height:1.2;word-break:keep-all;text-wrap:balance}
.lab{font-size:13px;font-weight:700;color:var(--go);letter-spacing:.02em}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:6px;min-height:46px;padding:0 18px;border-radius:6px;font-weight:700;font-size:15px;text-decoration:none;border:1.5px solid transparent;cursor:pointer;transition:background-color .15s,border-color .15s,color .15s;white-space:nowrap}
.btn.go{background:var(--go);color:#fff}.btn.go:hover{background:var(--go2)}
.btn.line{border-color:var(--line);background:#fff;color:var(--ink)}.btn.line:hover{border-color:var(--go);color:var(--go)}
.btn small{font-size:12px;font-weight:600;color:var(--mut)}
/* 머리 */
.top{position:sticky;top:0;z-index:40;background:#fff;border-bottom:1px solid var(--line)}
.top .w{display:flex;align-items:center;gap:26px;height:66px}
.logo{display:flex;align-items:center;gap:10px;text-decoration:none}
.logo svg{flex:0 0 auto}.logo span{font-family:var(--disp);font-weight:800;font-size:20px;line-height:1}.logo small{display:block;font-size:10.5px;font-weight:700;color:var(--t2);margin-bottom:3px}
.nav{display:flex;gap:20px;margin-left:auto}.nav a{text-decoration:none;font-size:14.5px;font-weight:600;color:var(--t2);padding:12px 0}.nav a:hover{color:var(--go)}
.tel{font-family:var(--num);font-weight:700;font-size:15px;text-decoration:none;color:#fff;background:var(--go);border-radius:6px;padding:11px 14px;white-space:nowrap;font-variant-numeric:tabular-nums}
/* 첫 줄 */
.intro{padding:30px 0 20px}
.intro .w{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:36px;align-items:end}
.intro h1{font-size:clamp(28px,3vw,40px);margin:6px 0 10px}
.intro h1 em{font-style:normal;color:var(--go)}
.intro p{color:var(--t2);max-width:60ch}
.paths{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.paths a{display:block;background:#fff;border:1px solid var(--line);border-radius:8px;padding:14px 16px;text-decoration:none}
.paths a:hover{border-color:var(--go)}
.paths b{display:block;font-size:15px}.paths span{display:block;font-size:13px;color:var(--t2);line-height:1.5;margin-top:2px}
.paths .k{border-left:4px solid var(--go)}.paths .u{border-left:4px solid var(--or)}
/* 펼친 카탈로그 보기 */
.viewer{display:grid;grid-template-columns:250px minmax(0,1fr);gap:18px;padding-bottom:64px}
.list{background:#fff;border:1px solid var(--line);border-radius:8px;padding:8px;align-self:start;position:sticky;top:82px}
.grp h3{font-size:13px;color:var(--mut);font-weight:700;letter-spacing:0;padding:10px 10px 6px}.grp h3 small{font-family:var(--num)}
.mdl{display:flex;flex-direction:column;align-items:flex-start;width:100%;text-align:left;background:none;border:0;border-radius:6px;padding:9px 10px 9px 12px;cursor:pointer;border-left:3px solid transparent;min-height:44px}
.mdl b{font-size:14.5px;font-weight:700}.mdl span{font-family:var(--num);font-size:12px;color:var(--mut);font-variant-numeric:tabular-nums}
.mdl:hover{background:var(--bg)}
.mdl[aria-pressed="true"]{background:#E7F4EE;border-left-color:var(--go)}.mdl[aria-pressed="true"] b{color:var(--go)}
.spread{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr);background:#fff;border:1px solid var(--line);border-radius:8px;overflow:hidden}
.web{padding:22px 26px;display:flex;flex-direction:column;gap:12px;border-right:1px solid var(--line)}
.photo{aspect-ratio:16/10;max-height:330px;display:flex;align-items:center;justify-content:center;background:#fff}
.photo img{max-height:100%;width:auto;object-fit:contain}.photo img.cut{padding:12px 24px}
.meta{display:flex;align-items:center;gap:8px;flex-wrap:wrap;font-size:13px;color:var(--t2)}
.plate{font-family:var(--num);font-weight:700;font-size:12px;color:var(--ink);border:1px solid #C2CAD4;border-radius:3px;padding:2px 8px;background:#fff;font-variant-numeric:tabular-nums}
.bdg{font-size:12px;font-weight:700;color:#9A4F0C;background:#FCEFE2;border-radius:3px;padding:2px 8px}
.web h2{font-size:clamp(26px,2.6vw,34px)}
.web p.d{color:var(--t2);word-break:keep-all;max-width:62ch}
.specs{display:grid;grid-template-columns:repeat(3,1fr);border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.specs li{padding:12px 12px 12px 0}.specs li+li{padding-left:14px;border-left:1px solid var(--line)}
.specs b{display:block;font-family:var(--num);font-size:22px;font-weight:700;line-height:1.2;font-variant-numeric:tabular-nums}.specs span{font-size:12.5px;color:var(--mut);line-height:1.35;display:block}
.acts{display:flex;gap:8px;flex-wrap:wrap;margin-top:auto}
.book{background:#EEF1F5;padding:22px;display:flex;flex-direction:column;gap:10px;align-items:center;justify-content:center}
.book .lab{align-self:flex-start;color:var(--t2)}
.book button{background:none;border:0;cursor:zoom-in;padding:0}
.book img{width:100%;max-width:300px;border-radius:2px;box-shadow:0 2px 6px rgba(12,26,46,.12),0 12px 28px rgba(12,26,46,.12)}
.book .hint{font-size:13px;color:var(--mut)}
/* 공통 구역 */
.sec{padding:84px 0}.sec h2{font-size:clamp(26px,3vw,38px);margin:6px 0 10px}.sec .lead{color:var(--t2);max-width:62ch}
.white{background:#fff}
/* 카탈로그 */
.cats{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin-top:28px}
.cat{display:grid;grid-template-columns:120px 1fr;gap:16px;align-items:start;background:#fff;border:1px solid var(--line);border-radius:8px;padding:16px}
.cat img{border-radius:2px;box-shadow:0 2px 8px rgba(12,26,46,.14)}
.cat b{display:block;font-size:16.5px}.cat small{display:block;font-family:var(--num);font-size:12.5px;color:var(--mut);margin:2px 0 10px}
.cat .acts{flex-direction:column;align-items:stretch}
.strip{display:flex;gap:12px;overflow-x:auto;margin-top:26px;padding-bottom:10px;scroll-snap-type:x proximity;overscroll-behavior-x:contain}
.strip li{flex:0 0 120px;scroll-snap-align:start}
.pg{background:none;border:0;cursor:zoom-in;width:100%;text-align:center;padding:0}
.pg img{border-radius:2px;box-shadow:0 1px 4px rgba(12,26,46,.16)}.pg span{font-family:var(--num);font-size:12px;color:var(--mut)}
/* 원격 관리 */
.rg{display:grid;grid-template-columns:1fr 1.1fr;gap:48px;align-items:center;margin-top:26px}
.rg ol li{padding:14px 0;border-bottom:1px solid var(--line)}.rg ol b{font-size:16.5px}.rg ol p{font-size:14.5px;color:var(--t2)}
.sysd{background:var(--bg);border-radius:8px;padding:22px}
.sysd .hub{display:grid;grid-template-columns:1fr 1.4fr 1fr;align-items:end;gap:10px;text-align:center;font-size:13px;color:var(--t2)}
.sysd .hub img{margin:0 auto 6px;max-height:110px;width:auto}
.sysd .hub b{display:block;color:var(--ink);font-size:14px}
.sysd .units{display:grid;grid-template-columns:repeat(5,1fr);gap:8px;margin-top:16px;padding-top:16px;border-top:2px dashed #C9D2DC}
.sysd .units li{text-align:center;font-size:12px;color:var(--t2);line-height:1.3}.sysd .units img{background:#fff;border-radius:6px;padding:6px;margin-bottom:6px}
/* 시험 */
.koat{background:var(--ink);color:#fff}.koat .lab{color:#00E5A0}.koat .lead{color:rgba(255,255,255,.8)}
.kg{display:grid;grid-template-columns:repeat(3,1fr);gap:1px;background:rgba(255,255,255,.16);border:1px solid rgba(255,255,255,.16);border-radius:8px;overflow:hidden;margin-top:26px}
.kg>div{background:var(--ink);padding:22px}.kg h3{font-size:13.5px;font-weight:700;color:#A9BBD0;letter-spacing:0}
.kg strong{display:block;font-family:var(--disp);font-size:26px;margin:8px 0 6px}.kg p{font-family:var(--num);font-size:13px;color:rgba(255,255,255,.86)}
.knote{margin-top:14px;font-size:14px;color:rgba(255,255,255,.8)}
/* 쓰고 계신 분 */
.ug{display:grid;grid-template-columns:1fr 1.25fr;gap:40px;margin-top:26px;align-items:start}
.steps li{display:grid;grid-template-columns:36px 1fr;column-gap:12px;padding:14px 0;border-bottom:1px solid var(--line)}
.steps .n{grid-row:span 2;width:30px;height:30px;border-radius:50%;background:var(--go);color:#fff;font-family:var(--num);font-weight:700;display:flex;align-items:center;justify-content:center;font-size:14px}
.steps b{font-size:16px}.steps p{font-size:14px;color:var(--t2)}
.more{margin-top:14px;font-size:14.5px}.more a{color:var(--go);font-weight:700}
.dl li{display:flex;align-items:center;justify-content:space-between;gap:16px;padding:14px 0;border-bottom:1px solid var(--line)}
.dl li b{display:block;font-size:15.5px}.dl li span{display:block;font-size:13.5px;color:var(--t2);line-height:1.5}.dl li small{font-family:var(--num);font-size:12.5px;color:var(--mut)}
.dl .btn{min-height:44px;font-size:14px;flex-direction:column;gap:0;line-height:1.2}
/* 회사 */
.cg{display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:center;margin-top:24px}
.cg img{border-radius:8px}.cg p{color:var(--t2);margin-bottom:10px}
.tl{display:flex;overflow-x:auto;margin-top:34px;border-top:2px solid var(--ink);overscroll-behavior-x:contain}
.tl li{flex:0 0 190px;padding:14px 16px 6px 0}.tl li+li{padding-left:16px;border-left:1px solid var(--line)}
.tl b{display:block;font-family:var(--num);font-size:20px;color:var(--go);font-variant-numeric:tabular-nums}.tl span{font-size:14px;font-weight:600;word-break:keep-all}
/* 문의 */
.con{display:grid;grid-template-columns:1fr 1.2fr;gap:40px;margin-top:22px;align-items:start}
.bigtel{display:inline-block;font-family:var(--num);font-weight:800;font-size:clamp(34px,4.6vw,54px);text-decoration:none;color:var(--ink);letter-spacing:-.02em;font-variant-numeric:tabular-nums}
.ci{display:grid;grid-template-columns:1fr 1fr;gap:18px 24px}
.ci h3{font-size:13px;font-weight:700;color:var(--mut);letter-spacing:0;margin-bottom:4px}.ci p,.ci a{font-size:15px}.ci small{display:block;color:var(--mut);font-size:13px}
.ci p a{display:inline-block;padding:8px 0}
.maps{display:flex;gap:6px;flex-wrap:wrap;margin-top:6px}.maps a{display:inline-flex;align-items:center;min-height:44px;font-size:13px;border:1px solid var(--line);border-radius:6px;padding:0 10px;text-decoration:none;background:#fff}
footer{background:var(--ink);color:rgba(255,255,255,.75);font-size:13px;padding:30px 0 100px}footer .w{display:flex;flex-wrap:wrap;gap:10px 26px;justify-content:space-between}footer a{color:#fff}
/* 크게 보기 */
.lb{position:fixed;inset:0;z-index:80;background:rgba(12,26,46,.88);display:none;align-items:center;justify-content:center;padding:56px 16px 16px;overscroll-behavior:contain}
.lb[open],.lb.on{display:flex}
.lb img{max-height:100%;max-width:min(100%,900px);width:auto;background:#fff}
.lb .x,.lb .pv,.lb .nx{position:absolute;background:#fff;border:0;border-radius:6px;min-width:44px;min-height:44px;font-size:20px;font-weight:700;cursor:pointer}
.lb .x{top:10px;right:12px}.lb .pv{left:12px;top:50%}.lb .nx{right:12px;top:50%}
.mbar{display:none}
@media (max-width:1060px){.nav{display:none}.tel{margin-left:auto}.intro .w{grid-template-columns:1fr}}
@media (max-width:900px){
 .viewer{grid-template-columns:1fr}
 .list{position:static;padding:6px;display:flex;overflow-x:auto;gap:4px;overscroll-behavior-x:contain}
 .grp{display:flex;align-items:center;gap:4px;flex:0 0 auto}.grp h3{padding:0 6px;white-space:nowrap}.grp ul{display:flex;gap:4px}
 .mdl{white-space:nowrap;border-left:0;border-bottom:3px solid transparent}.mdl[aria-pressed="true"]{border-bottom-color:var(--go)}
 .spread{grid-template-columns:1fr}.web{border-right:0;border-bottom:1px solid var(--line)}
 .cats,.kg,.rg,.ug,.cg,.con{grid-template-columns:1fr}
 .book img{max-width:260px}
}
@media (max-width:560px){
 .w{padding:0 16px}.intro{padding:22px 0 14px}.paths a{padding:10px 12px}.paths span{font-size:12px}
 .web{padding:18px 16px}.specs b{font-size:19px}
 .sec{padding:60px 0}.cat{grid-template-columns:90px 1fr}.ci{grid-template-columns:1fr}
 .sysd .units{grid-template-columns:repeat(3,1fr)}
 .dl li{flex-direction:column;align-items:stretch}
 .mbar{display:grid;grid-template-columns:1fr 1fr;gap:8px;position:fixed;left:0;right:0;bottom:0;z-index:60;background:#fff;border-top:1px solid var(--line);padding:8px 10px calc(8px + env(safe-area-inset-bottom))}
 .mbar a{display:flex;align-items:center;justify-content:center;min-height:48px;border-radius:6px;font-weight:700;text-decoration:none}
 .mbar .a{background:var(--go);color:#fff}.mbar .b{background:var(--bg)}
}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}*{transition:none!important}}
'''

LOGO = '<svg viewBox="0 0 64 64" width="38" height="38" aria-hidden="true"><rect width="64" height="64" rx="15" fill="#00A86B"/><path d="M32 9C32 9 15 29 15 40.5A17 17 0 0 0 49 40.5C49 29 32 9 32 9Z" fill="#fff"/><path d="M32 52C32 44 33 37 41 31C40 40 37 45 32 47" fill="#00A86B"/><path d="M32 52C32 46 30.5 41 24.5 37.5C25 43 27.5 46.5 32 48" fill="#E8892B"/></svg>'
pdf = {d['href']: d for d in dls if d['href'].endswith('.pdf')}
def size(h): return (pdf.get(h) or {}).get('meta', 'PDF')

PAGE_HTML = '''<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>[시안 v8] Agrow 제품 설명과 카탈로그 · 한가람농업개발</title>
<meta name="theme-color" content="#FFFFFF"><link rel="icon" href="favicon.ico">
<link rel="stylesheet" href="fonts/pretendard/pretendard-subset.css">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@600;700;800&family=Noto+Sans+KR:wght@400;500;700&display=swap" rel="stylesheet">
<style>{css}</style></head><body>
<a class="skip" href="#products">제품 보기로 건너뛰기</a>
<header class="top"><div class="w">
 <a class="logo" href="#top" translate="no">{logo}<span><small>한가람농업개발</small>Agrow</span></a>
 <nav class="nav" aria-label="주 메뉴"><a href="#products">제품</a><a href="#catalog">카탈로그</a><a href="#remote">원격 관리</a><a href="#koat">시험 결과</a><a href="#users">A/S·자료실</a><a href="#company">회사</a><a href="#contact">문의</a></nav>
 <a class="tel" href="tel:+82337475114">033-747-5114</a>
</div></header>
<main id="top">
<section class="intro"><div class="w">
 <div><p class="lab">Agrow 양액공급기 · 관비공급기 · 복합환경제어기</p>
  <h1>모델을 고르면 <em>설명과 카탈로그</em>가 함께 펼쳐집니다</h1>
  <p>1995년부터 원주에서 만든 Agrow 10개 모델의 웹 설명, 주요 사양, 카탈로그 원본 페이지를 한 화면에서 봅니다.</p></div>
 <div class="paths">
  <a class="k" href="#products"><b>제품을 찾는 분</b><span>모델 설명·카탈로그·견적 문의</span></a>
  <a class="u" href="#users"><b>쓰고 계신 분</b><span>앱·PC 프로그램, A/S·부품</span></a>
 </div>
</div></section>

<section id="products" aria-label="제품과 카탈로그"><div class="w viewer">
 <nav class="list" aria-label="모델 목록">{listh}</nav>
 <article class="spread" aria-live="polite">
  <div class="web">
   <div class="photo"><img id="vImg" src="{img}" alt="{name}" width="400" height="300" fetchpriority="high"{cut}></div>
   <div class="meta"><span id="vCat">{cat}</span><span class="plate" id="vCode" translate="no">{code}</span><span class="bdg" id="vBdg"{bdgh}>{bdg}</span></div>
   <h2 id="vName" translate="no">{name}</h2>
   <p class="d" id="vDesc">{desc}</p>
   <ul class="specs" id="vSpecs">{specs}</ul>
   <div class="acts"><a class="btn go" id="vMore" href="products/ko/{slug}.html">상세 사양 보기</a><a class="btn line" href="tel:+82337475114">전화 문의</a><a class="btn line" href="#catalog">카탈로그 전체</a></div>
  </div>
  <div class="book"><p class="lab">카탈로그 원본 페이지</p>
   <button type="button" id="vPageBtn" data-full="catalog_images/{page}.jpg" aria-label="카탈로그 페이지 크게 보기"><img id="vPage" src="v8/cat/{page}.jpg" alt="{name} 카탈로그 페이지" width="330" height="470"></button>
   <p class="hint">누르면 크게 볼 수 있습니다</p></div>
 </article>
</div></section>

<section class="sec white" id="catalog"><div class="w">
 <p class="lab">카탈로그</p><h2>카탈로그를 넘겨 보거나 내려받기</h2>
 <div class="cats">
  <div class="cat"><img src="v8/cat/k_front.jpg" alt="양액공급기 카탈로그 표지" loading="lazy" width="120" height="171"><div><b>양액공급기 카탈로그</b><small>{s1}</small><div class="acts"><a class="btn go" href="catalog.html">넘겨 보기</a><a class="btn line" href="downloads/agrow_catalog.pdf" download>PDF 받기</a></div></div></div>
  <div class="cat"><img src="v8/cat/g2.jpg" alt="A⁺-green 복합환경제어 카탈로그 표지" loading="lazy" width="120" height="171"><div><b translate="no">A⁺-green 카탈로그</b><small>{s2}</small><div class="acts"><a class="btn line" href="downloads/agreen_catalog.pdf" download>PDF 받기</a></div></div></div>
  <div class="cat"><img src="v8/cat/k_intro.jpg" alt="제품 소개 1페이지" loading="lazy" width="120" height="171"><div><b>제품 소개 1페이지</b><small>{s3}</small><div class="acts"><a class="btn line" href="downloads/agrow_intro_1page.pdf" download>PDF 받기</a></div></div></div>
 </div>
 <ol class="strip" aria-label="양액공급기 카탈로그 전체 페이지">{book}</ol>
</div></section>

<section class="sec" id="remote"><div class="w">
 <p class="lab">원격 관리</p><h2>스마트폰으로 보고, 여러 대를 PC 한 대로</h2>
 <div class="rg"><ol>{remh}</ol>
  <div class="sysd" aria-label="통합 관리 구성"><div class="hub">
   <div><img src="images/sys/phone.png" alt="" loading="lazy" width="120" height="200"><b>모바일 앱</b>스마트폰 제어</div>
   <div><img src="images/sys/pc.png" alt="" loading="lazy" width="300" height="220"><b>통합관리 PC</b>한 화면에서 전체 확인</div>
   <div><img src="images/sys/server.png" alt="" loading="lazy" width="120" height="120"><b>서버 연결 A/S</b>본사 서버로 점검·지원</div></div>
   <ul class="units">{units}</ul></div>
 </div>
</div></section>

<section class="sec koat" id="koat"><div class="w">
 <p class="lab">공인 시험</p><h2>{perf_t}</h2><p class="lead">{perf_sub}</p>
 <div class="kg"><div><h3>농업기계 성능시험</h3><strong>시험 완료</strong><p>성적서 {r1}</p></div>
 <div><h3>농업기계 국가표준시험</h3><strong>시험 완료</strong><p>{ks}<br>성적서 {r2}</p></div>
 <div><h3>시험 기관</h3><strong>한국농업기술진흥원</strong><p>KOAT</p></div></div>
 <p class="knote">대상 모델: <span translate="no">{perf_models}</span></p>
</div></section>

<section class="sec white" id="users"><div class="w">
 <p class="lab">쓰고 계신 분</p><h2>A/S와 자료실</h2>
 <div class="ug">
  <div><h3>고장이 나면</h3><ol class="steps">{supph}</ol><p class="more">{supp_cta} <a href="#contact">연락처 보기</a> · <a href="index.html#support">교체 부품 목록</a></p></div>
  <div><h3>앱·PC 프로그램</h3><ul class="dl">{dlh}</ul></div>
 </div>
</div></section>

<section class="sec" id="company"><div class="w">
 <p class="lab">회사</p><h2>1995년부터 원주에서 만듭니다</h2>
 <div class="cg"><div>{about}</div><img src="images/agrow_company.jpg" alt="한가람농업개발 원주 본사" loading="lazy" width="900" height="436"></div>
 <ol class="tl" aria-label="연혁">{histh}</ol>
</div></section>

<section class="sec white" id="contact"><div class="w">
 <p class="lab">문의</p><h2>제품 문의 · 견적 · A/S</h2>
 <div class="con"><div><a class="bigtel" href="tel:+82337475114">033-747-5114</a><p class="lead">평일 09:00–18:00 · {fax}</p><div class="acts" style="margin-top:14px"><a class="btn go" href="index.html#contact">문의 양식 쓰기</a></div></div>
  <div class="ci"><div><h3>주소</h3><p>{addr}</p><div class="maps">{maps}</div></div>
   <div><h3>이메일 · 텔레그램</h3><p><a href="mailto:{mail}">{mail}</a></p><p><a href="{tgh}" target="_blank" rel="noopener">{tgn}</a></p></div></div></div>
</div></section>
</main>
<footer><div class="w"><span>COPYRIGHT © 1995–2026 한가람농업개발 (Agrow)</span><span>{addr}</span><a href="privacy.html">개인정보처리방침</a></div></footer>
<nav class="mbar" aria-label="빠른 연락"><a class="a" href="tel:+82337475114">전화 033-747-5114</a><a class="b" href="#catalog">카탈로그</a></nav>
<div class="lb" id="lb" role="dialog" aria-modal="true" aria-label="카탈로그 페이지 크게 보기"><button type="button" class="x" aria-label="닫기">×</button><button type="button" class="pv" aria-label="이전 쪽">‹</button><img alt=""><button type="button" class="nx" aria-label="다음 쪽">›</button></div>
<script>
var P={pjson};
(function(){{
var $=function(i){{return document.getElementById(i)}},btns=[].slice.call(document.querySelectorAll('.mdl'));
function esc(s){{return String(s).replace(/[&<>"]/g,function(c){{return {{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}}[c]}})}}
function show(slug,push){{var p=P.filter(function(x){{return x.slug===slug}})[0];if(!p)return;
 btns.forEach(function(b){{b.setAttribute('aria-pressed',b.dataset.s===slug)}});
 var im=$('vImg');im.src=p.img;im.alt=p.name;im.className=p.cut?'cut':'';
 $('vCat').textContent=p.cat;$('vCode').textContent=p.code;$('vName').textContent=p.name;$('vDesc').textContent=p.desc;
 var bd=$('vBdg');bd.textContent=p.bdg;bd.hidden=!p.bdg;
 $('vSpecs').innerHTML=p.specs.map(function(s){{return '<li><b>'+esc(s[0])+'</b><span>'+esc(s[1])+'</span></li>'}}).join('');
 $('vMore').href='products/ko/'+p.slug+'.html';
 $('vPage').src='v8/cat/'+p.page+'.jpg';$('vPage').alt=p.name+' 카탈로그 페이지';$('vPageBtn').dataset.full='catalog_images/'+p.page+'.jpg';
 if(push)try{{history.replaceState(null,'','#'+p.slug)}}catch(e){{}}}}
btns.forEach(function(b){{b.addEventListener('click',function(){{show(b.dataset.s,true)}})}});
var h=location.hash.slice(1);if(h&&P.some(function(x){{return x.slug===h}})){{show(h,false)}}
var lb=$('lb'),li=lb.querySelector('img'),gal=[],gi=0,back=null;
function open(list,i,from){{gal=list;gi=i;back=from;li.src=gal[gi];lb.classList.add('on');lb.querySelector('.x').focus();
 lb.querySelector('.pv').hidden=lb.querySelector('.nx').hidden=gal.length<2}}
function close(){{lb.classList.remove('on');li.src='';if(back)back.focus()}}
function step(d){{gi=(gi+d+gal.length)%gal.length;li.src=gal[gi]}}
$('vPageBtn').addEventListener('click',function(){{open([this.dataset.full],0,this)}});
var pages=[].slice.call(document.querySelectorAll('.pg'));
pages.forEach(function(b,i){{b.addEventListener('click',function(){{open(pages.map(function(x){{return x.dataset.full}}),i,b)}})}});
lb.querySelector('.x').addEventListener('click',close);lb.querySelector('.pv').addEventListener('click',function(){{step(-1)}});lb.querySelector('.nx').addEventListener('click',function(){{step(1)}});
lb.addEventListener('click',function(e){{if(e.target===lb)close()}});
document.addEventListener('keydown',function(e){{if(!lb.classList.contains('on'))return;if(e.key==='Escape')close();if(e.key==='ArrowLeft')step(-1);if(e.key==='ArrowRight')step(1)}});
}})();
</script></body></html>'''

out = PAGE_HTML.format(css=CSS, logo=LOGO, listh=listh, img=first['img'], cut=' class="cut"' if first['cut'] else '',
    name=e(first['name']), cat=e(first['cat']), code=e(first['code']), bdg=e(first['bdg']), bdgh='' if first['bdg'] else ' hidden',
    desc=e(first['desc']), specs=spec_html(first), slug=first['slug'], page=first['page'],
    s1=e(size('downloads/agrow_catalog.pdf')), s2=e(size('downloads/agreen_catalog.pdf')), s3=e(size('downloads/agrow_intro_1page.pdf')),
    book=book, remh=remh, units=units, perf_t=e(ko('perf_t')), perf_sub=e(ko('perf_sub')), r1=g['reports'][0], r2=g['reports'][1], ks=g['ks'],
    perf_models=e(g['perf_models']), supph=supph, supp_cta=e(g['supp_cta']), dlh=dlh, about=''.join('<p>%s</p>' % e(x) for x in about),
    histh=histh, fax=e(g['fax']), addr=e(g['addr']), maps=maph, mail=g['mail'], tgh=g['tg'].group(1), tgn=e(g['tg'].group(2)),
    pjson=json.dumps(P, ensure_ascii=False).replace('</', '<\\/'))
open(os.path.join(ROOT, 'v8.html'), 'w', encoding='utf-8').write(out)
print('v8.html', len(out), '| products', len(P), '| downloads', len(dls), '| catalog pages', len(BOOK))
