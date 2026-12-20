# Robotics · Control · AI 지식 베이스 & 동향 자동화 시스템 (`edu_ws`)

로보틱스·제어·AI·학습 분야의 **교재(책 PDF)**와 **SCIE 저널 / Top-tier 학회 논문**을 체계적으로 정리하고, **4축 다차원 필터링 + 연구 흐름 블록다이어그램 + 약어 호버 툴팁**이 탑재된 로컬 HTML 대시보드로 탐색하는 자동화 워크스페이스입니다.

## 폴더 구조

- `inbox/` — 새로 정리할 책 PDF, 논문 PDF를 넣어두는 입력 폴더
- `library/books/`, `library/papers/` — 정리가 완료된 원본 PDF 보관 폴더
- `config/`
  - `taxonomy.yaml` — 4축 분류 체계 (`method`, `platform`, `system_scale`, `task`)
  - `venues.yaml` — IEEE SCIE 저널 및 Top-tier 학회 목록
  - `glossary.yaml` — 약어 → Full Name + 한국어 명칭 + 1줄 정의 (HTML 호버/클릭 툴팁 원본)
- `notes/books/` — 책별·챕터별 정리 Markdown (Obsidian 호환)
- `notes/papers/` — 논문별 정리 Markdown (Obsidian 호환)
- `topics/` — 주제별 동향·발전 흐름·이론 비교 리포트
- `wishlist/` — 매일 자동 탐색 에이전트가 제안하는 수집 요청 목록 (`to_acquire.md`, `daily/`)
- `scripts/`
  - `build_site.py` — 모든 노트·동향·용어집·위시리스트를 인터랙티브 HTML 대시보드(`site/index.html`)로 빌드
  - `fetch_metadata.py` — 제목/DOI로 OpenAlex·arXiv 메타데이터 조회 및 SCIE/Top-tier 자동 판별
  - `ingest_inbox.py` — `inbox/`에 들어온 새 PDF 목록 확인 및 노트 초안 스캐폴딩
- `site/index.html` — 브라우저에서 바로 열어볼 수 있는 인터랙티브 대시보드 (서버 불필요)

## 일상 사용 흐름

1. **새 PDF 넣기**: 책이나 논문 PDF를 `inbox/`에 넣습니다.
2. **에이전트에게 정리 요청**: Antigravity에서 *"inbox에 있는 논문/책 정리하고 HTML 다시 빌드해줘"*라고 지시합니다.
   - 에이전트가 `STYLE_GUIDE.md`에 맞춰 대표 블록다이어그램, 핵심 이론 정리, 4축 태그, 선행/후속 관계(`relations`), 새 약어(`glossary.yaml`)를 작성합니다.
3. **HTML 대시보드 빌드 & 열람**:
   ```bash
   python3 scripts/build_site.py
   ```
   생성된 `site/index.html`을 웹 브라우저로 열면 필터링, 약어 툴팁, 연구 흐름 블록다이어그램, 수집 요청 목록을 바로 볼 수 있습니다.
4. **매일 아침 수집 추천 확인**: `wishlist/to_acquire.md` 또는 대시보드의 **수집 요청(Wishlist)** 탭에서 매일 추천되는 책·논문 목록을 확인하고 필요한 PDF를 `inbox/`에 추가합니다.
