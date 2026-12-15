#!/usr/bin/env python3
"""디자인 시안 v6 만들기 (테스트 사이트 전용)
사용: python3 _tools/build_v6.py
- v5 시안(build_v5.py)의 배치를 그대로 쓰고, 색·글꼴·첫 화면을 바꿔 v6.html을 만듭니다.
- 색은 제품에서 가져옴: 기계 캐비닛 코발트, PVC 배관 회색, 로고 초록.
- 첫 화면의 수치 배지를 기계 조작판 계기처럼 한 줄 표시판으로 바꿉니다.
- 검색 제외(noindex), build_release.py가 공식 업로드본에서 v6.html을 뺍니다."""
import os, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
subprocess.run([sys.executable, os.path.join(ROOT, '_tools', 'build_v5.py')], check=True)
s = open(os.path.join(ROOT, 'v5.html'), encoding='utf-8').read()

def sub1(old, new, txt):
    assert old in txt, old[:70]
    return txt.replace(old, new, 1)

s = s.replace('[시안 v5]', '[시안 v6]', 1)
s = re.sub(r'\n<style id="v5">.*?</style>\n', '\n', s, count=1, flags=re.S)
# 웹 인터페이스 지침 반영: 브라우저 색, 첫 화면 사진 우선 로딩, 상표·모델명 자동번역 방지, 계기용 고정폭 숫자 글꼴
s = re.sub(r'<meta name="theme-color" content="[^"]*">', '<meta name="theme-color" content="#E7EAEC">', s, count=1)
s = sub1('<img id="hxImg" ', '<img id="hxImg" fetchpriority="high" ', s)
s = sub1('<span class="hx-name">', '<span class="hx-name" translate="no">', s)
s = s.replace('class="cn"', 'class="cn" translate="no"')
s = s.replace('<span class="cm">', '<span class="cm" translate="no">')
s = re.sub(r'(https://fonts\.googleapis\.com/css2\?)', r'\1family=IBM+Plex+Mono:wght@500;600&', s, count=1)

CSS = r'''
<style id="v6">
/* ===== 시안 v6: 캐비닛 코발트 · 배관 회색 · 로고 초록 / 조작판 계기 ===== */
:root{--cob:#17337A;--cob-d:#0F2353;--pipe:#E7EAEC;--ink:#0E1726;--drop:#00A86B;--drop-t:#007A4D;--mono:'IBM Plex Mono',ui-monospace,'SFMono-Regular',Menlo,Consolas,monospace}
[data-theme="light"]{--bg:var(--pipe);--bg2:#DCE0E4;--bg3:#fff;--nav:rgba(231,234,236,.94);--bdr:rgba(14,23,38,.12);--t1:var(--ink);--t2:#3E4A5C;--t3:#748094;--acc:var(--drop-t);--acc2:var(--drop-t);--acc-d:var(--drop);--card:#fff;--input:#F1F3F5;--foot:var(--cob-d);--foot-t:rgba(255,255,255,.7);--stat:var(--ink);--tog:var(--ink);--badge:var(--ink);--badge-t:#fff;--tag:var(--cob);--gl:rgba(14,23,38,.04);--div:rgba(14,23,38,.1);--sh:0 1px 2px rgba(14,23,38,.06),0 10px 26px rgba(14,23,38,.07);--sh-lg:0 22px 50px rgba(14,23,38,.15)}
[data-theme="dark"]{color-scheme:dark;--bg:#0B1220;--bg2:#101A2E;--bg3:#16223A;--nav:rgba(11,18,32,.94);--bdr:rgba(140,170,230,.14);--t1:#E9EEF7;--t2:#A3B0C6;--t3:#6F7D96;--acc:#2FD08C;--acc2:#2FD08C;--acc-d:#2FD08C;--card:#101A2E;--input:#0B1220;--foot:#070C17;--tag:#8FB0FF;--tog:#2FD08C;--badge:#2FD08C;--badge-t:#0B1220;--div:rgba(140,170,230,.12)}
.hero h1,.sec-t,.cn,.hist-year{font-family:'Pretendard','Noto Sans KR',sans-serif!important}
.sec{padding:clamp(72px,9vw,124px) 5%}
.sec-t{font-size:clamp(30px,4.2vw,52px);font-weight:800;letter-spacing:-.035em!important;line-height:1.12}
.ey-t{font-family:var(--mono);font-size:12px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:var(--tag)}
.ey-line{width:22px;height:2px;background:var(--tag)}
/* 첫 화면: 캐비닛 코발트 */
.hero{background:var(--cob)}
.hero::before{opacity:.22;filter:grayscale(1)}
.hero::after,[data-theme="dark"] .hero::after{background:linear-gradient(90deg,var(--cob) 0%,rgba(23,51,122,.92) 48%,rgba(23,51,122,.74) 100%)!important}
.hero .kicker{background:rgba(255,255,255,.08);border-color:rgba(255,255,255,.22)}
.hero .kicker,.hero .kicker span{color:#CFE0FF;font-family:var(--mono);font-size:12px;letter-spacing:.04em}.hero .kicker-dot{background:var(--drop)}
.hero h1{color:#fff;font-weight:800;letter-spacing:-.045em!important}
.hero h1 .hl{color:#fff;background:linear-gradient(transparent 62%,var(--drop) 62%,var(--drop) 92%,transparent 92%);padding:0 .06em}
.hero-desc{color:rgba(255,255,255,.78)!important}
.hero .btn-fill{background:var(--drop)!important;color:#fff!important;box-shadow:none}
.hero .btn-fill:hover{background:#00945E!important}
.hero .btn-ghost{border-color:rgba(255,255,255,.35)!important;color:#fff!important}
.hero-stats{border-top-color:rgba(255,255,255,.18)}.h-stat{border-right-color:rgba(255,255,255,.18)}
.h-stat-n{color:#fff!important;font-family:var(--mono)!important;font-weight:600!important;font-size:36px!important;letter-spacing:-.02em!important;font-variant-numeric:tabular-nums}
.h-stat-n span{color:#9FC4FF;font-family:'Pretendard','Noto Sans KR',sans-serif}
.h-stat-l{color:rgba(255,255,255,.62)!important}
.hx-loc{color:rgba(255,255,255,.62)!important;font-family:var(--mono);font-size:11px!important}
/* 서명 요소: 제품 사진 + 이름판 + 조작판 계기 한 줄 */
.hx{display:grid!important;grid-template-columns:repeat(3,1fr);max-width:600px}
.hx-loc{grid-column:1/-1;position:static!important;text-align:right;margin-bottom:10px}
.hx-card{grid-column:1/-1;border-radius:10px 10px 0 0!important;box-shadow:0 26px 70px rgba(5,12,32,.45)!important}
.hx-chip{position:static!important;inset:auto!important;transform:none!important;animation:none!important;max-width:none!important;border-radius:0!important;box-shadow:none!important;background:var(--ink)!important;color:#8EA0BF!important;padding:14px 16px 13px!important;border-left:1px solid rgba(255,255,255,.08);display:block!important}
.hx-c1{border-left:0!important;border-radius:0 0 0 10px!important}.hx-c3{border-radius:0 0 10px 0!important}
.hx-chip b{display:block;font-family:var(--mono);font-weight:600;font-size:clamp(20px,2.2vw,28px);color:#fff;line-height:1.1;font-variant-numeric:tabular-nums;margin-bottom:4px}
.hx-chip span{font-size:11px;letter-spacing:.02em}
.hx-tabs{grid-column:1/-1}
.hx-name{background:linear-gradient(#F6F7F9,#DCE1E7)!important;color:var(--ink)!important;border:1px solid #B9C2CC;border-radius:4px!important;box-shadow:inset 0 1px 0 #fff,0 1px 2px rgba(0,0,0,.12)}
.hx-name b{color:var(--ink)}
.hx-name small{font-family:var(--mono);color:var(--cob)!important;letter-spacing:.04em}
.hx-tabs button{background:rgba(255,255,255,.06)!important;border-color:rgba(255,255,255,.22)!important;color:rgba(255,255,255,.86)!important}
.hx-tabs button.on{background:#fff!important;border-color:#fff!important;color:var(--cob)!important}
/* 회사 소개 아래 기술 띠 */
.v5-tech{display:grid;grid-template-columns:repeat(3,1fr);margin-top:56px;border-top:2px solid var(--t1)}
.v5-tech .pt{display:block;background:none;border:0;border-radius:0;padding:22px 24px 6px 0}
.v5-tech .pt+.pt{padding-left:24px;border-left:1px solid var(--bdr)}
.v5-tech .pt-name{font-size:16px;font-weight:800}
/* 연혁: 가로 격자, 연도는 고정폭 숫자 */
#history .about-g{display:block;margin-top:40px}
.history-wrap{display:grid;grid-template-columns:repeat(5,1fr);margin-top:0;padding-left:0;border-top:2px solid var(--t1)}
.history-wrap::before,.hist-item::before{display:none}
.hist-item{margin:0;padding:20px 20px 28px 0;border-bottom:1px solid var(--bdr)}
.hist-item:nth-child(5n+2),.hist-item:nth-child(5n+3),.hist-item:nth-child(5n+4),.hist-item:nth-child(5n){padding-left:20px;border-left:1px solid var(--bdr)}
.hist-year{font-family:var(--mono)!important;font-size:26px!important;font-weight:600;letter-spacing:-.02em!important;color:var(--tag);margin-bottom:10px;font-variant-numeric:tabular-nums}
.hist-title{font-size:15px;line-height:1.4}
/* 제품 카드: 흰 사진 칸 + 이름판 모델코드 */
.pg{grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:16px}
.pc{border-radius:8px;box-shadow:none}
.pc:hover{box-shadow:var(--sh-lg)!important;transform:translateY(-3px)!important}
.ci{height:auto;aspect-ratio:5/4;background:#fff;border-bottom:1px solid var(--bdr)}
.ci img{background:#fff}
.ci img.v5cut{padding:26px 22px 14px}
.cc{letter-spacing:.12em;color:var(--tag)}
.cn{font-size:18px!important;font-weight:800;letter-spacing:-.02em}
.cm{font-family:var(--mono)!important;font-size:10.5px!important;letter-spacing:.04em;color:var(--ink)!important;background:linear-gradient(#F6F7F9,#E1E5EA)!important;border:1px solid #C3CAD2;border-radius:3px!important}
[data-theme="dark"] .cm{color:#E9EEF7!important;background:#16223A!important;border-color:rgba(140,170,230,.2)}
.tab.on,.tab:hover{background:var(--cob)!important;color:#fff!important;border-color:var(--cob)!important}
[data-theme="dark"] .tab.on,[data-theme="dark"] .tab:hover{background:var(--acc)!important;color:#0B1220!important}
.perf-val,.nu{font-variant-numeric:tabular-nums}
footer{background:var(--foot)}
.fg input:focus-visible,.fg select:focus-visible,.fg textarea:focus-visible,.dl-pw-input:focus-visible{box-shadow:0 0 0 3px rgba(0,168,107,.28)}
@media(max-width:960px){
  .history-wrap{grid-template-columns:repeat(2,1fr)}
  .hist-item:nth-child(n){padding-left:0;border-left:0}
  .hist-item:nth-child(2n){padding-left:16px;border-left:1px solid var(--bdr)}
  .v5-tech{grid-template-columns:1fr}
  .v5-tech .pt+.pt{padding-left:0;border-left:0;border-top:1px solid var(--bdr)}
  .hero::after,[data-theme="dark"] .hero::after{background:linear-gradient(180deg,var(--cob) 0%,rgba(23,51,122,.93) 55%,rgba(23,51,122,.86) 100%)!important}
  .hx{width:100%!important}
}
@media(max-width:640px){
  .pg{grid-template-columns:1fr 1fr;gap:10px}
  .cd,.cm{display:none}
  .cb{padding:12px 12px 14px}
  .cc{font-size:9px;letter-spacing:.06em;margin-bottom:4px}
  .cn{font-size:14px!important;margin-bottom:6px}
  .ci img.v5cut{padding:12px 10px 6px}
  .bdg{transform:scale(.85);transform-origin:top left}
  .hx-chip{padding:10px 10px 9px!important}
  .hx-chip b{font-size:19px}
  .hx-chip span{font-size:10px;display:block;line-height:1.3}
  .hist-year{font-size:22px!important}
  .hist-desc{font-size:12px}
}
@media (prefers-reduced-motion:reduce){.pc,.pc:hover{transition:none!important;transform:none!important}}
</style>
'''
s = sub1('</head>', CSS + '</head>', s)
open(os.path.join(ROOT, 'v6.html'), 'w', encoding='utf-8').write(s)
print('v6.html written', len(s))
