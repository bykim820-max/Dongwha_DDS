# 변경 이력 (CHANGELOG)

> DDS의 모든 버전과 변경 내용. **가져다 쓰는 쪽에서 무엇을 해야 하는지**를 기준으로 적는다.
> 갱신 방법 → [MIGRATION.md](./MIGRATION.md) · 토큰 사용법 → [dist/README.md](./dist/README.md)

각 버전은 세 가지로 나눈다.

| 표시 | 뜻 | 소비자가 할 일 |
|---|---|---|
| **추가** | 새 토큰·컴포넌트·문서. 기존 것은 그대로 | 받기만 하면 됨 |
| **변경** | 기존 토큰의 **값**이 달라짐 (이름은 유지) | 받으면 적용됨. **화면 색이 달라질 수 있으니 확인** |
| ⚠️ **확인 필요** | 받는 것만으로는 안 고쳐짐 | **직접 코드를 고쳐야 함.** [MIGRATION.md](./MIGRATION.md) 참조 |

---

## 먼저 읽어주세요 — v2.4.0 이전 파일의 버전 표기 오류

**v2.5.0 이전에 배포된 `dist/tokens.css`는 내용과 무관하게 헤더가 전부 `DDS v2.0`으로 찍혀 있었습니다.**
빌드 스크립트에 버전이 하드코딩돼 있었기 때문입니다. 따라서 **"v2.0"이라는 같은 이름표를 단 서로 다른 파일이 5가지** 유통됐습니다.

| 가지고 계신 파일에 있는 것 | 실제 버전 |
|---|---|
| `--topbar-h` 있음 + `--color-text-warning: #806108` | **v2.4.0** (또는 v2.5.0) |
| `--topbar-h` 있음 + `--color-text-warning: #e0b20f` | **v2.2.0 ~ v2.3.0** |
| `--topbar-h` 없음 + `prefers-color-scheme` 블록 있음 | **v2.1.0** |
| `dist/tokens.css` 파일 자체가 없음 | **v2.0.0** — 이 버전에는 토큰 파일이 없습니다 |

> 버전 태그 `v2.0.0` ~ `v2.4.0`은 2026-10-14에 **소급해서** 붙였습니다. 당시 릴리스된 적은 없고, 각 버전이 완성된 시점의 커밋을 가리킵니다.

v2.5.0부터 헤더에 실제 버전이 찍힙니다. 아래처럼 확인하세요.

```bash
head -3 dist/tokens.css
```

---

## 유지 모드 정정 (v2.6.0 이후)

> 2027년부터 DDS는 유지 모드다. 버전을 올리지 않고, 동화Lab 문서의 오타 · 링크 · 운영 정보만 고친다. 고쳤으면 아래에 한 줄 남긴다 → [HANDOVER.md §2](./HANDOVER.md)

| 날짜 | 고친 문서 | 내용 | 고친 사람 |
|---|---|---|---|
| 2026-12-29 | `guides/index.html` 0번 · 3번 · 코드에 넣기 · 5번 · `START.md` · `HANDOVER.md` · `MIGRATION.md` · `guides/non-developer-guide.md` · `scripts/build_lab_package.py` | 동화Lab 업로드 규칙(영문 소문자 이름 · zip 불가)에 맞춰 묶음 재구성 — `dds-guide.html`(가이드) · `dds-for-claude.md`(AI용 문서 9개를 하나로) · `docs/`(전체 문서). 직원이 받는 파일을 5개 → **1개**로. 폴더 안 파일은 내려받을 수 없어 `tokens.css` · `tokens.tailwind.js`는 가이드의 "코드에 넣기"에서 받게 함. 가이드 버튼 템플릿의 취소 위치를 button.md §9.1과 같게 명확히 함. 규칙 · 토큰 변경 없음 | 김부영 |
| 2026-12-23 | `HANDOVER.md` · `README.md` · `MIGRATION.md` · `START.md` §코드 예시 · `examples/writing.html` | 동화Lab 업로드 전 정리 — 담당 · 편집 권한 · 문의처를 "스마트워크팀"으로 통일, 개인 일정 칸과 동화Lab 주소 빈칸 삭제. Figma 소유권 · MCP 협의만 `[미정]`으로 남음. `START.md` 버튼 예시 둥글기를 12-07 정정에 맞춤(`radius-md` → `radius-lg`) | 김부영 |
| 2026-12-08 | `design.md` 알려진 이슈 | **해결된 항목 4건 삭제** — `netural` 오타 · `font_family` 플레이스홀더 · 상태색 대비 미달(하위 Figma 반영 항목 포함) · 모바일 입력 14px. 모두 "정정 완료"로 취소선만 남아 문서를 길게 만들고 있었다(이력은 이 CHANGELOG에 있다). 미해결 9건은 그대로 둔다 — `HANDOVER.md` 9곳 · `AGENTS.md` 규칙 2곳이 근거로 가리킨다 | 김부영 |
| 2026-12-08 | `components/checkbox.md` §1 · §5 · §7 · `switch.md` §5 · §7 · `button.md` §4 · `design.md` 알려진 이슈 · `index.html` · `examples/login.html` | 입력칸(12-07)과 **같은 기준으로 체크박스 · 스위치 경계색 정정** — 체크박스 unchecked 테두리 `Color/border/secondary`(`#e5e5e5`, 1.26:1) → `Color/border/interactive/secondary`(`#a3a3a3`, 2.52:1, Figma와 같고 semantic 토큰이 있다), 스위치 OFF 트랙 `Color/bg/secondary`(`#fafafa`, **1.04:1 — 흰 배경에서 안 보였다**) → `Color/brand/secondary/300`(`#d4d4d4`, Figma와 같음). 알려진 이슈 **기록 2건 정정** — outline 테두리는 `Color/border/primary`가 이미 초록(`#00ad50`)이라 실제 차이는 글자색뿐 · 툴팁 Light(300)는 문서도 같아 Figma 탓이 아니며 진짜 문제는 tooltip.md의 hex 하드코딩. **경계선 토큰 3:1 미달**을 한 항목으로 묶어 기록. 버튼 Figma 높이 불일치(36 · 50px) 주석. 토큰 값 변경 없음 | 김부영 |
| 2026-12-07 | `components/input.md` §5 · §7 · `design.md` 알려진 이슈 · `index.html` · `examples/login.html` · `writing.html` · `overlay.html` · `dashboard.html` · `layout.html` | 입력칸 기본 테두리를 한 단계 진하게 — `Color/border/secondary`(`#e5e5e5`, 흰 배경 대비 1.27:1) → `Color/brand/secondary/300`(`#d4d4d4`, Figma Default와 같음). 잘 안 보인다는 우려(사용자 연령대). read-only도 같이. semantic 토큰이 없어 primitive 직접 사용 — 알려진 이슈에 기록. 토큰 값 변경 없음 | 김부영 |
| 2026-12-07 | `foundations/radius.md` §1 · §2 · `components/button.md` · `input.md` · `checkbox.md` · `icons.md` · `README.md` · `HANDOVER.md` · `design.md` 알려진 이슈 · `index.html` · `examples/*.html` · `guides/index.html` 예시 코드 | Figma 컴포넌트 변수 전수 대조 후속. **둥글기**를 Figma 실측대로 — 36px 이상 Button · Input · Icon Button `md`(4) → `lg`(8), 32px 이하는 `md` 유지, Checkbox `sm`(2) → `md`(4). **componentKey 2건 정정** — 입력칸 `a00a00a4…`(드롭다운이었음) → `2470d429…`, 체크박스 `check-square`(아이콘이었음) → `check` 세트 `449ebe5c…`. 버튼 글자 굵기 · 여백 · 외곽선 색, 체크박스 · 스위치 크기와 색, 툴팁 글꼴, 문서 없는 Figma 컴포넌트(Radio · Select · Option 등)는 알려진 이슈에 기록. 토큰 값 변경 없음 | 김부영 |
| 2026-12-07 | `components/input.md` §5 · §7 · `foundations/state.md` §1 · `colors.md` · `design.md` 알려진 이슈 · `index.html` · `examples/login.html` · `writing.html` · `dashboard.html` | 입력칸 상태색을 Figma 컴포넌트와 맞춤 — hover `Color/border/primary` → `Color/border/interactive/primary`(초록), focus `Color/border/info`(파랑) → `Color/border/interactive/primary`(초록), pressed `-pressed` 추가. v2.0 문서 작성 때부터 focus가 Figma와 어긋나 있었음. 토큰 값 변경 없음. 다른 컴포넌트의 키보드 포커스 링(파랑)은 그대로. 초록 테두리 대비(약 2.5:1) · Default/Filled 차이는 알려진 이슈에 기록 | 김부영 |
| 2026-12-07 | `guides/index.html` 0번 · 3번 · `START.md` §1 | 기본 첨부 파일을 3개 → 5개로 (`button.md` · `writing.md` 추가). 3개만 준 AI 시험에서 색 · 간격 · 버튼 위계는 맞았으나 문구 어미("~하세요") · 필수 표시 · 버튼 배치가 어긋남 | 김부영 |
| 2026-12-04 | `guides/index.html` · `design.md` 알려진 이슈 · `HANDOVER.md` §5.1 | 가이드 DDS 점검 후속 — 본문 · 코드 블록 줄 높이 숫자 값에 `dds-allow` 표시하고 "긴 글용 줄 높이 토큰 없음"을 알려진 이슈에 기록. 테마 버튼 문구를 동사형으로("다크 모드로 보기" / "라이트 모드로 보기"), 문구가 할 일을 말하므로 `aria-pressed` 제거 | 김부영 |
| 2026-12-04 | `guides/index.html` 0번 절 | "0. 처음 시작하기" 추가 — 팀장 · 기획자용. 받을 파일 3개(+화면별 추가) · Claude 프로젝트에 한 번 넣어 두기(지침 문구 복사) · 첫 요청 문구 · Claude Code/Cursor 안내를 클릭 순서로. 문의처 표기를 "스마트워크팀"으로. "30초 요약" 카드 삭제 — 같은 5가지가 4번 점검 · 0번 프로젝트 지침 · 3번 요청 문구에 있고 0번을 아래로 밀어서. 4번 소개에 "만들기 전에 읽으면 규칙 요약" 추가. `non-developer-guide.md` 구성 표를 현재 구성으로. 하는 일 카드 4개에만 색 · 아이콘 — AI(violet) · 화면 정의(cyan) · Figma(pink) · 코드(orange) 아이콘 타일. accent는 아이콘 타일에만, 글자는 text 토큰. 라이트는 accent-bold, 다크는 accent 기본색 — 연한 면 위 3:1 이상. 단계 번호(1 · 2 · 3…)는 한 색(info 파랑 — 라이트 7.5:1 · 다크 5.3:1). 절 제목 · 목차에는 색을 쓰지 않음(목차 현재 위치 초록 띠도 제거). eyebrow · 단계 번호의 초록 강조 제거(브랜드 초록은 주요 액션 전용) | 김부영 |
| 2026-12-04 | `guides/index.html` · `START.md` · `HANDOVER.md` · `README.md` · `design.md` | 가이드 페이지를 "DDS 적용 가이드"로 넓힘 — 맨 위 하는 일 고르기(AI로 화면 만들기 · 화면 정의 · Figma · 코드 — 직무가 아니라 작업 기준), "Figma에서 그리기"(라이브러리 사용 · 없는 부품 대응) · "코드에 넣기"(토큰 넣기 3단계 · 기존 프로젝트 도입 방식) 절 추가. 기존 1~5번 절 번호 · 앵커는 유지. 규칙은 새로 정하지 않고 START.md · HANDOVER · 알려진 이슈의 내용을 옮김 | 김부영 |
| 2026-12-04 | `START.md` 묶음 구성 | "HTML 파일은 혼자 열린다" 설명 정정 — 저장소 원본 HTML은 `dist/tokens.css`를 불러온다. 동화Lab 업로드본에만 토큰 CSS를 파일 안에 넣는다 | 김부영 |
| 2026-12-03 | `design.md` 변환 워크플로우 | 6단계 모션 참조 절 번호 정정 — `motion.md §9`(성능 가이드) → `§10`(LLM 모션 적용 우선순위) | 김부영 |
| 2026-12-03 | `ARCHIVE.md` 신설 | 프로세스 아카이브 추가 — 배경 · 해결하려던 문제, 화면 · 토큰 아키텍처, Figma MCP · Claude Code 디자인-투-코드 워크플로우와 프롬프트 원칙, 유지보수 유의사항. 규칙은 새로 정하지 않고 원문 문서로 연결. 동화Lab 업로드 묶음에는 넣지 않음 | 김부영 |
| 2026-12-02 | Figma `2026_DDS_v2_배포용` · `HANDOVER.md` · `design.md` 알려진 이슈 | 라이브러리 게시 (11-23 변수 정정분 포함 88개, `Part/Text area field` 공개). 「DDS v2.6 정리본」 페이지 신설 — 표지 · 기초 3장 · 컴포넌트 11장, 내용은 문서에서만 옮김. ver.1 페이지에 구버전 표시. 정리 중 찾은 componentKey 오류 2건 · 이름 불일치를 알려진 이슈에 기록 | 김부영 |
| 2026-11-23 | `guides/index.html` · `START.md` · `HANDOVER.md` | 가이드 페이지를 한 장짜리 길잡이로 축소 (30초 요약 · 부품 고르기 · 복사용 템플릿 · AI 요청 · 점검표 · 원문 안내). 부품별 상세 · 토큰 표 · 문구 규칙 표는 원문 문서에 맡기고 중복 제거. 다른 문서의 가이드 절 번호 링크 갱신 | 김부영 |
| 2026-11-23 | `design.md` 알려진 이슈 · `components/feedback.md` §2 · `HANDOVER.md` | 다크 모드 기본 Toast 글자 대비 문제 기록, feedback.md Tokens 표에 다크 모드 경고 추가 (AI 비교 시연 중 발견) | 김부영 |
| 2026-11-23 | Figma `Semantic: Colors` · `primary-Typography` 변수, `foundations/DDS_tokens_w3c.json` | Figma 상태색 · 비활성색 변수 10개를 v2.4.0 대비 정정과 같은 값으로 재연결. `font_family` · `font_family_typeface` 플레이스홀더를 `Pretendard`로 (`tokens.css` 영향 없음, `tokens.resolved.json` 2개 값). Figma ↔ 문서 불일치 점검 결과를 design.md 알려진 이슈에 기록 | 김부영 |
| 2026-11-23 | `guides/index.html` 신설 · `HANDOVER.md` 신설 | 비개발자 가이드를 HTML 페이지로(Input 절 추가), 인계 문서 추가, 정본을 동화Lab으로 이전 | 김부영 |

---

## [2.6.0] — 2026-10-30

Input 문법 단계. 입력칸을 "언제 · 어디에 · 어떻게" 쓰는지 정했다.

**추가**
- `input.md` 문법 보강 (213 → 327줄) — §0 선택 기준(입력 vs 선택, `readOnly` vs `disabled`), §2.1 라벨 · 텍스트 길이와 넘침, §4.1 사이즈 기본값과 사용처, §5.1 검증 시점, §5.2 로딩 표시, §11 배치
- 입력 규칙 확정 — 필수 표시는 `*` 하나 · 검색 실시간 반영은 입력 멈춘 뒤 300ms(`Enter` 즉시) · 모달 본문에 스크롤이 생기면 페이지 폼으로 · 필드 사이 간격 `--layout-block-gap`(24)
- 컴포넌트 문서 템플릿에 `0. 선택 기준` 추가 (`components/README.md`)
- 알려진 이슈 등록 — Select · Textarea · Date Picker 문서 부재. 그 전까지 네이티브 요소에 Input의 States · Tokens 적용

> 플러그인 `dds` 1.0.1(2026-10-15, 팀 전체 설치 — `/dds:init`이 프로젝트 설정에 플러그인 등록)은 이 버전 이전에 이미 배포됐다. 플러그인 버전은 DDS 버전과 별개다.

**변경**
- 없음 (토큰 값 변화 없음)

⚠️ **확인 필요**
- **Input `lg` 글자 크기 14px → 16px.** `lg`의 Text Style이 `body/md` → `body/lg`로 바뀌었다. 14px 입력칸은 iOS Safari에서 포커스할 때 화면이 확대된다. 모바일 폼은 `lg`를 쓰는 것이 규칙이 됐다.
  **토큰 파일은 바뀌지 않았으므로 파일을 새로 받아도 고쳐지지 않는다.**
  → [MIGRATION.md](./MIGRATION.md#input-lg-글자-크기-14px--16px)
- **폼 필드 옆 "찾기" 버튼 `xs`(24px) → `md`(40px).** 이전 `button.md §4.1`이 필드 옆 보조 액션에 `xs`를 안내해 40px 필드 옆에 24px 버튼이 붙어 높이가 어긋났다. 같은 줄의 Input과 Button은 같은 사이즈를 쓴다.
  → [MIGRATION.md](./MIGRATION.md#폼-필드-옆-찾기-버튼-xs--md)

---

## [2.5.0] — 2026-10-14

문법·문맥 단계. 문서가 "무엇인가"만 말하고 "언제·어디에 쓰는가"를 말하지 않던 공백을 메웠다.

**추가**
- **버전 체계** — `VERSION` 파일 단일 출처, `dist/` 헤더에 실제 버전 주입, `CHANGELOG.md`·`MIGRATION.md`, 버전 태그
- **Claude Code 플러그인 `dds`** — `/dds:init` · `/dds:check` · `/dds:upgrade` + `dds:ui` 스킬 + **새 버전 시작 알림**. 저장소가 마켓플레이스를 겸한다 (`plugins/dds/`)
- `AGENTS.md` + `CLAUDE.md` — AI 에이전트 진입점 (읽는 순서·절대 규칙·검증 절차)
- `design.md § 제품 문맥` — 어떤 제품·사용자·업무를 위한 시스템인지
- `button.md` 문법 보강 (216 → 452줄) — §0 선택 기준, variant 결정 절차, primary 1개 예외, 배치 표
- 비개발자 가이드에 컴포넌트 라우팅 · Button · **AI에게 화면 요청하는 법**(§5) 추가
- index 쇼케이스에 Writing 섹션 · 리뷰 체크리스트 카드

**변경**
- 없음 (토큰 값 변화 없음)

⚠️ **확인 필요**
- **메인 액션 버튼 배경 토큰 안내 오류 정정.** `colors.md §5` 적용 가이드가 버튼 배경으로
  `Color/bg/primary`(= 페이지 표면, 흰색)를 안내하고 있었다. 올바른 값은 `Color/bg/interactive/primary`(브랜드 green).
  보조 버튼도 `Color/bg/secondary`(면) → `Color/bg/interactive/secondary`.
  **토큰 파일은 바뀌지 않았으므로 파일을 새로 받아도 고쳐지지 않는다.** 코드를 직접 확인해야 한다.
  → [MIGRATION.md](./MIGRATION.md#버튼-배경에-면-토큰을-쓴-경우)

---

## [2.4.0] — 2026-08-14

거버넌스 1단계. 접근성 대비 미달 수정.

**추가**
- 하드코딩 검사 CI (`scripts/check_hardcoding.py` + `.github/workflows/validate.yml`)
- 비개발자 선적용 가이드 (`guides/non-developer-guide.md`)
- UX 라이팅 리뷰 체크리스트 (`foundations/writing-checklist.md`)

**변경** — ⚠️ **상태색·비활성색 값이 달라졌습니다. 화면에 반영됩니다.**

| 토큰 | 이전 | 이후 | 이유 |
|---|---|---|---|
| `--color-text-warning` · `--color-icon-warning` | `#e0b20f` | `#806108` | 흰 배경 대비 1.99:1 → 5.78:1 |
| `--color-text-success` · `--color-icon-success` | `#14bc62` | `#0c8048` | 2.5:1 → 5.0:1 |
| `--color-text-info` · `--color-icon-info` | `#196ce8` | `#0f4aa8` | 대비 강화 |
| `--color-text-danger` · `--color-icon-danger` | `#f51a1a` | `#a71010` | 대비 강화 |
| `--color-bg-disabled` | `#a3a3a3` | `#e5e5e5` | 면과 글자가 같은 값이라 비활성 글자가 안 보이던 문제 |
| `--color-text-disabled` | `#525252` | `#737373` | 〃 |

> 상태 메시지·알럿·비활성 버튼의 색이 **의도적으로 어두워졌습니다.** 디자인 변경이 아니라 WCAG AA 충족을 위한 수정입니다.

---

## [2.3.0] — 2026-08-10

**추가**
- 내비게이션 컴포넌트 사양 — Tabs · Segmented Control · Breadcrumb (`components/navigation.md`)
- index 쇼케이스 Navigation 섹션

> Figma 라이브러리 게시 전 **코드 우선 정의**. `componentKey` 미발급 상태.

---

## [2.2.0] — 2026-08-10

**추가**
- UX 라이팅 가이드 (`foundations/writing.md`) — 보이스·톤, 버튼/오류/안내 문구 규칙, 용어 사전
- 다국어 i18n 규범 (`foundations/i18n.md`) — 문자열 키, 확장률, ICU 복수형, 한↔영 용어 대응
- `--topbar-h` 토큰 + layout.md Topbar 규격
- 거래처 관리 라이팅 샘플 (`examples/writing.html`)

---

## [2.1.0] — 2026-06-19

**`dist/tokens.css`가 처음 생긴 버전.** 이전에는 토큰 파일이 없었다.

**추가**
- **토큰 빌드 파이프라인** (`scripts/build_tokens.py` → `dist/`) — tokens.css · tokens.resolved.json · Tailwind preset
- **다크 모드** — semantic 다크 토큰 + `[data-theme="dark"]` · `prefers-color-scheme` 자동
- Layout · Elevation 파운데이션, Accent/Chart 컬러, 타이포 굵기 축
- Skeleton · Feedback · Overlay 컴포넌트
- 디자인 금지 규칙 (이모지 아이콘 · 장식 그라데이션 · 맹목적 고밀도)

---

## [2.0.0] — 2026-06-19

**문서만 있는 버전. `dist/` 폴더가 존재하지 않는다.**

**추가**
- 3-레이어 토큰 아키텍처 (Primitive → Semantic → Component)
- W3C Design Tokens 형식 export (`foundations/DDS_tokens_w3c.json`)
- 기본 컴포넌트 카탈로그
- 오타 정정 — `netural` → `neutral`, `transpaernt` → `transparent`, `Interctive` → `Interactive`

---

*버전 번호 규칙 → [MIGRATION.md § 버전 규칙](./MIGRATION.md#버전-규칙)*
