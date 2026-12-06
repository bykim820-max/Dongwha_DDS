# Dongwha Design System (DDS)

> 동화의 통합 디자인시스템. **AI 에이전트와 디자이너·개발자 모두가 한 곳에서** 토큰과 컴포넌트 사양을 확인할 수 있도록 정리한 문서 저장소.

![status](https://img.shields.io/badge/status-active-22c55e) ![version](https://img.shields.io/github/v/tag/bykim820-max/Dongwha_DDS?filter=v*&label=version&color=2563eb) ![mode](https://img.shields.io/badge/mode-light%20%2B%20dark-6366f1) ![font](https://img.shields.io/badge/font-Pretendard-111827)

> **2027년부터 유지 모드 · 정본은 동화Lab** `[미정: 주소]` — v2.6.0이 최종 버전이다. 이 GitHub 저장소는 이미 DDS를 가져간 프로젝트가 깨지지 않도록 **보관용으로 남겨 둔 것**이다. 맡은 사람은 [HANDOVER.md](./HANDOVER.md)부터 읽는다.

---

## 🧭 무엇이 들어있나요

| 분야 | 위치 | 한 줄 요약 |
|------|------|-----------|
| 🤝 **인계 · 유지 모드** | [HANDOVER.md](./HANDOVER.md) | 2027년부터 담당자 없이 운영 — 자산 · 권한, 해도 되는 것 · 하지 않는 것, 자주 올 문의, 미결 과제 |
| 📘 **개요 · 철학** | [design.md](./design.md) | 3-레이어 토큰 아키텍처, 코드 매핑 규칙, LLM 변환 워크플로우 |
| 🧩 **Claude Code 플러그인** | [plugins/dds/](./plugins/dds/README.md) | **다른 시스템에서 쓰는 가장 쉬운 방법** — `/dds:init` 가져오기 · `/dds:check` 새 버전 확인 · `/dds:upgrade` 올리기 · `dds:ui` 자동 규칙 적용 |
| 🔄 **가져가기 · 갱신** | [MIGRATION.md](./MIGRATION.md) | **다른 시스템에서 DDS를 쓰는 쪽을 위한 문서** — 버전 규칙, 처음 가져가기, 새 버전으로 올리기, 버전별 대응표 |
| 📋 **변경 이력** | [CHANGELOG.md](./CHANGELOG.md) | 버전별 추가 · 변경 · ⚠️ 확인 필요 항목 |
| 🤖 **에이전트 지침** | [AGENTS.md](./AGENTS.md) | AI 에이전트가 작업 전에 읽는 규칙 — 읽는 순서 · 절대 규칙 · 검증 절차 · 다른 저장소에서 쓰는 법 (`CLAUDE.md`가 임포트) |
| 🎨 **Foundations** | [foundations/](./foundations/) | Colors · Typography · Spacing · Radius · State · Motion · Layout · Elevation |
| 🧩 **Components** | [components/](./components/) | Button · Input · Switch · Checkbox · Tooltip · Table 등 |
| ✍️ **UX Writing** | [foundations/writing.md](./foundations/writing.md) | 보이스·톤, 버튼·오류·안내 문구 규칙, 용어 사전 |
| ☑️ **라이팅 체크리스트** | [foundations/writing-checklist.md](./foundations/writing-checklist.md) | 리뷰·PR용 1장 점검표 (30초 스캔 · 즉시 반려 · 빠른 교정표) |
| 🌐 **다국어(i18n)** | [foundations/i18n.md](./foundations/i18n.md) | 문자열 키, 확장률, ICU 복수형, 날짜·숫자·통화, 한↔영 대응 |
| 🧪 **라이팅 샘플** | [examples/writing.html](./examples/writing.html) | 거래처 관리 화면 5가지 상황 — 규칙 위반 ↔ DDS 적용 비교 (한/영 토글) |
| 🧭 **DDS 적용 가이드** | [guides/index.html](./guides/index.html) — 여는 법은 [안내](./guides/non-developer-guide.md) | 하는 일별(AI로 화면 만들기 · 화면 정의 · Figma · 코드) 한 장짜리 HTML 길잡이 — 부품 고르기 · 복사용 템플릿(복사 버튼) · AI 요청 문구 · 5분 점검표 · Figma 사용법 · 토큰 넣기. 자세한 규칙은 원문 문서로 연결 |

---

## ⚡ 빠른 시작

### 기획자 · PM (비개발자)
1. **[guides/index.html](./guides/index.html) 한 페이지면 충분합니다** — 부품 고르기, 복사해 쓰는 정의서 · 문구 템플릿, AI 요청 문구, 넘기기 전 점검표. GitHub에서는 코드로 보이니 [여는 법](./guides/non-developer-guide.md)을 따르세요
2. 문구 리뷰는 [writing-checklist.md](./foundations/writing-checklist.md) 점검표로

### 디자이너
1. [design.md](./design.md) 의 "디자인 철학" 섹션부터 읽기
2. [foundations/colors.md](./foundations/colors.md) 의 Semantic 토큰 매트릭스 숙지
3. Figma 작업 시 `Semantic` 토큰만 사용 (Primitive 직접 사용 금지)
4. 새 컴포넌트는 [components/README.md](./components/README.md) 의 문서 템플릿을 따라 정리

### 개발자
1. [design.md](./design.md) 의 "코드 매핑 핵심 규칙" 7가지 확인
2. **[dist/tokens.css](./dist/) 를 import** — 값이 실제 hex/px로 해석된 드롭인 토큰 (Tailwind는 `dist/tokens.tailwind.js` preset)
3. 컴포넌트 구현 시 [components/](./components/) 의 props·states 시그니처 참고
4. 모든 인터랙션에 [foundations/motion.md](./foundations/motion.md) 의 Duration·Easing 토큰 적용

### AI 에이전트 (LLM)
이 저장소는 raw URL로 직접 읽도록 설계되어 있습니다.

```
https://raw.githubusercontent.com/<owner>/dds-design-system/main/design.md
```

변환 워크플로우:
1. Figma `get_metadata` → 페이지 구조 파악
2. `search_design_system` → 토큰·컴포넌트 인덱스
3. `get_variable_defs` → 변수 값 추출
4. `get_design_context` → 코드 생성 컨텍스트
5. 이 저장소 문서 참조하여 **Semantic 토큰만 출력**

자세한 규칙: [design.md § LLM 에이전트 워크플로우](./design.md#-llm-에이전트-변환-워크플로우)

---

## 📂 폴더 구조

```
Dongwha_DDS/
├── README.md                ← 지금 보는 파일
├── design.md                ← 인덱스 (단일 진실 소스)
├── foundations/             ← 디자인 토큰·규범 (문서 10 + W3C 토큰 JSON 3)
│   ├── colors.md            (+ accent · chart · subtle · 다크 모드)
│   ├── typography.md        (+ 굵기 weight 축)
│   ├── spacing.md · radius.md · state.md · motion.md
│   ├── layout.md            ← Container · Grid · Breakpoint · SNB
│   ├── elevation.md         ← 의미 깊이 레벨
│   ├── writing.md           ← UX 라이팅 (버튼·오류·안내 문구 · 용어 사전)
│   ├── writing-checklist.md ← 리뷰·PR용 1장 점검표
│   ├── i18n.md              ← 다국어 (키 · 복수형 · 날짜/숫자 · 한↔영 대응)
│   ├── DDS_tokens_w3c.json       ← SSOT (primitive→semantic)
│   ├── DDS_tokens_extended.json  ← accent · chart · 굵기 토큰
│   └── DDS_tokens_dark.json      ← 다크 semantic 오버라이드
├── components/              ← 컴포넌트 (문서 12 + 카탈로그)
│   ├── README.md            ← 컴포넌트 카탈로그 · componentKey
│   ├── button.md · input.md · switch.md · checkbox.md · option-group.md
│   ├── table.md · page-header.md · icons.md · tooltip.md
│   ├── skeleton.md          ← 로딩 자리표시
│   ├── feedback.md          ← Toast · Alert · Spinner · Progress · Empty
│   ├── overlay.md           ← Modal · Sheet · Drawer · Popover · Menu
│   └── navigation.md        ← Tabs · Segmented Control · Breadcrumb
├── guides/                  ← DDS 적용 가이드 페이지 index.html (하는 일별 — AI · 화면 정의 · Figma · 코드)
├── scripts/                 ← build_tokens.py (토큰 빌드) · check_hardcoding.py (하드코딩 검사)
├── .github/workflows/       ← validate.yml (하드코딩 검사 + 빌드 검증 CI)
├── dist/                    ← 생성물: tokens.css · tokens.resolved.json · tokens.tailwind.js
└── examples/                ← 데모 (dashboard · layout · feedback · overlay · dark · writing)
```

> `dist/`·`examples/`는 직접 수정 금지. 토큰은 JSON 수정 후 `python3 scripts/build_tokens.py`로 재생성.

---

## 🎨 토큰 한눈에

| 카테고리 | 토큰 패턴 | 예시 |
|----------|-----------|------|
| 컬러 (Semantic) | `--color-<role>-<intent>` | `--color-bg-primary`, `--color-text-danger` |
| 컬러 (Accent·Chart) | `--color-accent-<hue>`, `--color-chart-<n>` | `--color-accent-violet`, `--color-chart-1` |
| 틴트 면 | `--color-bg-<intent>-subtle` | `--color-bg-success-subtle` |
| 간격 | `--space-<n>` | `--space-16` (= 16px) |
| 라디우스 | `--radius-<size>` | `--radius-md` (= 4px) |
| 타이포 | `--heading-<sz>-*` · `--body-<sz>-*` | `--heading-lg-font-size` |
| 굵기 | `--font-weight-<name>` | `--font-weight-medium` (= 500) |
| 레이아웃 | `--container-*` · `--grid-*` · `--snb-width` · `--topbar-h` | `--container-dashboard` (1680), `--snb-width` (270), `--topbar-h` (56 / 모바일 40) |
| 깊이 | `--elevation-<level>` | `--elevation-raised`, `--elevation-modal` |
| 모션 | `--motion-duration-*` · `--motion-easing-*` | `--motion-duration-base` (= 240ms) |

→ 실제 값이 채워진 토큰: **[dist/tokens.css](./dist/)** · 자세한 표·매핑: [foundations/](./foundations/)

---

## 🧩 컴포넌트 한눈에

```
Actions          ▸ Button · Icon Button · Button Stack
Form Inputs      ▸ Input · Switch · Checkbox · Option Group
Feedback         ▸ Tooltip · Skeleton · Toast · Inline Alert · Spinner · Progress · Empty State
Overlay          ▸ Modal · Bottom Sheet · Drawer · Popover · Dropdown Menu
Navigation       ▸ Tabs · Segmented Control · Breadcrumb
Data Display     ▸ Table
Layout           ▸ Page Header
Foundation       ▸ Icon System
```

→ 자세한 변형·상태·코드: [components/README.md](./components/README.md)

---

## 🔗 소스

- **Figma 파일**: [`2026_DDS_v2_배포용`](https://www.figma.com/design/tDGeNJRNR2vCZu5bVdmoNc/2026_DDS_v2_%EB%B0%B0%ED%8F%AC%EC%9A%A9)
- **폰트**: Pretendard
- **모드**: Light · Dark (`[data-theme="dark"]` / OS 자동)

---

## 🛠 기여 방법

1. 새 컴포넌트 추가 시 [components/README.md](./components/README.md) 하단의 **10-섹션 템플릿** 준수
2. 토큰 추가/변경은 Figma 라이브러리 갱신 → 본 저장소 PR
3. 임의 hex/px 값 인라인 금지. **Semantic 토큰만 사용**
4. 모든 컴포넌트는 `prefers-reduced-motion` 미디어쿼리 포함
5. **이모지 아이콘 금지 · 라인 SVG 아이콘만 사용**, **AI스러운 그라데이션 띠/배너·맹목적 고밀도 지양** → [design.md § 디자인 금지 규칙](./design.md#-디자인-금지-규칙-anti-patterns)
6. **UI 문자열 하드코딩 금지** — i18n 키로 작성하고 문안은 [writing.md](./foundations/writing.md) 패턴 준수
7. **PR 전 로컬 검사**: `python3 scripts/check_hardcoding.py` — CI(`validate.yml`)와 동일한 하드코딩 검사. 정당한 예외는 해당 줄에 `dds-allow: <이유>` 주석

---

## 📅 로드맵

- ✅ **토큰 빌드 파이프라인** — `build_tokens.py` → `dist/` (경량 Style Dictionary)
- ✅ **다크 모드** — semantic 다크 토큰 + `[data-theme]` / OS 자동
- ✅ **레이아웃·Elevation·피드백·오버레이** 추가
- ✅ **UX 라이팅 가이드** — [writing.md](./foundations/writing.md) + 한/영 다국어 [i18n.md](./foundations/i18n.md)
- ✅ **내비게이션 컴포넌트** — [navigation.md](./components/navigation.md) (Tabs · Segmented · Breadcrumb) · *Figma 게시 대기*
- ✅ **거버넌스 1단계** — 하드코딩 검사 CI(hex·rgb·간격 px·이모지, `check_hardcoding.py`) + 토큰 빌드 검증(`validate.yml`)
- 🔜 **v2.5 문법 단계** — 제품 문맥 선언 · AI 사용 빈칸 기록 · 컴포넌트 문법 보강(Button→Input→Overlay→Table) · 페이지 패턴 · Figma 부채 정리 → 상세 [design.md § 로드맵](./design.md#-로드맵)
- 🔜 **이후** — 거버넌스 2단계(stylelint · i18n 키 검증) · Code Connect — 문법 단계 뒤로

---

## 📝 변경 이력 (요약)

| 버전 | 변경 |
|------|------|
| 2.4 | **거버넌스 1단계** — 하드코딩 검사 CI(hex·rgb·간격 px·이모지) + 토큰 빌드 검증, 예제 하드코딩 정리(badge subtle 토큰화·스크림 통일), **비개발자 선적용 가이드**(guides/) |
| 2.3 | **내비게이션 컴포넌트** — Tabs(언더라인·pill, 오버플로 스크롤/메뉴), Segmented Control(라디오 그룹 시맨틱), Breadcrumb(3단계·중간 접기). Figma 게시 전 코드 우선 정의 |
| 2.2 | **UX 라이팅 가이드**(보이스·톤, 버튼/오류/안내 문구 규칙, 용어 사전), **다국어(i18n)** 규범(문자열 키·확장률·ICU 복수형·`Intl` 포맷·한↔영 용어 대응) |
| 2.1 | 토큰 빌드 파이프라인(`dist/`), Accent·Chart·Subtle 컬러, 타이포 굵기 축(body 400), Layout·Elevation 파운데이션, SNB(270·좌측), Skeleton·Feedback·Overlay 컴포넌트, **다크 모드**, 디자인 금지 규칙(이모지·그라데이션 띠·고밀도) |
| 2.0 | 3-레이어 토큰, W3C 토큰 export, 오타 정정(neutral 등), 기본 컴포넌트 카탈로그 |

> 상세 이력은 git 커밋 로그 참조.

---

*동화 스마트워크팀 김부영 · 2026*
