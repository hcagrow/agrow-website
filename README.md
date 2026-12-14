# 한가람농업개발 (Agrow) 홈페이지

양액공급기·관비공급기·복합환경제어기 제조업체 한가람농업개발의 정적 홈페이지입니다. 1995년 설립, 17개국 수출.

| 항목 | 내용 |
|---|---|
| 공식 주소 | https://www.agrow.co.kr (카페24 호스팅, FTP로 업로드) |
| 테스트 주소 | https://agrow.hpagrow.com (이 저장소를 푸시하면 자동 반영, 검색 노출 차단) |
| 저장소 | https://github.com/hcagrow/agrow-website (브랜치 `main`) |
| 언어 | 10개: ko, en, ru, uz, zh, ja, vi, id, th, tl |
| 연락처 | 전화 033-747-5114 · 팩스 033-746-1909 · hpagrow@hanmail.net |
| 주소 | 강원특별자치도 원주시 호저면 우무개로 274 (26349) |

## 구성

| 경로 | 내용 |
|---|---|
| `index.html` | 메인 페이지 (모든 섹션, 10개 언어 번역 `T`/`T2`) |
| `products/<언어>/<모델>.html` | 제품 상세 100개 (10종 × 10개 언어). **직접 수정하지 말고 생성기로 만듭니다** |
| `catalog.html`, `catalog_images*/` | 카탈로그 뷰어와 언어별 이미지 |
| `privacy.html`, `404.html` | 개인정보처리방침, 오류 페이지 |
| `images/`, `fonts/`, `favicons/`, `js/`, `downloads/` | 이미지·글꼴·아이콘·스크립트·다운로드 파일 |
| `sitemap.xml`, `robots.txt`, `.htaccess` | 검색·서버 설정 (`sitemap.xml`은 생성기가 만듦) |
| `googledb9e6ac5ad272871.html`, `naver…html` | 구글·네이버 사이트 소유 확인 파일 (삭제 금지) |
| `notice.json` | 상단 공지 띠 (`show`를 true로 바꾸면 표시) |
| `_tools/` | 제품 페이지 생성기, 릴리스 빌드, FTP 업로드 (서버에는 올리지 않음) |

## 작업 순서

1. 수정 → 시안 확인 → **승인 후** 푸시 (테스트 주소에서 확인)
2. 제품 문구·사양은 `_tools/features.json`과 `_tools/gen_products.py`를 고친 뒤 `python3 _tools/gen_products.py` 로 100개 페이지와 사이트맵을 다시 만듭니다.
3. 공식 사이트 반영: `python3 _tools/build_release.py https://www.agrow.co.kr` 로 `release/www.agrow.co.kr` 폴더를 만들고 FileZilla로 업로드합니다 (`.git`·`_tools`·`CNAME`·`README.md`는 자동 제외, 테스트용 noindex 제거, 주소 치환).
4. 업로드 후 `https://www.agrow.co.kr` 에서 홈·제품 페이지·언어 전환을 확인합니다.

## 주의

- 새 문구는 10개 언어를 모두 넣어야 합니다 (`index.html`의 언어별 줄에 `data-i` 키 추가).
- 성능시험은 4개 모델(7000 Plus, 6000 Plus, 5000 Master, 5000 Magic)만 해당합니다. "시험 완료"로 표기하고 성적서 번호를 함께 둡니다.
- 비밀번호가 걸린 다운로드 버튼은 `href="#"` + `data-file`/`data-pw` 방식입니다 (깨진 링크가 아님).
- `.htaccess`는 Apache용입니다. https 강제와 HSTS는 SSL 정상 확인 후 주석을 해제합니다.

*최종 갱신: 2026년 12월*
