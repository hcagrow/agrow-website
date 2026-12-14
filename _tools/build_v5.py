#!/usr/bin/env python3
"""디자인 시안 v5 만들기 (테스트 사이트 전용)
사용: python3 _tools/build_v5.py
- index.html을 복사해 v5.html을 만들고, 겉모습(색·글꼴·배치)만 바꿉니다.
- 내용·10개 언어·스크립트는 index.html 것을 그대로 씁니다. index.html을 고친 뒤 다시 실행하면 시안에도 반영됩니다.
- 검색 제외(noindex)이고, build_release.py가 공식 업로드본에서 v5.html을 뺍니다."""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
s = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()

def sub1(old, new, txt):
    assert txt.count(old) >= 1, old[:60]
    return txt.replace(old, new, 1)

# 1) 머리: 제목 표시, 검색 제외
s = re.sub(r'<title>', '<title>[시안 v5] ', s, count=1)
s = re.sub(r'<meta name="robots"[^>]*>(<!--TEST-ONLY-->)?\n?', '', s)
s = sub1('<head>', '<head>\n<meta name="robots" content="noindex,nofollow">', s)

# 2) 연혁 옆 기술 항목을 회사 소개 아래 띠로 이동
m = re.search(r'\n    <div class="rv tech-l"[^>]*>.*?\n    </div>', s, re.S)
tech = m.group(0)
s = s.replace(tech, '', 1)
tech = tech.replace('<div class="rv tech-l" style="display:flex;flex-direction:column;gap:14px">', '<div class="rv v5-tech">', 1)
a = s.index('id="about"'); b = s.index('</section>', a)
s = s[:b] + tech.strip('\n') + '\n' + s[b:]

# 3) 제품 카드: 배경을 지운 기계 사진이 있는 모델은 그 사진 사용
CUT = {'7000plus': 'm_7000plus', '6000plus': 'm_6000plus', '5000master': 'm_5000master',
       '5000magic': 'm_5000magic', '2000b': 'm_2000star_b'}
def card(m):
    blk = m.group(0); slug = re.search(r'data-slug="([^"]+)"', blk).group(1)
    if slug in CUT:
        def img(t):
            t = t.group(0)
            t = re.sub(r'src="images/agrow_[^"]+"', 'src="images/sys/%s.png"' % CUT[slug], t)
            t = re.sub(r'width="\d+"', 'width="320"', t); t = re.sub(r'height="\d+"', 'height="320"', t)
            return t.replace('<img ', '<img class="v5cut" ', 1)
        blk = re.sub(r'<img[^>]*>', img, blk, count=1)
    return blk
s, n = re.subn(r'<div class="pc" data-c="\d"><a class="ci"[^>]*>(?:(?!<img).)*<img[^>]*>', card, s, flags=re.S)
assert n == 10, n
# 숨김 처리된 연혁 항목(특허)은 시안에서 빼서 격자 칸 맞춤
s, n = re.subn(r'\n      <div class="hist-item" data-patent>.*?\n      </div>', '', s, count=1, flags=re.S)
assert n == 1

CSS = r'''
<style id="v5">
/* ===== 시안 v5: 온실 녹색 · 종이색 바탕 · 굵은 제목 ===== */
[data-theme="light"]{--bg:#F6F4EE;--bg2:#EDE9DE;--bg3:#FFFFFF;--nav:rgba(246,244,238,.92);--bdr:rgba(20,40,28,.12);--t1:#14281C;--t2:#45554A;--t3:#7E8981;--acc:#1F7A45;--acc2:#1F7A45;--acc-d:#B9E26A;--card:#FFFFFF;--input:#EDE9DE;--foot:#0F2519;--foot-t:rgba(255,255,255,.66);--stat:#14281C;--tog:#14281C;--badge:#14281C;--badge-t:#fff;--tag:#1F7A45;--gl:rgba(20,40,28,.04);--div:rgba(20,40,28,.1);--sh:0 1px 2px rgba(20,40,28,.05),0 10px 28px rgba(20,40,28,.07);--sh-lg:0 22px 54px rgba(20,40,28,.14)}
[data-theme="dark"]{--bg:#0C1610;--bg2:#111E16;--bg3:#16261C;--nav:rgba(12,22,16,.94);--bdr:rgba(185,226,106,.14);--t1:#ECF2E9;--t2:#A3B3A6;--t3:#6E8073;--acc:#B9E26A;--acc2:#8CC63F;--acc-d:#B9E26A;--card:#111E16;--input:#0C1610;--foot:#08110C;--tog:#B9E26A;--badge:#B9E26A;--badge-t:#0C1610;--tag:#B9E26A;--gl:rgba(185,226,106,.05);--div:rgba(185,226,106,.12)}
.hero h1,.sec-t,.cn,.hist-year,.h-stat-n,.perf-val{font-family:'Pretendard','Noto Sans KR',sans-serif!important}
.sec{padding:clamp(72px,9vw,128px) 5%}
.sec-t{font-size:clamp(30px,4.2vw,54px);font-weight:800;letter-spacing:-.035em!important;line-height:1.1}
.ey-t{font-size:12px;font-weight:800;letter-spacing:.16em;text-transform:uppercase;color:var(--acc)}
.ey-line{width:28px;height:3px;background:var(--acc);border-radius:2px}
/* 첫 화면: 짙은 녹색 */
.hero{background:#0F2519}
.hero::before{opacity:.28;filter:saturate(.6)}
.hero::after,[data-theme="dark"] .hero::after{background:linear-gradient(90deg,#0F2519 0%,rgba(15,37,25,.93) 45%,rgba(15,37,25,.7) 100%)!important}
.hero::selection{background:#B9E26A}
.hero .kicker{background:rgba(185,226,106,.12);border-color:rgba(185,226,106,.35)}
.hero .kicker span,.hero .kicker{color:#B9E26A}.hero .kicker-dot{background:#B9E26A}
.hero h1{color:#fff;font-weight:800;letter-spacing:-.045em!important}
.hero h1 .hl{color:#B9E26A}
.hero-desc{color:rgba(255,255,255,.74)!important}
.hero .btn-fill{background:#B9E26A!important;color:#0F2519!important;box-shadow:none}
.hero .btn-ghost{border-color:rgba(255,255,255,.32)!important;color:#fff!important}
.hero-stats{border-top-color:rgba(255,255,255,.16)}.h-stat{border-right-color:rgba(255,255,255,.16)}
.h-stat-n{color:#fff!important;font-size:38px!important}.h-stat-n span{color:#B9E26A}
.h-stat-l{color:rgba(255,255,255,.6)!important}
.hx-loc{color:rgba(255,255,255,.6)!important}
.hx-card{border-radius:12px!important;box-shadow:0 30px 80px rgba(0,0,0,.38)!important}
.hx-name{background:#0F2519!important}
.hx-tabs button{background:rgba(255,255,255,.06)!important;border-color:rgba(255,255,255,.2)!important;color:rgba(255,255,255,.85)!important}
.hx-tabs button.on{background:#B9E26A!important;border-color:#B9E26A!important;color:#0F2519!important}
/* 회사 소개 아래 기술 띠 */
.v5-tech{display:grid;grid-template-columns:repeat(3,1fr);gap:0;margin-top:56px;border-top:2px solid var(--t1)}
.v5-tech .pt{display:block;background:none;border:0;border-radius:0;padding:22px 24px 6px 0}
.v5-tech .pt+.pt{padding-left:24px;border-left:1px solid var(--bdr)}
.v5-tech .pt-name{font-size:16px;font-weight:800}
/* 연혁: 가로 격자 */
#history .about-g{display:block;margin-top:40px}
.history-wrap{display:grid;grid-template-columns:repeat(5,1fr);margin-top:0;padding-left:0;border-top:2px solid var(--t1)}
.history-wrap::before,.hist-item::before{display:none}
.hist-item{margin:0;padding:20px 20px 28px 0;border-bottom:1px solid var(--bdr)}
.hist-item:nth-child(5n+2),.hist-item:nth-child(5n+3),.hist-item:nth-child(5n+4),.hist-item:nth-child(5n){padding-left:20px;border-left:1px solid var(--bdr)}
.hist-year{font-size:30px!important;font-weight:800;letter-spacing:-.03em!important;color:var(--acc);margin-bottom:10px}
.hist-title{font-size:15px;line-height:1.4}
/* 제품 카드 */
.pg{grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:16px}
.pc{border-radius:10px;box-shadow:none}
.pc:hover{box-shadow:var(--sh-lg)!important;transform:translateY(-3px)!important}
.ci{height:auto;aspect-ratio:5/4;background:#fff}
.ci img{background:#fff}
.ci img.v5cut{padding:26px 22px 14px}
.cc{letter-spacing:.14em}
.cn{font-size:18px!important;font-weight:800;letter-spacing:-.02em}
.tab.on,.tab:hover{background:var(--t1)!important;color:var(--bg)!important}
/* 하단 */
footer{background:var(--foot)}
@media(max-width:960px){
  .history-wrap{grid-template-columns:repeat(2,1fr)}
  .hist-item:nth-child(n){padding-left:0;border-left:0}
  .hist-item:nth-child(2n){padding-left:16px;border-left:1px solid var(--bdr)}
  .v5-tech{grid-template-columns:1fr}
  .v5-tech .pt+.pt{padding-left:0;border-left:0;border-top:1px solid var(--bdr)}
  .hero::after,[data-theme="dark"] .hero::after{background:linear-gradient(180deg,rgba(15,37,25,.95) 0%,rgba(15,37,25,.9) 55%,rgba(15,37,25,.8) 100%)!important}
}
@media(max-width:640px){
  .pg{grid-template-columns:1fr 1fr;gap:10px}
  .cd,.cm{display:none}
  .cb{padding:12px 12px 14px}
  .cc{font-size:9px;letter-spacing:.08em;margin-bottom:4px}
  .cn{font-size:14px!important;margin-bottom:6px}
  .ci img.v5cut{padding:12px 10px 6px}
  .bdg{transform:scale(.85);transform-origin:top left}
  .hx-chip{display:none!important}
  .hist-year{font-size:24px!important}
  .hist-desc{font-size:12px}
}
</style>
'''
s = sub1('</head>', CSS + '</head>', s)
open(os.path.join(ROOT, 'v5.html'), 'w', encoding='utf-8').write(s)
print('v5.html written', len(s))
