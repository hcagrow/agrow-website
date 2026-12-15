#!/usr/bin/env python3
"""v7 색 비교 시안 (테스트 사이트 전용): v7a 밝은 첫 화면 / v7b 남색 / v7c 초록
사용: python3 _tools/build_v7_colors.py   (먼저 build_v7.py 실행)
- 색은 카탈로그_제작_가이드의 홈페이지 색만 씀: 초록 #007A4D, 로고 초록 #00A86B, 남색 #0C1A2E,
  본문 회색 #3D5068, 밝은 배경 #F4F6F9, 주황 #E8892B(포인트), 다크 위 강조 #00E5A0
- 가이드에 따라 그라데이션·떠오르는 효과를 뺌."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
base = open(os.path.join(ROOT, 'v7.html'), encoding='utf-8').read()

COMMON = '''
:root{--cob:#0C1A2E;--cob2:#0C1A2E;--ink:#0C1A2E;--t2:#3D5068;--mut:#56657A;--drop:#007A4D;--drop2:#00A86B;--pipe:#F4F6F9;--line:#D6DCE3}
.hero::before{display:none}
.hero h1 em{background:none;text-decoration:underline;text-decoration-color:#E8892B;text-decoration-thickness:.14em;text-underline-offset:.14em;text-decoration-skip-ink:none}
.floor::after{background:#E1E6EC}
.unit:hover{transform:none}.unit:hover .plate{border-color:var(--drop)}
.plate{background:#fff;box-shadow:none;border:1px solid #C4CCD6}
.pcode{background:#fff;border-color:#C4CCD6;color:var(--ink)}
.prow a:hover{box-shadow:none;border-color:var(--drop)}.pgo{color:var(--drop)}
.tel{background:var(--drop)}.tel:hover{background:#00663F}
.eyebrow{color:var(--drop)}
.why b{color:var(--ink)}.tl b{color:var(--drop)}.sn{background:var(--drop)}
.koat .eyebrow,#contact .eyebrow{color:#00E5A0}.kg h3,.cinfo h3{color:#9FB2C8}
.btn-go:hover{background:#00663F}
'''
VAR = {
 'v7a': ('밝은 첫 화면', '#F4F6F9', '''
.hero{background:#F4F6F9;color:var(--ink)}
.hero .eyebrow{color:var(--drop)}.hero p{color:var(--t2)}
.hero .btn-line{color:var(--ink);border-color:#B9C3CF}.hero .btn-line:hover{background:#fff}
.floor::after{background:#DCE2E9}
'''),
 'v7b': ('남색 첫 화면', '#0C1A2E', '''
.hero{background:#0C1A2E;color:#fff}
.hero .eyebrow{color:#00E5A0}.hero p{color:rgba(255,255,255,.8)}
'''),
 'v7c': ('초록 첫 화면', '#007A4D', '''
.hero{background:#007A4D;color:#fff}
.hero .eyebrow{color:#fff}.hero p{color:rgba(255,255,255,.88)}
.hero .btn-go{background:#fff;color:#007A4D}.hero .btn-go:hover{background:#EAF6F0}
.hero .btn-line{border-color:rgba(255,255,255,.6)}
'''),
}
for name, (label, theme, css) in VAR.items():
    s = base.replace('[시안 v7]', '[시안 %s · %s]' % (name, label), 1)
    s = s.replace('<meta name="theme-color" content="#17337A">', '<meta name="theme-color" content="%s">' % theme, 1)
    s = s.replace('</style>', COMMON + css + '</style>', 1)
    open(os.path.join(ROOT, name + '.html'), 'w', encoding='utf-8').write(s)
    print(name, label, len(s))
