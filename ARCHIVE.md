# DDS v2 프로세스 아카이브

> **Dongwha Design System v2**를 어떤 문제 때문에 만들었고, 어떻게 짜여 있고, AI(Figma MCP · Claude Code)로 어떻게 화면 코드를 만들었는지 남기는 기록이다.
> 기준 버전 **v2.6.0 (최종)** · 기록 기간 2026-05 ~ 2026-12 · 2027년부터 유지 모드
>
> | 이 문서 | 다른 문서 |
> |---|---|
> | **왜 · 어떻게 만들었나** (배경 · 구조 · 작업 방식 · 교훈) | 지금 무엇을 해야 하나 → [HANDOVER.md](./HANDOVER.md) |
> | 후임자가 구조를 이해하고 재개할 때 판단 근거로 읽는다 | DDS를 쓰는 법 → [START.md](./START.md) · AI가 지킬 규칙 → [AGENTS.md](./AGENTS.md) |
>
> 이 문서는 **규칙을 새로 정하지 않는다.** 규칙의 원문은 링크한 문서에 있다. 둘이 어긋나면 원문이 맞다.
> 개인 이름 · Figma 파일 키 · 라이브러리 키 · 담당 부서 같은 운영 정보는 적지 않았다 → [HANDOVER.md §1](./HANDOVER.md) · [design.md § 소스 메타](./design.md#-소스-메타)

---

## 0. 한 장 요약

| 질문 | 답 |
|---|---|
| 무엇인가 | 사내 업무 시스템(B2B 운영 도구) 화면의 공통 규칙. **토큰(이름 붙인 값) + 컴포넌트 사용 규칙 + 문구 규칙** |
| 산출물 | 문서(md) · 토큰 파일(`dist/`) · 예시 화면 · 비개발자 가이드(html) · Claude Code 플러그인 · MCP 시제품 |
| 핵심 아이디어 | 사람과 **AI가 같은 문서를 읽고 같은 결과를 내게** 한다. 값이 아니라 이름으로, 추측이 아니라 `[미확인]`으로 |
| 결과 | 같은 화면 요청에서 DDS 문서를 준 AI의 규칙 위반 **20건 → 0건** (2026-11 비교 시연) |
| 지금 상태 | v2.6.0 최종. 정본은 사내 공유 사이트(동화Lab), GitHub 저장소는 보관용 |

---

## 1. 배경과 핵심 문제

### 1.1 배경

| 항목 | 내용 |
|---|---|
| 대상 제품 | 사내 업무 시스템의 **관리자 화면**. ITSM 리뉴얼을 시작으로 거래처 · 주문 · 인사 등으로 확대 |
| 사용자 | IT 부서 담당자. **하루 수 시간 상주**, 같은 화면을 수십 번 연다. 대부분 숙련 사용자 |
| 환경 | 데스크톱 우선(1280~1680 와이드). 모바일은 열람 · 승인만. 한국어 · 영어 기본, 베트남어 일부 |
| 출발점 | 2024년 레거시 디자인 시스템(Figma 배포 파일 + GNB · LNB · SNB 3층 내비게이션). v2가 이를 계승 · 대체 |
| 작업 체제 | 디자이너 1인 + AI. 개발 조직은 각 시스템 팀에 흩어져 있다 |

자세한 제품 문맥 → [design.md § 제품 문맥](./design.md#-제품-문맥--이-시스템은-무엇을-위한-것인가)

### 1.2 해결하려던 문제

| # | 문제 | 현장에서 보인 증상 | DDS의 해결 장치 |
|---|---|---|---|
| 1 | **값이 흩어져 있다** | 화면마다 색상 코드 · px를 직접 씀. 브랜드 색 하나 바꾸려면 전부 찾아야 함 | 3층 토큰 + 빌드 파이프라인. 코드는 `var(--이름)`만 쓴다 (§2.3) |
| 2 | **AI가 그럴듯하게 지어낸다** | 문서 없이 요청하면 AI가 임의 색 · 이모지 아이콘 · 그라데이션 배너 · "확인" 버튼을 만든다 | [AGENTS.md](./AGENTS.md) 절대 규칙 + 금지 규칙 + "모르면 `[미확인]`" (§3.5) |
| 3 | **단어장은 있는데 문법이 없다** | 토큰 · 사양은 있는데 "이 화면에 이 컴포넌트를 써도 되나"를 문서로 판단할 수 없다 | 컴포넌트 문서마다 **§0 선택 기준** · 배치 표 · 원칙의 예외 (v2.5~) |
| 4 | **같은 단어가 여러 뜻** | `primary`가 버튼 위계 · 페이지 표면 · 본문 글자를 모두 가리켜 버튼 배경이 흰색으로 나오는 오류 | 면 `bg/*` vs 누르는 것 `bg/interactive/*` 분리 규칙 ([colors.md §5](./foundations/colors.md)) |
| 5 | **복사본이 낡는다** | 각 시스템이 파일을 복사해 가고 어느 버전인지 모른다. 새 버전이 나와도 영향 범위를 모른다 | `VERSION` 단일 출처 · CHANGELOG ⚠️ 항목 · MIGRATION 대응표 · 플러그인 `/dds:check` |
| 6 | **문구가 제각각** | "확인 / 예 / OK", 다음 할 일이 없는 오류 문구, 하드코딩 문자열 | [writing.md](./foundations/writing.md) 패턴 + [i18n.md](./foundations/i18n.md) 키 규칙 + 30초 체크리스트 |
| 7 | **비개발자가 못 쓴다** | 기획자 · 현업이 md 문서와 토큰 이름을 읽지 못한다 | 한 장짜리 가이드 페이지(`guides/index.html`) — 고르기 · 복사 템플릿 · 점검표 |
| 8 | **사람이 없어도 돌아가야 한다** | 담당자 휴직 · 디자이너 부재 예정 | 유지 모드 · 정본 이전 · 인계 문서 ([HANDOVER.md](./HANDOVER.md)) |

### 1.3 흐름 — 단어장 → 문법 → 배포 → 유지

| 시기 | 버전 | 한 일 | 단계 |
|---|---|---|---|
| 2026-05 ~ 06 | v2.0 · v2.1 | Figma 변수를 W3C 토큰 JSON으로 export, 빌드 파이프라인, 확장 팔레트 · 굵기 축, 레이아웃 · Elevation, **다크 모드**, 오버레이 · 피드백 컴포넌트 | 단어장 |
| 2026-08 | v2.2 ~ v2.4 | UX 라이팅 · i18n, 내비게이션 3종, 상태색 **WCAG AA 대비 정정**, 하드코딩 검사 CI, 비개발자 가이드 | 단어장 · 거버넌스 |
| 2026-09 ~ 10 | v2.5 · v2.6 | 제품 문맥 선언, `AGENTS.md`, Button · Input **문법 보강**, 버전 체계, **Claude Code 플러그인** | 문법 · 배포 |
| 2026-11 ~ 12 | v2.6.0 유지 | 정본을 동화Lab으로, 인계 문서, Figma 변수 정정 · 라이브러리 게시 · 정리본 페이지, DDS MCP 시제품 | 유지 전환 |

전체 이력 → [CHANGELOG.md](./CHANGELOG.md)

### 1.4 방향을 바꾼 판단 두 가지

1. **"형식 · 도구를 더 얹는 것"보다 "빠진 판단을 적는 것"이 먼저다.** v2.4까지 토큰 · JSON · 빌드가 갖춰졌는데도 AI 결과물은 여전히 흔들렸다. 원인은 형식이 아니라 문서가 "언제 쓰는가"를 말하지 않는 데 있었다. 그래서 v2.5에서 Code Connect · MCP를 미루고 §0 선택 기준부터 채웠다 → [design.md § 로드맵](./design.md#-로드맵)
2. **추측을 규칙처럼 쓰지 않는다.** 문서에 답이 없을 때 AI(또는 사람)가 그럴듯하게 채우면, 그 추측이 다음 화면의 "근거"가 된다. 빈칸은 `[미확인: …]`으로 드러내고 기록해 다음 문서 보강의 입력으로 삼았다.

---

## 2. 화면 · 토큰 아키텍처

### 2.1 전체 구성

```
 ┌──────────── 디자인 원천 ────────────┐
 │ Figma 라이브러리                     │   변수(색 · 글꼴) · 컴포넌트 · 텍스트 스타일
 └──────────────┬──────────────────────┘
                │ export (W3C Design Tokens)
 ┌──────────────▼──────────── 저장소 = 단일 진실 소스 ─────────────────────┐
 │ foundations/DDS_tokens_w3c.json       기본 (primitive → semantic 참조) │
 │ foundations/DDS_tokens_extended.json  확장 (accent · subtle · chart)    │
 │ foundations/DDS_tokens_dark.json      다크 테마 semantic 재매핑          │
 │ foundations/motion.md                 모션 · 섀도 상수                   │
 │            │  python3 scripts/build_tokens.py   (VERSION을 헤더에 주입)  │
 │            ▼                                                           │
 │ dist/tokens.css · tokens.resolved.json · tokens.tailwind.js  (생성물)   │
 │                                                                        │
 │ 규칙 문서: design.md · AGENTS.md · foundations/*.md · components/*.md    │
 │ 확인 장치: examples/*.html · index.html · scripts/check_hardcoding.py    │
 └───────┬──────────────────────┬─────────────────────────┬───────────────┘
         │ 파일 복사(버전 고정)   │ 플러그인 · MCP (AI용)    │ build_lab_package.py
 ┌───────▼──────┐     ┌─────────▼──────────┐    ┌─────────▼─────────┐
 │ 소비 시스템    │     │ Claude Code         │    │ 동화Lab (정본)     │
 │ tokens.css    │◀────│ dds:ui 스킬 · 명령   │    │ md · dist · html  │
 │ DDS_VERSION   │     │ DDS MCP (시제품)     │    │                   │
 └──────────────┘     └────────────────────┘    └───────────────────┘
```

### 2.2 저장소 지도

| 경로 | 무엇 | 편집 |
|---|---|---|
| `VERSION` | 버전 단일 출처 | 릴리스 때만 |
| `design.md` | 제품 문맥 · 철학 · 금지 규칙 · 변환 워크플로우 · 로드맵 · 알려진 이슈 | 문서 |
| `AGENTS.md` (`CLAUDE.md`가 임포트) | AI 진입점 — 읽는 순서 · 절대 규칙 · 작업 절차 · 검증 | 문서 |
| `foundations/` | 토큰 원본 JSON 3종 + 색 · 타이포 · 간격 · radius · 상태 · 모션 · 레이아웃 · elevation · 문구 · i18n 문서 | JSON이 원본 |
| `components/` | 컴포넌트 13개 문서 + 카탈로그(`README.md`) | 문서 |
| `dist/` | 빌드 산출물 | **직접 편집 금지** |
| `examples/` · `index.html` | 기준 화면 · 컴포넌트 쇼케이스 | 하드코딩 검사 대상 |
| `guides/` | 비개발자 가이드 페이지 | 하드코딩 검사 대상 |
| `scripts/` | `build_tokens.py` · `check_hardcoding.py` · `build_lab_package.py` | 코드 |
| `plugins/dds/` | Claude Code 플러그인 (명령 3 · 스킬 1 · 시작 알림 훅) | 플러그인 버전 별도 |
| `mcp/dds-server/` | DDS MCP 로컬 시제품 (읽기 전용 툴 6개) | 배포 안 함 |
| `CHANGELOG.md` · `MIGRATION.md` | 변경 이력 · 소비자 갱신 절차와 대응표 | 릴리스 때 |
| `metrics/` | 실험 자료 — **로컬 전용, 저장소 미포함** | 참조 금지 |

### 2.3 토큰 3층 구조

```
Primitive        →   Semantic                       →   Component
green-500            Color/bg/interactive/primary        Button primary · hover · disabled
neutral-900          Color/text/primary                  Input label
(원시 값, 직접 참조 금지)  (의미 — UI는 여기만 쓴다)           (변형 · 상태 — 컴포넌트 문서에 정의)
```

| 분류 | Figma · 문서 표기 | 코드 표기 | 원문 |
|---|---|---|---|
| 색 | `Color/bg/interactive/primary` | `var(--color-bg-interactive-primary)` | [colors.md](./foundations/colors.md) |
| 간격 | `spacing/16` | `var(--space-16)` | [spacing.md](./foundations/spacing.md) — 8pt 그리드 |
| 모서리 | `border/radius/md` | `var(--radius-md)` | [radius.md](./foundations/radius.md) |
| 글자 | `Heading/lg` · `body/md/regular` (Text Style) | 클래스 · 유틸로 매핑 | [typography.md](./foundations/typography.md) — Pretendard |
| 모션 | duration · easing | `var(--motion-*)` + `prefers-reduced-motion` | [motion.md](./foundations/motion.md) |
| 레이아웃 | container · grid · breakpoint · section/block gap | `var(--container-*)` · `var(--layout-*)` | [layout.md](./foundations/layout.md) |
| 깊이 | raised · overlay · modal | shadow 매핑 | [elevation.md](./foundations/elevation.md) |

**표기 변환 규칙:** 슬래시 경로를 하이픈으로 잇고 앞에 `--`를 붙인다. 실제 이름은 반드시 `dist/tokens.css`에서 확인한다 — 문서에 있어도 파일에 없으면 없는 토큰이다.

### 2.4 혼동이 잦은 두 구분

| 구분 | 규칙 | 틀리면 |
|---|---|---|
| **면 vs 누르는 것** | 배경 면은 `bg/*`, 버튼 · 링크처럼 누르는 것은 `bg/interactive/*` · `text/interactive/*` | 메인 버튼이 흰색으로 나온다 (v2.5에서 정정한 실제 오류) |
| **`primary` 세 가지 뜻** | 버튼 위계 primary → `bg/interactive/primary`(브랜드 green) · `bg/primary` → 페이지 표면(흰색) · `text/primary` → 본문 글자 | 같은 단어라 AI가 가장 자주 섞는다 |

### 2.5 테마

| 방식 | 동작 |
|---|---|
| 수동 | `<html data-theme="dark">` · `data-theme="light"` |
| 자동 | 속성이 없으면 OS 설정(`prefers-color-scheme`)을 따른다 |
| 원리 | 다크는 **semantic 토큰만 재매핑**한다. 컴포넌트 코드는 테마를 몰라도 된다 |
| 한계 | Figma에는 다크 모드가 없다. 다크 값은 토큰 JSON에만 있다 (§4.3) |

### 2.6 화면 아키텍처

**화면 유형과 기본 표현**

| 화면 유형 | 기본 구성 | 기준 예시 |
|---|---|---|
| 목록 + 필터 | Page Header → 필터 → [Table](./components/table.md). **목록을 카드로 만들지 않는다** | [examples/writing.html](./examples/writing.html) |
| 상세 | Page Header + 섹션 블록, 보조 정보는 Tabs | — |
| 등록 · 수정 폼 | 라벨 위 입력칸, 필드 간격 `--layout-block-gap`, 하단 버튼 묶음 | [examples/writing.html](./examples/writing.html) |
| 대시보드 | 와이드 멀티컬럼 · SNB · 카드 요약(대시보드에만 카드) | [examples/dashboard.html](./examples/dashboard.html) |
| 뼈대 | Topbar(`--topbar-h`) · Container · 12컬럼 그리드 · Breakpoint `md`(768) 미만은 축약형 | [examples/layout.html](./examples/layout.html) |

**primary 버튼 1개 · 위치 규칙은 화면 유형별 표**를 따른다 → [button.md §12](./components/button.md)

**컴포넌트 카탈로그** (전체와 componentKey 인덱스 → [components/README.md](./components/README.md))

| 분류 | 컴포넌트 |
|---|---|
| Actions | Button (Icon Button · Button Stack 포함) |
| Form Inputs | Input · Switch · Checkbox · Option Group |
| Feedback · Overlay | Tooltip · Skeleton · Feedback(Toast · Alert · Spinner · Progress · Empty) · Overlay(Modal · Sheet · Drawer · Popover · Menu) |
| Navigation | Tabs · Segmented Control · Breadcrumb |
| Data Display · Layout | Table · Page Header |
| Foundation | Icon System (라인 SVG 한 세트, `stroke="currentColor"`) |

### 2.7 문서 아키텍처 — 사양 + 문법

컴포넌트 문서는 두 층을 같이 갖는다. 템플릿 → [components/README.md](./components/README.md)

| 층 | 답하는 질문 | 절 |
|---|---|---|
| **사양** | 무엇인가 — 변형 · 크기 · 상태 · 토큰 · 접근성 | §1 이후 |
| **문법** | 언제 · 어디에 쓰는가 — 대안과의 구분, 기본값, 글자 수 · 넘침, 로딩, 배치, 원칙의 예외 | **§0 선택 기준** · 배치 절 · Do/Don't |

문법이 완성된 기준선: [navigation.md](./components/navigation.md) · [button.md](./components/button.md) · [input.md](./components/input.md). Overlay · Table은 사양만 있다.

---

## 3. 디자인-투-코드 워크플로우 (Figma MCP + Claude Code)

### 3.1 전체 흐름

```
[1] 요청 정리        화면 유형 · 들어갈 것 · 상태를 적는다
      │
[2] 규칙 로드        AGENTS.md → design.md 제품 문맥 · 금지 규칙 → 컴포넌트 §0 → 토큰 문서
      │             (소비 저장소: dds:ui 스킬이 고정 버전의 문서를 자동으로 읽는다)
[3] 디자인 읽기      Figma MCP — 구조 → 컴포넌트 식별 → 변수 → 코드 컨텍스트 · 스크린샷
      │
[4] 변환 8단계       컴포넌트 → 변형 → 토큰 → 상태 → 타이포 → 모션 → 문구 → 검증
      │
[5] 자가 보고        하드코딩 0 · 문자열 0 · primary 개수 · 이모지 0 · [미확인] 목록
      │
[6] 자동 검사        check_hardcoding.py · 토큰 빌드 diff
      │
[7] 사람 검수        5분 점검표 → [미확인]은 문서 빈칸으로 기록
```

### 3.2 변환 8단계 — 단계별 근거 문서

원문 → [design.md § LLM 에이전트 변환 워크플로우](./design.md#-llm-에이전트-변환-워크플로우)

| 단계 | 할 일 | 근거 | 흔한 실수 |
|---|---|---|---|
| 1. 컴포넌트 식별 | Figma 인스턴스 이름 → 카탈로그 매핑. **§0 선택 기준으로 맞는지 먼저 판단** | [components/README.md](./components/README.md) | 비슷한 것을 새로 만든다 |
| 2. 변형 매핑 | Variant props → 코드 props | 각 컴포넌트 문서 | Figma 변형 이름과 문서 이름이 다른 경우(§4.3) |
| 3. 토큰 추출 | Figma 변수 → semantic 토큰 이름 | [colors.md](./foundations/colors.md) 등 | 값(hex)을 그대로 옮긴다 · primitive를 직접 쓴다 |
| 4. 상태 정의 | `:hover` · `:focus-visible` · `:disabled` · `[data-state]` | [state.md](./foundations/state.md) | 포커스 링 누락 |
| 5. 타이포 | Text Style 이름 → 클래스 | [typography.md](./foundations/typography.md) | font-size를 px로 직접 지정 |
| 6. 모션 | 레시피 우선순위 + `prefers-reduced-motion` | [motion.md §10](./foundations/motion.md) | reduced-motion 누락 |
| 7. 문구 | i18n 키 + 문구 패턴 | [writing.md §10](./foundations/writing.md) · [i18n.md §11](./foundations/i18n.md) | "확인" 버튼 · 하드코딩 문자열 |
| 8. 검증 | 임의 px · hex · 하드코딩 문자열 잔존 확인 | [AGENTS.md §3.3](./AGENTS.md) | 자가 보고 생략 |

### 3.3 Figma MCP 사용법

| 목적 | 도구 | 주의 |
|---|---|---|
| 페이지 · 프레임 구조 파악 | `get_metadata` | 큰 페이지는 노드 단위로 좁혀서 |
| 생김새 확인 | `get_screenshot` | 코드 결과와 나란히 비교용 |
| 변수 값 | `get_variable_defs` | **노드를 선택해야 해서 일부만 수집된다.** 전체 토큰은 저장소의 export JSON · `dist/tokens.css`가 기준 |
| 컴포넌트 · 토큰 검색 | `search_design_system` | 결과의 이름을 카탈로그와 대조 |
| 코드 생성 컨텍스트 | `get_design_context` | 받은 코드의 값(hex · px)은 **토큰 이름으로 치환**한다. 그대로 쓰지 않는다 |
| Figma에 쓰기(정리본 페이지 등) | `use_figma` | 작성 도구에서 쓸 수 없는 글꼴이 있다 — 정리본은 대체 글꼴로 만들고 레이어 이름에 원래 텍스트 스타일 이름을 남겼다 |

**Figma를 그대로 믿지 않는다.** v2.6.0 시점의 Figma에는 문서와 어긋난 곳이 있다(다크 모드 없음, 일부 componentKey 오류, 변수 미연결 컴포넌트 등 → §4.3). **문서와 Figma가 다르면 문서가 기준이고, 차이는 알려진 이슈에 기록한다.**

### 3.4 Claude Code — 세 가지 작업 장소

| 장소 | AI가 읽는 규칙 | 방법 |
|---|---|---|
| **DDS 저장소 자체** (문서 편집) | 이 저장소의 `AGENTS.md` (`CLAUDE.md`가 임포트해 자동 로드) | 그냥 연다. §3.2 문서 편집 · §3.3 검증 · §3.4 릴리스 절차를 따른다 |
| **소비 저장소 — 플러그인 있음** | 프로젝트의 `DDS_VERSION`에 고정된 버전 태그의 문서 | `/dds:init`(처음) · `/dds:check`(읽기 전용 비교) · `/dds:upgrade`(올리기). 화면 요청은 `dds:ui` 스킬이 자동 적용 → [plugins/dds/README.md](./plugins/dds/README.md) |
| **소비 저장소 — 플러그인 없음** | 첨부하거나 `AGENTS.md` 경로를 적어 준 문서 | 소비 저장소 `CLAUDE.md`에 적용 스니펫 → [AGENTS.md §5](./AGENTS.md) |

**버전 고정이 핵심이다.** 프로젝트는 v2.5.0인데 AI가 최신 문서를 읽으면 v2.6.0에만 있는 토큰을 써서 화면이 깨진다. 플러그인 · MCP 모두 "프로젝트에 고정된 버전의 문서"를 기본으로 읽게 설계했다.

### 3.5 핵심 프롬프트 원칙

| # | 원칙 | 왜 | 프롬프트에 쓰는 법 |
|---|---|---|---|
| 1 | **규칙 문서를 먼저 읽게 한다** | 문서 없이는 AI가 색 · 문구를 지어낸다 (위반 20건 → 0건의 차이) | "첨부한 AGENTS.md를 먼저 읽고 그 규칙대로" |
| 2 | **값이 아니라 이름으로** | 값은 테마 · 버전에 따라 바뀐다 | "tokens.css의 토큰 이름만, 색상 코드 · px 직접 금지" |
| 3 | **모르면 지어내지 말고 표시** | 추측이 다음 화면의 근거가 된다 | "문서에 없는 판단은 `[미확인: 무엇]`으로" |
| 4 | **정량 제약으로 쓴다** | "깔끔하게"는 해석되지만 "1개"는 검사된다 | "primary 버튼 1개", "필드 간격 `--layout-block-gap`" |
| 5 | **형용사를 넣지 않는다** | "예쁘게 · 모던하게"는 AI 취향을 불러와 그라데이션 · 이모지가 나온다 | 화면 유형 · 들어갈 것 · 상태만 쓴다 |
| 6 | **자가 보고를 요구한다** | 검수 시간을 줄이고 빈칸을 모은다 | "끝나면: 사용한 부품 / primary 개수 / `[미확인]` 목록" |
| 7 | **컴포넌트는 §0부터** | 맞지 않는 컴포넌트를 사양대로 정확히 만드는 실수가 가장 비싸다 | "컴포넌트 문서의 §0 선택 기준으로 고른 근거를 적어" |
| 8 | **버전을 명시한다** | 문서 버전 ≠ 프로젝트 버전이면 없는 토큰을 쓴다 | 플러그인이 대신한다. 없으면 "DDS v2.6.0 기준" |
| 9 | **큰 문서를 통째로 주지 않는다** | 길면 중요한 규칙을 놓친다 | 항상 3종(AGENTS · design · tokens.css) + 화면에 필요한 컴포넌트 문서만 |
| 10 | **도구 설명은 AI를 위한 UX 라이팅** | AI는 설명만 보고 언제 무엇을 부를지 정한다 | 스킬 · MCP 툴 description에 "언제 쓰는가"와 "먼저 할 일"을 쓴다 |

### 3.6 프롬프트 템플릿

**A. 요청서로 화면 만들기** — 원문은 [START.md §1](./START.md)

```
첨부한 DDS 문서(AGENTS.md)를 먼저 읽고, 그 규칙대로 아래 화면을 만들어줘.

■ 화면: [거래처 등록]
■ 유형: [목록 / 상세 / 등록·수정 폼 / 대시보드]
■ 들어갈 것: [필드 · 열 · 버튼을 나열]
■ 상태: [빈 화면 · 오류 · 로딩 중 보여줄 것]

제약:
- 색 · 간격은 tokens.css의 토큰 이름만 쓰고, 색상 코드나 px를 직접 쓰지 말 것
- 초록(primary) 버튼은 화면에 1개
- 버튼은 동사로, "확인 / 예 / OK" 금지
- 문서에 없는 판단은 지어내지 말고 [미확인: 무엇]으로 표시

끝나면 알려줘: 사용한 부품 / 초록 버튼 개수 / [미확인] 목록
```

**B. Figma 프레임을 코드로** — Claude Code + Figma MCP

```
이 Figma 프레임을 DDS 규칙으로 구현해줘: [Figma 프레임 링크]

순서:
1. get_metadata · get_screenshot으로 구조와 생김새를 먼저 파악
2. 인스턴스마다 DDS 컴포넌트 카탈로그의 어느 것인지 매핑하고, §0 선택 기준으로 맞는지 판단
3. get_design_context가 준 값(hex · px)은 쓰지 말고 dist/tokens.css의 토큰 이름으로 바꿀 것
4. design.md의 변환 8단계를 따를 것
5. Figma와 DDS 문서가 다르면 문서를 따르고, 차이를 목록으로 알려줘

끝나면 자가 보고: 하드코딩 값 0건 / 하드코딩 문자열 0건 / primary 개수 / 이모지 0건 / [미확인] 목록
```

**C. 문구만 검수**

```
foundations/writing.md와 writing-checklist.md 기준으로 이 화면의 문구를 검수해줘.
위반마다: 원문 / 어긋난 규칙(절 번호) / 고친 문구.
규칙에 없는 취향 의견은 넣지 말 것.
```

**D. DDS 문서 고치기** (저장소 안에서, 재개 시)

```
AGENTS.md §3.2 절차대로 [components/overlay.md]에 §0 선택 기준을 보강해줘.
기준선은 button.md · navigation.md.
기존 ## 절 번호는 바꾸지 말고, 다른 문서와 모순이 생기면 둘 다 고치거나 알려진 이슈에 적어.
끝나면 design.md 로드맵 · 알려진 이슈도 같이 갱신하고, 커밋은 하지 마.
```

### 3.7 검수 — 자동과 사람

| 단계 | 무엇 | 걸러내는 것 |
|---|---|---|
| 자동 | `python3 scripts/check_hardcoding.py` (`*.html` 대상, CI와 동일) | hex · `rgb()` · 간격 px · 이모지. 정당한 예외는 그 줄에 `dds-allow: <이유>` — 이유 없는 예외는 반려 |
| 자동 | `python3 scripts/build_tokens.py && git diff --stat dist/` | 토큰 JSON과 `dist/` 불일치 (diff가 비어야 정상) |
| 사람 | 5분 점검표 — primary 1개 · `var(--…)` 사용 · 이모지 없음 · 동사 버튼 · `[미확인]` 목록 확인 | 자동 검사가 못 보는 판단 |
| 기록 | `[미확인]` 목록 → [HANDOVER.md §5.3](./HANDOVER.md) | AI 잘못이 아니라 **문서의 빈칸**. 재개 때 보강 우선순위가 된다 |

### 3.8 배포 경로

| 경로 | 대상 | 상태 (2027~) |
|---|---|---|
| 동화Lab 업로드 묶음 (`scripts/build_lab_package.py` → `dongwhalab/`) | 모든 사람. HTML은 토큰을 안에 넣어 한 파일로 열리게 만든다 | **정본** |
| GitHub 태그 + Claude Code 플러그인 | 이미 플러그인을 설치한 프로젝트 | 보관 저장소가 남아 있는 동안 v2.6.0 기준 동작 |
| DDS MCP (`mcp/dds-server/`) | 시험 사용자 | 로컬 시제품. 전사 MCP 등록부 등록은 협의 전 |

MCP 설계에서 남길 결정: 버전을 안 주면 프로젝트 고정 버전 · 문서는 절 단위로 단계적으로 찾게 · 오류에는 다음에 할 일 · 버전별 캐시 · 설치 없음. **서버 방식이 바뀌어도 툴 이름 · 설명 · 응답 설계는 그대로 간다** → [mcp/dds-server/README.md](./mcp/dds-server/README.md)

---

## 4. 유지보수 유의사항

### 4.1 유지 모드 — 해도 되는 것 · 하지 않는 것

원문 → [HANDOVER.md §2](./HANDOVER.md)

| Do | Don't |
|---|---|
| 오타 · 깨진 링크 수정 | 새 컴포넌트 · 새 규칙 · 새 토큰 추가 |
| 문서끼리 어긋난 곳을 **알려진 이슈에 기록** | 토큰 **이름** 변경 · 삭제 — 모든 사용처가 깨진다 |
| 문의 중 "없어서 못 쓴다"를 HANDOVER §5.3에 한 줄 | 토큰 **값** 조정 — 화면 색이 전부 바뀐다. 디자이너 판단 필요 |
| 문서를 고쳤으면 CHANGELOG "유지 모드 정정" 절에 날짜와 한 줄 | 문의에 답하려고 규칙을 지어내기 |
| 운영 정보(담당 · 주소) 갱신 | `dist/` 생성 파일 직접 편집 |

> **판단이 안 서면 하지 않는다.** 바꾸지 않은 DDS는 낡을 뿐이지만, 잘못 바꾼 DDS는 모든 화면을 깨뜨린다.

### 4.2 구조상의 함정

| 함정 | 무엇이 깨지나 | 지킬 것 |
|---|---|---|
| `dist/`를 직접 고친다 | 다음 빌드에서 사라지고 CI가 불일치로 실패 | JSON 수정 → `build_tokens.py` → `dist/` 함께 커밋 |
| `##` 절 번호를 바꾼다 | 다른 문서 · 플러그인 · AI가 `§3` · 앵커로 참조하는 링크 | 새 절은 뒤에 붙이거나 §0 · 하위 절로 |
| 한쪽 문서만 고친다 | 문서끼리 모순 — AI가 어느 쪽을 따를지 매번 달라진다 | 둘 다 고치거나 알려진 이슈에 기록 |
| PATCH라서 안심한다 | **⚠️ 확인 필요** 항목은 토큰 파일을 새로 받아도 코드가 안 고쳐진다 | CHANGELOG ⚠️ 항목 → MIGRATION 대응표의 "찾기" 명령 |
| v2.4.0 이전 `tokens.css` 헤더 | 내용과 무관하게 전부 `v2.0`으로 찍혀 있다 | CHANGELOG "먼저 읽어주세요" 판별표로 실제 버전 추정 |
| 플러그인 버전 = DDS 버전이라 생각 | 별개다. DDS 릴리스 때 플러그인 버전을 올리지 않는다 | 플러그인 태그는 `dds--vX.Y.Z`, DDS 태그는 `vX.Y.Z` |
| GitHub 보관 저장소를 지운다 | 설치된 플러그인 · MIGRATION의 다운로드 주소가 실패 | 지우지도 갱신하지도 않는다 → [HANDOVER.md §1.2](./HANDOVER.md) |
| 실험 자료(`metrics/`)를 인용 | 로컬 전용 비공개 자료 | 커밋 · 참조 · 인용 금지 |
| componentKey를 지어낸다 | Figma 연결 오류 | 미발급은 "미발급"으로 둔다 |

### 4.3 v2.6.0 시점의 알려진 결함 — 쓸 때 우회가 필요한 것

원문 → [design.md 끝 "알려진 이슈"](./design.md) · [HANDOVER.md §5.1](./HANDOVER.md)

| 결함 | 지금의 우회 |
|---|---|
| 다크 모드에서 기본 Toast 글자가 안 보임 | 다크 지원 화면은 `*-subtle` 면 + `Color/text/{intent}` 조합 Toast. 반전 글자 토큰 부재 |
| `Color/text/interactive/secondary` 다크 대비 미달 | 다크 지원 화면의 보조 링크는 `Color/text/secondary` |
| Select · Textarea · Date Picker 문서 없음 | 네이티브 요소 + Input의 States · Tokens. `[미확인: 컴포넌트 부재]` 표시 |
| 스크림 · 고정폭 글꼴 토큰 없음 | 예시 화면에서만 예외 처리 (`dds-allow`) |
| 베트남어 미반영 | i18n.md는 한↔영만. 확장률 · 글리프 확인 필요 |
| Figma 다크 모드 없음 · 입력칸 크기 변형 없음 · 변수 미연결 컴포넌트 | 코드는 토큰 파일 기준. Figma 수정은 재개 시 |
| Table · Page Header의 componentKey가 엉뚱한 노드를 가리킴 | Figma에 해당 컴포넌트 없음. 문서 사양대로 구현 |
| Button 변형 이름이 문서(6종)와 Figma(type × style)가 다름 | 대응표 `[미확인]`. 문서 이름 기준 |
| Navigation 3종 Figma 미게시 | 문서 사양대로 그리고 "DDS 사양 준수" 표기 |

### 4.4 재개할 때 순서

1. 정본을 어디서 관리할지 정한다 — GitHub 저장소 재사용 또는 동화Lab만. 빌드 · 검사 스크립트는 저장소에 있다
2. 유지 모드 동안 쌓인 요청([HANDOVER.md §5.3](./HANDOVER.md))으로 우선순위를 매긴다
3. 멈춘 로드맵 — **Overlay → Table 문법 보강 → 페이지 패턴 4종 → Figma 부채 정리** 순 (B2B 화면 출현 빈도순)
4. 형식 · 도구(stylelint · i18n 키 검증 · Code Connect · 전사 MCP 등록)는 **문법이 채워진 뒤에** — §1.4의 판단
5. 버전을 낼 때는 [AGENTS.md §3.4](./AGENTS.md) 8단계: 버전 결정 → `VERSION` → 빌드 → CHANGELOG(추가 / 변경 / ⚠️) → MIGRATION 대응표 → 검증 → 커밋 · 태그 → Release · 공지

### 4.5 판단이 갈릴 때 — 판별 질문

| 질문 | 예 → | 아니오 → |
|---|---|---|
| 문서에 그 규칙이 있는가? | 따른다 | `[미확인]`으로 표시하고 기록. 지어내지 않는다 |
| 있는 컴포넌트 중 가까운 것이 있는가? | 그것을 쓰고 차이를 `[미확인]`으로 | 만들지 않는다. 요청으로 기록 |
| 토큰 **이름**이 바뀌는가? | MAJOR — 유지 모드에서는 하지 않는다 | 다음 질문 |
| 토큰 **값**이 바뀌는가? | 디자이너 판단 필요 — 유지 모드에서는 하지 않는다 | 문서 정정이면 진행 + CHANGELOG 한 줄 |
| 새 화면이 기준 예시와 나란히 놓였을 때 이질감이 없는가? | 통과 | [design.md "우리 화면답다"](./design.md) 기준으로 다시 |
| 이것이 DDS가 상정한 제품(상주 사용 · 숙련자 · 데이터 중심)에 맞는가? | 진행 | 제품 문맥에서 다시 추론 |

---

## 부록 A. 용어

| 용어 | 뜻 |
|---|---|
| 토큰 | 색 · 간격 · 글자 등에 붙인 이름. 코드는 값 대신 이름을 쓴다 |
| Primitive / Semantic | 원시 값(색 램프 50~900) / 의미 이름(`bg/primary`). UI는 Semantic만 |
| 단어장 · 문법 | 토큰 · 사양(무엇인가) / 사용 규칙(언제 · 어디에) |
| §0 선택 기준 | 컴포넌트 문서 맨 앞, "이 컴포넌트가 맞는가"를 대안과 비교해 판단하는 표 |
| `[미확인: …]` | 문서에 답이 없음을 드러내는 표시. 추측의 대체물 |
| ⚠️ 확인 필요 | 토큰 파일을 새로 받아도 고쳐지지 않아 코드를 직접 고쳐야 하는 변경 |
| 소비 저장소 | DDS 토큰을 복사해 쓰는 각 시스템의 저장소 |
| 고정 버전 | 소비 저장소의 `DDS_VERSION`에 적힌 버전. AI는 이 버전의 문서를 읽는다 |
| 정본 | 최종 기준 자료. 2027년부터 동화Lab |

## 부록 B. 처음 읽는 사람을 위한 순서

| 순서 | 문서 | 읽는 시간 |
|---|---|---|
| 1 | 이 문서 §0 · §1 | 10분 |
| 2 | [HANDOVER.md](./HANDOVER.md) §0 · §2 · §3 | 10분 |
| 3 | [design.md](./design.md) 제품 문맥 · 금지 규칙 | 10분 |
| 4 | [AGENTS.md](./AGENTS.md) 전체 | 10분 |
| 5 | [START.md](./START.md) — 실제로 화면 하나를 AI로 만들어 보고 §3.7로 검수 | 30분 |
| 6 | 필요할 때 [components/](./components/) · [foundations/](./foundations/) | — |
