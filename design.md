# Dongwha Design System (DDS)

> 동화 디자인시스템의 단일 진실 소스(SSOT). 현재 버전은 [`VERSION`](./VERSION) · 변경 이력은 [CHANGELOG.md](./CHANGELOG.md).
> AI 에이전트와 사람이 모두 읽기 좋은 구조로 정리한 디자인 가이드.

---

## 🧭 제품 문맥 — 이 시스템은 무엇을 위한 것인가

> **모든 문서에 앞서 읽는 전제.** 토큰·컴포넌트 문서가 답하지 않는 판단은 이 문맥에서 추론한다.
> `[미확인]` 표시는 아직 답이 없는 항목이다. AB 실험(로드맵 v2.5 항목 2) 중에 채운다.

### 어떤 제품인가

| 항목 | 내용 |
|---|---|
| 제품 유형 | **사내 업무 시스템(B2B 운영 도구) 전반.** ITSM 리뉴얼을 시작으로 거래처·주문·인사 등 다른 사내 시스템의 **관리자 화면**으로 확대한다 |
| 대표 화면 유형 | 목록+필터 · 상세 · 등록/수정 폼 · 마스터 관리 · 다중 탭·폼 복합 화면 · 대시보드 |
| **아닌 것** | 마케팅 사이트 · 소비자 앱 · 랜딩 페이지 · 게임. **첫인상이 아니라 매일의 반복 사용**을 위한 시스템이다 |

### 누가, 어떻게 쓰는가

| 항목 | 내용 |
|---|---|
| 사용자 | **디지털혁신실(IT 부서) 담당자**가 주 사용자. 시스템 운영·관리 업무를 수행한다 |
| 사용 패턴 | **하루 수 시간 상주.** 같은 화면을 수십 번 연다. 대부분 숙련 사용자이며 처음 보는 사람은 소수다 |
| 기기 | **데스크톱 우선** (1280~1680 와이드). 모바일도 쓰지만 **보기·승인 수준**이며 웹만큼 깊지 않다 — `md`(768) 미만에서는 열람·승인 흐름만 축약형으로 제공하고, 등록·편집 등 깊은 작업은 데스크톱 전제로 설계한다 |
| 언어 | **다국어 필수.** 한국어·영어는 기본 지원, **베트남어**는 일부 화면·사용자에 한해 지원. 모든 UI 문자열은 i18n 키로 → [i18n.md](./foundations/i18n.md). ⚠️ 베트남어는 i18n.md에 아직 미반영 (§ 알려진 이슈) |

### 그래서 이렇게 생겼다 — 판단의 근거

위 문맥이 DDS의 규칙을 결정했다. **문서에 없는 상황도 같은 논리로 판단한다.** 링크가 있는 항목은 이미 문서화된 규칙, 없는 항목은 이 문맥에서 도출한 원칙이다.

- **상주 사용 → 절제된 채도.** 눈이 피로하지 않게. 브랜드 green은 주요 액션에만, 장식 그라데이션·배너 금지 → [§ 금지 규칙](#-디자인-금지-규칙-anti-patterns)
- **반복 사용 → 예측 가능성이 신선함보다 우선.** 같은 역할은 항상 같은 자리·같은 모양. 화면마다 새로운 시도를 하지 않는다
- **숙련 사용자 → 설명은 짧게, 경로는 빠르게.** 온보딩식 안내·환영 문구 배제. 키보드 조작·일괄 처리를 우선 고려
- **데이터 중심 → 표가 기본 표현.** 목록은 [Table](./components/table.md)로. 카드는 대시보드 요약에 한정하고 **목록을 카드로 만들지 않는다**
- **데스크톱 우선 → 와이드 멀티컬럼이 기본**, 모바일은 축약형. 모바일 우선으로 설계하지 않는다 → [layout.md §5](./foundations/layout.md)
- **업무 오류는 비용 → 파괴적 액션은 항상 확인 단계**, 오류 문구에는 항상 "다음에 할 일" → [button.md § Do/Don't](./components/button.md) · [writing.md](./foundations/writing.md)
- **읽기 쉬운 밀도 → 욱여넣지 않되, 데이터 그리드는 고밀도 허용** → [§ 금지 규칙 3](#-디자인-금지-규칙-anti-patterns)
- **장시간 응시 → 대비는 WCAG AA 이상**, 다크 모드 지원 → [colors.md](./foundations/colors.md)

### "우리 화면답다"의 기준

새 화면이 아래와 나란히 놓였을 때 **이질감이 없어야 한다.** 판단이 갈리면 이 화면들을 열어 비교한다.

| 화면 | 유형 | 기준이 되는 것 |
|---|---|---|
| [examples/writing.html](./examples/writing.html) | 목록 + 폼 (거래처 관리) | 문구 · 상태 · 빈 상태 처리 |
| [examples/dashboard.html](./examples/dashboard.html) | 대시보드 | 와이드 레이아웃 · SNB · 카드 요약 |
| [examples/layout.html](./examples/layout.html) | 레이아웃 뼈대 | 간격 리듬 · 컨테이너 · 그리드 |
| `[미확인]` ITSM 실서비스 화면 1~2개 | 실제 제품 | 문서가 아닌 **실제 결과물**의 기준. AB 실험 조건 B 화면 중에서 선정한다 |

> 예제 3종은 컴포넌트 시연용이라 "실제 제품"의 기준으로는 부족하다. **ITSM 실서비스 화면을 여기 추가하는 것이 로드맵 v2.5 항목 1의 완료 조건**이다.

### 레거시와의 관계

2024 `동화디자인시스템_배포용`(GNB·LNB·SNB 3층 내비게이션)을 DDS v2가 **계승·대체**한다. 용어 대응은 [navigation.md §7.2](./components/navigation.md). 레거시 실측값(헤더 높이 등)은 근거로 인용하되, **새 화면은 DDS v2 토큰만 쓴다.** `[미확인]` 레거시 시스템 병행 운영 여부·기간

---

## 📚 문서 구조

### Foundations (디자인 토큰)

| 문서 | 내용 |
|------|------|
| [Colors](./foundations/colors.md) | Primitive · Semantic 컬러 토큰, 32-슬롯 매트릭스 |
| [Typography](./foundations/typography.md) | Heading · Body 스케일, Pretendard, Letter Spacing |
| [Spacing](./foundations/spacing.md) | 8pt 그리드, `spacing/0` ~ `spacing/64` |
| [Radius](./foundations/radius.md) | `border/radius/sm` ~ `rounded` |
| [State](./foundations/state.md) | default · hover · focus · disabled · error · loading |
| [Motion](./foundations/motion.md) | Duration · Easing · 인터랙션 레시피 10종 |
| [Layout](./foundations/layout.md) | 간격 리듬(섹션·블록·스택) · Container · 12컬럼 Grid · Breakpoint |
| [Elevation](./foundations/elevation.md) | 의미 깊이 레벨(raised·overlay·modal…) ↔ shadow 매핑, "선 대신 깊이" |
| [UX Writing](./foundations/writing.md) | 보이스·톤, 문장 규칙, 버튼·오류·안내 문구 패턴, 용어 사전 |
| [라이팅 체크리스트](./foundations/writing-checklist.md) | 리뷰·PR용 1장 점검표. 규범서 대신 이걸로 검수한다 |
| [i18n](./foundations/i18n.md) | 다국어 — 문자열 키, 확장률, ICU 복수형, 날짜·숫자·통화, 한↔영 용어 대응 |
| [토큰 export](./foundations/DDS_tokens_w3c.json) | W3C Design Tokens 형식. Primitive 참조 구조 적용, 기계 판독용 SSOT |
| [빌드 산출물](./dist/) | JSON에서 값이 **해석된** `tokens.css`·`tokens.resolved.json`·Tailwind preset. 컬러 hex/px가 실제로 채워진 드롭인 파일 (`python3 scripts/build_tokens.py`로 재생성) |

### Components

| 카테고리 | 문서 |
|----------|------|
| Actions | [Button](./components/button.md) (Icon Button · Button Stack 포함) |
| Form Inputs | [Input](./components/input.md) · [Switch](./components/switch.md) · [Checkbox](./components/checkbox.md) · [Option Group](./components/option-group.md) |
| Feedback & Overlay | [Tooltip](./components/tooltip.md) · [Skeleton](./components/skeleton.md) · [Feedback & Status](./components/feedback.md) (Toast·Alert·Spinner·Progress·Empty) · [Overlay](./components/overlay.md) (Modal·Sheet·Drawer·Popover·Menu) |
| Navigation | [Navigation](./components/navigation.md) (Tabs · Segmented Control · Breadcrumb) |
| Data Display | [Table](./components/table.md) |
| Layout | [Page Header](./components/page-header.md) |
| Foundation | [Icon System](./components/icons.md) |

📋 전체 카탈로그 및 `componentKey` 인덱스 → [components/README.md](./components/README.md)

### Guides

| 문서 | 내용 |
|------|------|
| [DDS 적용 가이드](./guides/index.html) | 하는 일별(AI로 화면 만들기 · 화면 정의 · Figma · 코드) 한 장짜리 HTML 길잡이 — 부품 고르기 · 복사용 템플릿(복사 버튼) · AI 요청 문구 · 5분 점검표 · Figma 사용법 · 토큰 넣기. 자세한 규칙은 원문 문서로 연결 |
| [MIGRATION.md](./MIGRATION.md) | **소비 시스템용** — 버전 규칙(SemVer) · 가져가기 · 갱신 절차 · 버전별 대응표 |
| [CHANGELOG.md](./CHANGELOG.md) | 버전별 변경 이력. 추가 · 변경(값) · ⚠️ 확인 필요(코드 수정) 3단 |
| [AGENTS.md](./AGENTS.md) | **AI 에이전트용** — 읽는 순서 · 절대 규칙 · 작업 절차 · 검증. 이 저장소를 여는 에이전트의 진입점 (`CLAUDE.md`가 임포트) |

---

## 🎯 디자인 철학

DDS는 **3-레이어 토큰 아키텍처**를 갖는다.

```
Primitive  →  Semantic   →  Component
(원시 값)     (의미 매핑)    (변형/상태)
```

- **Primitive**: 컬러 램프(50–900), 원시 수치. **직접 참조 금지**.
- **Semantic**: 의미 기반 토큰 (`Color/bg/primary`, `spacing/16`). 모든 UI는 여기를 거친다.
- **Component**: 컴포넌트의 변형(Variant)·상태(State) 정의.

---

## 🔧 코드 매핑 핵심 규칙

1. **컬러는 hex 인라인 금지** → Semantic 토큰만 사용
2. **간격은 `spacing/*` 토큰만**, 임의 px 금지
3. **모서리는 `border/radius/*` 토큰만**
4. **타이포는 Text Style** (`Heading/lg`, `body/md/regular`)을 클래스/유틸로 매핑
5. **상태는 표준 셀렉터** (`:hover`, `:focus-visible`, `:disabled`, `[data-state]`)
6. **모션은 항상** `prefers-reduced-motion` 미디어쿼리 포함
7. **컴포넌트는 라이브러리 인스턴스 = 코드 컴포넌트 1:1**
8. **UI 문자열 하드코딩 금지** → i18n 키로 출력, 문안은 [writing.md](./foundations/writing.md) 패턴 준수

---

## 🤖 LLM 에이전트 변환 워크플로우

Figma → 코드 변환 시 다음 순서를 따른다.

```
1. 컴포넌트 식별   — 인스턴스 이름 → 컴포넌트 카탈로그 매핑
2. 변형 매핑       — Variant props → React/Vue props
3. 토큰 추출       — Figma 변수 → Semantic 토큰명
4. 상태 정의       — foundations/state.md 기준 셀렉터 작성
5. 타이포 적용     — Text Style 이름 → 클래스 매핑
6. 모션 적용       — foundations/motion.md §10 우선순위 따르기
7. 문구 작성       — foundations/writing.md §10 · i18n.md §11 우선순위 따르기
8. 검증           — 임의 px/hex·하드코딩 문자열 잔존 여부 확인
```

### Figma MCP 호출 매핑

| 작업 | MCP 도구 |
|------|----------|
| 페이지 구조 파악 | `get_metadata` |
| 변수 값 추출 | `get_variable_defs` (노드 선택 필요) |
| 토큰/컴포넌트 검색 | `search_design_system` |
| 코드 생성 컨텍스트 | `get_design_context` |

---

## 🚫 디자인 금지 규칙 (Anti-patterns)

DDS 산출물은 **절제되고 신뢰감 있는 톤**을 유지한다. 아래는 예외 없이 금지.

1. **이모지 아이콘 금지** — `₩ 🛒 👤 📦 ⏱ ✅ ⚠️ 🔔` 등 이모지·기호를 아이콘 자리에 쓰지 않는다.
   모든 아이콘은 **라인(아웃라인) SVG 한 세트**(`stroke="currentColor"`)로 통일. → [components/icons.md §0](./components/icons.md)
2. **"AI스러운" 그라데이션 띠/배너 UI 지양** — 화면 상단을 가로지르는 브랜드 그라데이션 히어로 띠, 보라↔핑크 글로우 그라데이션, 네온 테두리, 무의미한 글래스모피즘 등 **장식적 그라데이션·배너**를 남발하지 않는다.
   - 면은 기본적으로 **단색 surface**(`Color/bg/*`)와 **연한 틴트**(`*-subtle`)로 구성.
   - 그라데이션은 차트·데이터 시각화 등 **기능적 목적**이 있을 때만 제한적으로.
3. **맹목적 고밀도 지양** — 정보를 욱여넣는 초고밀도(compact) 레이아웃을 기본으로 삼지 않는다.
   여백·정렬·위계로 **읽기 쉬운 밀도**를 우선하고, 고밀도는 데이터 그리드 등 꼭 필요한 화면에 한정.
4. **컬러는 다채롭되 조화롭게** — accent·chart 팔레트로 **다양성**은 살리되, 한 화면의 강조색은 절제하고
   브랜드 green은 주요 액션 전용으로 보존한다. 채도 높은 색의 대면적 사용·무지개식 남발 금지.

---

## 📦 소스 메타

| 항목 | 값 |
|------|----|
| Figma 파일 | `2026_DDS_v2_배포용` |
| File Key | `tDGeNJRNR2vCZu5bVdmoNc` |
| 라이브러리 키 | `lk-c82741c9eb3cfc2addd0404224304df5d65a7036ad1f38eeac26f7e660286d91e1723437ace74f6d2a826e6755a0744aa5d72288b5a47a47ff789573d602ab7c` |
| 페이지 ID | `5001:88244` (DDS ver.2.0) |
| 폰트 | Pretendard |
| 모드 | Light · Dark (`[data-theme="dark"]` / OS 자동) |

🔗 [Figma 파일 열기](https://www.figma.com/design/tDGeNJRNR2vCZu5bVdmoNc/2026_DDS_v2_%EB%B0%B0%ED%8F%AC%EC%9A%A9)

---

## 🗺 로드맵

### 완료 (v2.0 ~ v2.4) — 단어장 층

- ✅ **토큰 빌드 파이프라인** — `scripts/build_tokens.py`가 JSON을 해석해 `dist/`(tokens.css·resolved.json·Tailwind preset) 생성 (경량 Style Dictionary)
- ✅ **다크 모드** — semantic 다크 토큰 + `[data-theme="dark"]`·자동(`prefers-color-scheme`) 지원 ([foundations/colors.md § 다크 모드](./foundations/colors.md#-다크-모드))
- ✅ **Foundations 확장** — Layout([layout.md](./foundations/layout.md))·Elevation([elevation.md](./foundations/elevation.md))·Accent/Chart 컬러·타이포 굵기 축
- ✅ **UX 라이팅 가이드** — 문구 규칙([writing.md](./foundations/writing.md)) + 한/영 다국어([i18n.md](./foundations/i18n.md))
- ✅ **내비게이션 컴포넌트** — [navigation.md](./components/navigation.md) (Tabs·Segmented·Breadcrumb). 사양 정의 완료, **Figma 게시 및 componentKey 발급은 대기 중**
- ✅ **버전 · 배포 체계** — `VERSION` 단일 출처 · [CHANGELOG.md](./CHANGELOG.md) · [MIGRATION.md](./MIGRATION.md) · 버전 태그 · **Claude Code 플러그인**([plugins/dds/](./plugins/dds/README.md))
- ✅ **비개발자 가이드 페이지** — [guides/index.html](./guides/index.html). md 가이드를 HTML 정본으로 옮기고 Input 절(1.8) 추가. 하드코딩 검사 대상에 `guides/` 포함
- ✅ **거버넌스 1단계** — 하드코딩 검사 CI(hex·rgb·간격 px·이모지 — `scripts/check_hardcoding.py`) + 토큰 빌드 검증(`.github/workflows/validate.yml`). 정당한 예외는 해당 줄 `dds-allow: <이유>` 주석

### v2.5 — 문법 단계 (2026-09 ~)

> 토큰·사양("단어장")은 갖춰졌다. 이제 AI와 신규 구성원이 **"이 화면에 이걸 써도 되나"** 를 문서만으로 판단할 수 있도록
> 사용 규칙("문법")·제품 문맥·교정 기록을 채운다. 형식(JSON·MD)이나 도구를 더 얹는 일이 아니라 **빠져 있는 판단을 밖으로 꺼내 적는 일**이다.
> 기준선은 [navigation.md](./components/navigation.md) — 선택 기준 표 · 오버플로 규칙 · 배치 규칙을 갖춘 유일한 컴포넌트 문서.

| 순서 | 항목 | 내용 | 산출물 |
|---|---|---|---|
| 1 | ✅ **제품 문맥 선언** — 확정. 기준 화면(ITSM 실서비스)만 `[미확인]`, AB 실험 중 선정 | DDS가 어떤 제품(사내 B2B 운영 도구)·어떤 사용자(장시간 상주)·어떤 업무를 위한 시스템인지, "우리 화면답다"의 정의, 기준 화면 2~3개 링크 | design.md 상단 § |
| 2 | 🔜 **AI 사용 빈칸 기록** | AB 실험(`metrics/AB실험_설계서.md` §6 부산물 기록 — 로컬 전용, 저장소 미포함) 조건 B에서 AI가 DDS를 잘못 쓰거나 문서가 침묵한 지점을 화면별로 기록. **실험 중엔 기록만, 문서 반영은 4본 종료 후** | `metrics/cases/<화면>/gaps.md` |
| 3 | 🟡 **컴포넌트 문법 보강** — ✅ [Button](./components/button.md) 완료 · ✅ [Input](./components/input.md) 완료 (컴포넌트 부재 3건 남음) · 🔜 Overlay → Table | 선택 기준(대안 컴포넌트와의 구분) · 기본값 명시 · 라벨 글자 수·말줄임 · 로딩 시 표시 · 원칙의 예외 케이스. **Button → Input → Overlay → Table** 순 (B2B 화면 출현 빈도순) | `components/*.md` |
| 4 | 🔜 **페이지 패턴** | 목록 · 상세 · 폼(등록/수정) · 대시보드 4종. 컴포넌트 배치 · primary 위치 · 필터 위치 · 빈/로딩 상태. [examples/writing.html](./examples/writing.html)(거래처 관리)에서 목록+폼 패턴을 먼저 추출 | `patterns/` (신설) |
| 5 | 🟡 **Figma 부채 정리** — ✅ 상태색 변수 · `font_family` 정리(2026-11-23) · 🔜 Navigation 3종 게시 · 다크 모드 · 입력칸 크기 (알려진 이슈) | 상태색 WCAG 매핑 Figma 변수 반영 · Navigation 3종 게시 및 componentKey 발급 · `font_family` 플레이스홀더 정리 | Figma + [components/README.md](./components/README.md) |

### 이후 — 도구·형식 층

- 🟡 **DDS MCP** — 회사 표준(AI 데이터 제공은 MCP, 전사 등록부로 통합)에 맞춘 방향. 1단계 로컬 시제품 [mcp/dds-server/](./mcp/dds-server/README.md) (읽기 전용 툴 6개, 설치 없음) · 🔜 2단계 전사 등록부 등록 — 비즈플랫폼개발팀 협의. 그때 플러그인이 이 MCP를 내부에서 쓰도록 교체
- 🔜 **거버넌스 2단계** — stylelint(에디터 단계) · i18n 키 검증
- 🔜 **Code Connect** — Figma ↔ React/Vue 1:1 매핑

> 형식·도구는 사용 규칙이 모호한 상태를 바꾸지 못한다 — 기계가 읽기 좋은 형식으로 정갈하게 모호해질 뿐이다. v2.5 문법 단계가 채워진 뒤로 미룬다.

---

## ⚠️ 알려진 이슈

- ~~`Brand/Secondary/netural`의 `netural` 오타 유지~~ → **v2.0에서 `neutral`로 정정 완료.** Figma 변수 및 토큰 JSON 모두 반영됨. 함께 `transpaernt`→`transparent`, `Interctive`→`Interactive` 오타도 정정.
- ~~`primary_typography`의 `font_family`·`font_family_typeface` 토큰 값이 `"String value"` 플레이스홀더 상태~~ → **2026-11-23 정정 완료.** Figma 변수와 토큰 JSON 모두 `Pretendard`로 채움 (`tokens.css` 영향 없음)
- ~~상태색 `text/*`·`icon/*`이 면과 같은 500 단계를 참조해 대비 미달(warning 1.99:1, success 2.5:1). `bg/disabled`와 `text/disabled`가 같은 값이라 비활성 글자가 안 보임~~ → **정정 완료.** 글자·아이콘은 700~800, disabled는 면/글자를 분리. → [colors.md §2.2.1](./foundations/colors.md)
  - ~~Figma 변수도 같은 매핑으로 갱신해야 한다~~ → **2026-11-23 Figma 반영 완료** (`Semantic: Colors` 10개 — `text`·`icon` 상태색 4종씩, `text/disabled`, `bg/disabled`). **2026-12-02 라이브러리 게시 완료**
- **베트남어 지원이 [i18n.md](./foundations/i18n.md)에 미반영.** 현재 문서는 한↔영만 다룬다. 베트남어는 성조 부호(diacritics)로 글자 높이가 커지고 확장률이 영어와 다르므로 ① 확장률 표 추가 ② Pretendard의 베트남어 글리프 커버리지 확인(미지원 시 폴백 폰트 지정) ③ 용어 대응표 확장이 필요하다.
- **폼 입력 컴포넌트 3종 문서 부재 — Select · Textarea · Date Picker.** [input.md §0](./components/input.md)·[option-group.md](./components/option-group.md)·[navigation.md](./components/navigation.md)가 가리키지만 문서가 없다. Figma에는 **Textarea만 있다** (`Part/Text area field`, key `0a79bb32c39cdd009bdd24f35c6e50661afbbdae`) — Select · Date Picker는 Figma에도 없다. 현재는 `[미확인: 컴포넌트 부재]`로 표시하고 네이티브 요소에 Input의 States·Tokens를 적용하도록 안내 중.
- ~~모바일 입력 글자 크기 14px — iOS Safari 포커스 시 화면 확대~~ → **정정 완료.** Input `lg`를 `body/lg`(16px)로, 모바일 폼은 `lg` 필수 → [input.md §4.1](./components/input.md#41-기본값과-사용처)
- **`Color/text/interactive/secondary`가 다크 모드에서 WCAG AA 미달.** 다크 테마가 이 토큰을 재정의하지 않아 라이트와 같은 값(neutral-500)이 그대로 쓰인다. `bg/primary` 위 **3.19:1** · `bg/secondary` 위 3.78:1 (기준 4.5:1). `-hover`(neutral-700)는 다크에서 더 어두워져 **1.46:1**로 사실상 안 보인다. 라이트는 통과(4.74:1 · hover 10.37:1).
  - 대응: `DDS_tokens_dark.json`에서 `text/interactive/secondary`·`-hover`를 다크용 단계로 재매핑 → `build_tokens.py` 재생성. 값 조정이므로 PATCH, 소비자는 해당 링크·보조 액션을 다크에서 재확인
  - 그 전까지 다크 모드를 지원하는 화면의 보조 텍스트 링크는 `Color/text/secondary`를 쓴다 ([examples/login.html](./examples/login.html) 적용)
- **다크 모드에서 기본 Toast 글자가 안 보인다** (2026-11-23, AI 비교 시연 중 발견). [feedback.md §2 Tokens](./components/feedback.md)는 Toast를 `Color/bg/inverse-bold` 위 `#fff` 글자로 정의하는데, 다크 테마에서 `bg/inverse-bold`가 `#fafafa`로 바뀌어 흰 글자가 묻힌다. `--color-text-interactive-inverse`도 다크에서 `#ffffff` 그대로라 대체가 안 된다
  - 예시 화면(`index.html` · `examples/feedback.html` · `examples/writing.html`)은 글자색에 `--color-bg-primary`를 써서 읽히지만, **배경 토큰을 글자에 쓰는 우회**다 (AGENTS.md 절대 규칙 3 · colors.md §5)
  - 대응: 다크에서 반전되는 글자 토큰(예: `text/inverse`)이 필요하다 `[미확인: 토큰 부재 — inverse 면 위 글자색]`. 그 전까지 다크 모드를 지원하는 화면은 intent `*-subtle` 면 + `Color/text/{intent}` 조합의 Toast를 쓴다 (feedback.md §2 Tokens가 허용하는 다른 조합)
- **Figma ↔ 문서 불일치 (2026-11-23 점검)** — 유지 모드라 기록만 한다. 재개 시 처리
  - **Figma에 다크 모드가 없다.** 색 변수 컬렉션이 모두 모드 1개. 다크 값은 저장소 토큰(`DDS_tokens_dark.json`)에만 있다
  - **입력칸에 크기(sm · md · lg) 변형이 없다.** `Part/Text field placeholder`는 State만 있다 → [input.md §4](./components/input.md)의 크기 · `lg` 16px 규칙을 Figma에 반영할 자리가 없다
  - **같은 이름 `Part/Text field placeholder`가 두 벌 — 입력칸과 드롭다운.** 2026-12-07 확인: `5125:468`(key `2470d429…`)은 "Text field" 영역의 입력칸, `5128:832`(key `a00a00a4…`)는 "Select" 영역의 드롭다운(화살표)이다. 문서 등록 키를 입력칸으로 정정. 드롭다운은 이름을 바꿔야 구분된다. 이름 없는 변형 `State8` · `State9`도 있다
  - ~~입력칸 포커스 테두리가 초록, 문서는 파랑~~ → **2026-12-07 정정.** Figma 컴포넌트(두 벌 모두)를 읽어 문서를 맞춤 — hover · focus `Color/border/interactive/primary`(초록 `#14bc62`), pressed `-pressed` ([input.md §5](./components/input.md))
  - **입력칸 초록 테두리 대비 부족.** `#14bc62`는 흰 배경 대비 약 2.5:1로 WCAG 3:1에 못 미친다. hover와 focus가 같은 색이라 두께(1px · 2px)로만 구분된다
  - **입력칸 Default 테두리용 semantic 토큰이 없다 (2026-12-07).** 문서를 Figma Default와 같은 `Color/brand/secondary/300`(`#d4d4d4`)로 맞췄다 — 이전 `Color/border/secondary`(`#e5e5e5`)는 흰 배경 대비 1.27:1로 잘 안 보였다. 다만 primitive 직접 사용이다(Figma도 같다). `#d4d4d4`도 대비 약 1.5:1이라 더 잘 보여야 하면 `Color/border/interactive/secondary`(`#a3a3a3`, 약 2.5:1)가 후보. 재개 시 `border/input` 같은 semantic 토큰 후보. Figma `State=Filled`(`Color/border/interactive/secondary`)는 문서에 없다
  - **경계선 토큰 전체가 WCAG 1.4.11(3:1)에 못 미친다 (2026-12-08 계산).** 흰 배경 대비 — `Color/border/secondary` `#e5e5e5` **1.26:1** · `Color/brand/secondary/300` `#d4d4d4` **1.48:1** · `Color/border/interactive/secondary` `#a3a3a3` **2.52:1** · `Color/border/primary` `#00ad50` **2.96:1** · `Color/border/interactive/primary` `#14bc62` **2.50:1**. **3:1을 넘는 경계선 색이 팔레트에 없다** — 뉴트럴은 `#949494`(3.03:1)까지 내려가야 한다. 입력칸(12-07) · 체크박스 · 스위치(12-08)를 각각 한 단계 진하게 올렸지만 **셋 다 여전히 미달**이다. 유지 모드라 토큰을 추가하지 않는다. 재개 시 `border/strong` 계열 신설 검토
  - **컴포넌트 다수가 색 변수에 연결되지 않았다.** 입력칸 8개 상태 중 상태색 · 비활성 변수를 쓰는 것은 `disabled` 1곳. 변수를 고쳐도 컴포넌트 색이 따라 바뀌지 않는 곳이 있다
- **Figma 컴포넌트 ↔ 문서 차이 (2026-12-07, 컴포넌트 변수 전수 대조)** — 둥글기 · 키 2건은 정정, 나머지는 기록만 한다. 재개 시 처리
  - ~~Button · Input 둥글기 4px, Checkbox 2px~~ → **정정.** Figma 실측대로 36px 이상 Button · Input · Icon Button은 `border/radius/lg`(8), 32px 이하와 Checkbox는 `md`(4) ([radius.md §1](./foundations/radius.md))
  - ~~체크박스 키가 아이콘(`check-square`)~~ → **정정.** `check` 세트(`449ebe5c…`) ([checkbox.md §1](./components/checkbox.md))
  - **버튼 글자 굵기 · 여백.** Figma `button`은 `body/md/regular`(400) · 좌우 `spacing/12`, 문서는 `body/md/medium`(500) · md · lg 좌우 `spacing/16` ([button.md §4](./components/button.md))
  - **외곽선 · 보조 버튼 글자색.** `[2026-12-08 정정]` 이전 기록은 문서 outline을 중립 테두리처럼 읽히게 적었으나, `Color/border/primary`는 **`#00ad50` 초록**이다. 테두리는 Figma(`interactive/primary` `#14bc62`)와 같은 방향이고 **색상값만 다르다**(`#00ad50` vs `#14bc62` — 초록이 두 가지인 것 자체가 검토 대상). 실제 차이는 **글자색 하나** — Figma outlined는 초록 글자, 문서는 `Color/text/primary`(검정). Figma Secondary 글자는 `text/interactive/secondary`(`#737373`), 문서는 `Color/text/primary`
  - **버튼 높이.** Figma `btn_s_default` 36px · `button_48px` 50px, 문서 xs 24px · lg 48px
  - **체크박스.** Figma는 16px 한 크기 · 테두리 `border/interactive/secondary`(`#a3a3a3`) · hover 테두리 회색(`-hover` `#737373`). 문서는 기본 20px · 테두리 `Color/border/secondary`(`#e5e5e5`) · hover `Color/border/primary`(초록) ([checkbox.md §5](./components/checkbox.md))
  - **스위치.** Figma 트랙 36×20 · 꺼짐 트랙 `#d4d4d4`(primitive 직접 연결), 문서 sm 32×20 · md 44×24 · 꺼짐 `Color/bg/secondary`(`#fafafa`) ([switch.md §4 · §5](./components/switch.md))
  - **툴팁 문서가 토큰을 쓰지 않는다.** `[2026-12-08 정정]` Light(300)는 Figma만의 문제가 아니다 — [tooltip.md §6](./components/tooltip.md)도 Light(300)로 적혀 있어 **둘이 일치한다**(Figma는 구 스타일 `Body2_14_regular`). 더 큰 문제는 §5 · §6이 `#FFFFFF` · `#E5E5E5` · `rgba(0,0,0,0.85)` · `4px` · **`10px` 여백**(8pt 그리드 위반)으로 **토큰이 아니라 값을 직접 적은 것**이다 — [AGENTS.md 절대 규칙 1](./AGENTS.md) 위반인데 `check_hardcoding.py`가 `*.html`만 검사해 CI에 걸리지 않는다. 재개 시 tooltip.md 전면 토큰화
  - **Figma에는 있고 문서는 "컴포넌트 부재"** — `Radio`(`305ac6da…`) · Select(드롭다운, `a00a00a4…`) · `Option`(`81efaaae…`) · `Part/Help message` · `Part/Text area field`
- **componentKey 오류 · 이름 불일치 (2026-12-02, Figma 정리본 작성 중 확인)** — 유지 모드라 기록만 한다. 재개 시 처리
  - **Table의 componentKey(`efc4dd8d…`)가 Table이 아니다.** Icons 페이지의 24px `table` 아이콘 키다 → [README.md](./components/README.md) 인덱스 · [table.md §1](./components/table.md). Figma에 Table 컴포넌트는 없다
  - **Page Header의 componentKey(`c7f1e925…`)가 제품용 헤더가 아니다.** `🖍️ Style Guide` 페이지의 문서 꾸밈용 헤더(Subtitle / Title)다 → [README.md](./components/README.md) 인덱스 · [page-header.md §1](./components/page-header.md). 제품용 Page Header 컴포넌트는 없다
  - **Button variant 이름이 문서와 Figma가 다르다.** 문서는 6종(`primary` · `secondary` · `tertiary` · `outline` · `danger` · `link`), Figma `button`은 `type`(Primary · Secondary) × `style`(filled · outlined · Transparent). 둘의 대응표가 없다 `[미확인]`
  - **Figma 변형 이름 오타** — `switch`의 `Checked=Ture`, `icon button`의 `selected=ture`
  - **Figma 텍스트 스타일 일부가 Light 굵기.** `Heading/md` · `sm` · `xs`, `body/lg/semibold`(이름은 semibold인데 Light) — [typography.md §8](./foundations/typography.md) "라이트 직접 사용 금지"와 어긋난다
- **긴 글용 줄 높이 · 고정폭 글꼴 토큰 없음 (2026-12-04, 가이드 페이지 점검 중 확인).** `--body-md-line-height`는 14px 글자에 16px로 짧은 UI 라벨용이라 설명문이 빽빽하다. 가이드 페이지는 본문 `1.6` · 코드 블록 `1.7`을 쓰고 `dds-allow`로 표시했다. 코드 블록 글꼴도 시스템 고정폭 글꼴을 쓴다 `[미확인: 토큰 부재]`. 재개 시 장문용 줄 높이 · mono 글꼴 토큰 후보
- 토큰 값은 W3C Design Tokens 형식 export 파일(`./foundations/DDS_tokens_w3c.json`)에서 확인 가능. `get_variable_defs`는 노드 선택이 필요해 MCP 경유로는 일부 토큰만 수집되므로, 전체 토큰은 export 파일을 기준으로 함.

---

*최종 갱신: 2026-11-23 · 비개발자 가이드 HTML 페이지 · Figma 색 변수 정정 · Figma 불일치 점검*
