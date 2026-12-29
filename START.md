# DDS 사용법

> **Dongwha Design System(DDS)** — 동화 사내 시스템 화면의 공통 규칙. 색 · 간격 · 글자에 붙인 이름(토큰), 화면 부품을 언제 어떻게 쓰는지, 화면 문구를 어떻게 쓰는지.
> 최종 버전 **v2.6.0** · 2027년부터 유지 모드 (새 규칙을 추가하지 않는다) → 맡은 사람은 [HANDOVER.md](./HANDOVER.md)

> **사람이 읽을 때는 [적용 가이드 페이지](./guides/index.html)가 더 쉽다** — 같은 내용을 하는 일별로 나누고 복사 버튼 · 점검표를 달았다. 이 문서는 텍스트판이다. AI에는 `dds-for-claude.md`를 넣는다.

**하려는 일을 고르세요.**

| 하려는 일 | 바로 가기 |
|---|---|
| AI로 화면을 만든다 | [1. AI로 화면 만들기](#1-ai로-화면-만들기) |
| 개발 중인 시스템에 DDS 색 · 간격을 넣는다 | [2. 개발자 — 토큰 넣기](#2-개발자--토큰-넣기) |
| 기획서 · 화면 정의서 · 시안을 쓴다 | [3. 기획 · 디자인](#3-기획--디자인) |

---

## 1. AI로 화면 만들기

가장 쉬운 방법이다. AI에게 **DDS 문서를 같이 주기만 하면** 색 · 버튼 · 문구 규칙을 따라 만든다. 문서를 안 주면 AI는 그럴듯한 색을 지어내고, 브랜드 색 · 다크 모드 · 문구 규칙을 지키지 않는다 (2026-11 비교 시연: 같은 요청에서 규칙 위반 20건 → 0건).

### ① 첨부할 파일

동화Lab의 **`dds-for-claude.md` 1개**. AI에게 필요한 문서 9개(`AGENTS.md` · `design.md` · `dist/tokens.css` · `button.md` · `input.md` · `table.md` · `overlay.md` · `feedback.md` · `writing.md`)를 한 파일로 합쳤다.

> **claude.ai를 쓴다면** 이 파일을 **프로젝트**에 한 번 넣어 두면 대화마다 첨부하지 않아도 된다. 클릭 순서 · 프로젝트 지침 문구는 [가이드 페이지 0번](./guides/index.html#s0).

### ② 요청 문구 — 복사해서 `[ ]`만 채우기

```
첨부한 DDS 문서(dds-for-claude.md)를 먼저 읽고, 그 규칙대로 아래 화면을 만들어줘.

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

"예쁘게 · 깔끔하게" 같은 말은 넣지 않는다 — AI가 자기 취향으로 채운다. 같은 문구와 문구 검수 요청은 [가이드 페이지 3번](./guides/index.html#s3)에도 복사 버튼과 함께 있다.

### ③ 결과 5분 검수

- [ ] 초록 버튼이 1개인가
- [ ] 색 · 간격이 `var(--…)` 이름으로 쓰였는가 — `#14bc62`, `13px` 같은 값이 보이면 다시 요청
- [ ] 이모지 아이콘이 없는가
- [ ] 버튼이 동사인가 ("확인 · 예 · OK" 없음)
- [ ] `[미확인]` 목록이 있는가 — 있으면 AI 잘못이 아니라 **문서에 답이 없는 것**이다. [HANDOVER.md §5.3](./HANDOVER.md)에 한 줄 남긴다

> **Claude Code를 쓰는 개발자라면** — 이미 DDS 플러그인(`/dds:init`)을 설치한 프로젝트는 첨부 없이 그냥 요청해도 규칙이 적용된다. 새로 설치하는 것은 GitHub 보관 저장소가 남아 있는 동안만 된다 → [HANDOVER.md §1.2](./HANDOVER.md)

---

## 2. 개발자 — 토큰 넣기

### ① 파일 받기

동화Lab **적용 가이드의 "코드에 넣기"**에서 `tokens.css` · `tokens.tailwind.js`를 받는다. (동화Lab은 폴더 안의 파일을 내려받을 수 없다 — `docs/`는 읽는 용도다)

| 파일 | 필요한 경우 |
|---|---|
| `tokens.css` | **필수** — 색 · 간격 · 글자 크기 · 라이트/다크가 모두 들어 있는 CSS 변수 파일 |
| `tokens.tailwind.js` | Tailwind를 쓸 때 |
| `tokens.resolved.json` | 토큰 이름 → 값 목록이 필요할 때 (AI 첨부용으로도 쓸 수 있다) |

### ② 넣고 버전 적기

```bash
mkdir -p src/styles/dds
cp tokens.css src/styles/dds/tokens.css        # 동화Lab에서 받은 파일
echo "2.6.0" > src/styles/dds/DDS_VERSION       # 어떤 버전인지 꼭 적어 둔다
```

### ③ 쓰기

```css
@import "./styles/dds/tokens.css";

.btn-primary {
  background: var(--color-bg-interactive-primary);   /* 색은 이름으로 */
  padding: var(--space-8) var(--space-16);           /* 간격도 이름으로 */
  border-radius: var(--radius-lg);
}
```

```js
// Tailwind
module.exports = { presets: [require('./src/styles/dds/tokens.tailwind.js')] }
```

- 다크 모드는 자동이다 — OS 설정을 따르고, `<html data-theme="dark">`로 강제할 수 있다
- **받은 `tokens.css`를 고치지 않는다.** 바꿔야 할 값이 있으면 별도 파일에서 덮어쓰고 그 사실을 적어 둔다
- 어떤 토큰을 어디에 쓰는지: [design.md](./design.md) · [foundations/colors.md](./foundations/colors.md) · 부품별 [components/](./components/README.md)
- 알려진 문제(다크 모드 Toast 등)는 [design.md 끝 "알려진 이슈"](./design.md)를 먼저 본다

---

## 3. 기획 · 디자인

| 하려는 일 | 볼 것 |
|---|---|
| 이 자리에 어떤 부품을 쓸지 | [가이드 페이지](./guides/index.html) 1번 표 → 해당 부품 문서의 **§0 선택 기준** |
| 화면 정의서 · 시안에 스타일 적기 | 가이드 페이지 2번 — 버튼 · 입력 필드 · 내비게이션 · 스타일 템플릿 (복사 버튼) |
| 버튼 · 오류 · 안내 문구 쓰기 | 가이드 페이지 2번 "문구" · 자세한 규칙은 [foundations/writing.md](./foundations/writing.md) |
| 넘기기 전 점검 | 가이드 페이지 4번 — 5분 체크리스트 |
| Figma에서 그리기 | 라이브러리 `2026_DDS_v2_배포용` — 색 변수는 2026-11 정정본. Tabs · Segmented · Breadcrumb는 라이브러리에 없으니 문서 사양대로 그린다 |
| 실제 화면 예시 보기 | [index.html](./index.html) — 부품 쇼케이스 (라이트 · 다크), `examples/` — 예시 화면 8개 |

---

## 묶음 구성

`python3 scripts/build_lab_package.py`가 저장소의 `dongwhalab/`에 만든다. 그 안의 것을 **통째로** 동화Lab에 올린다.

| 올리는 것 | 내용 |
|---|---|
| `dds-guide.html` | 누구나 처음 보는 적용 가이드. 원본은 `guides/index.html` |
| `dds-for-claude.md` | AI에 넣는 파일 1개 (문서 9개를 합침) |
| `docs/` | 전체 문서 — 아래 구성 그대로 |

> **동화Lab은 영문 소문자 이름만 받는다** (숫자 · `-` · `.` · `_` 가능). 그래서 올릴 때 `AGENTS.md`가 `agents.md`처럼 바뀐다. zip · `.py` · 확장자 없는 파일은 올릴 수 없어 `VERSION` · `scripts/`는 보관 저장소에만 있다.

원본 구성:

```
START.md            ← 지금 이 문서 (사용법)
HANDOVER.md         ← 맡은 사람용 — 유지 모드 규칙 · 자주 올 문의 · 미결 과제
README.md           ← 전체 소개 (GitHub 시절 기준 — 링크 일부는 보관 저장소를 가리킨다)
design.md           ← 설계 원칙 · 제품 문맥 · 금지 규칙 · 알려진 이슈
AGENTS.md           ← AI가 작업 전에 읽는 규칙
CHANGELOG.md        ← 버전별 변경 + 유지 모드 정정 기록
MIGRATION.md        ← 버전 올리기 · 버전별 대응표
VERSION             ← 2.6.0
index.html          ← 부품 쇼케이스
guides/             ← 적용 가이드 페이지 (index.html) — 하는 일별 (AI · 화면 정의 · Figma · 코드)
foundations/        ← 색 · 글자 · 간격 · 레이아웃 · 모션 · 문구 · 다국어 규칙 + 토큰 원본 JSON
components/         ← 부품 14종 사양 · 사용 규칙
dist/               ← 토큰 파일 (tokens.css · tokens.resolved.json · tokens.tailwind.js)
examples/           ← 예시 화면 (대시보드 · 레이아웃 · 피드백 · 오버레이 · 다크 · 문구)
scripts/            ← 재개용 — 토큰 빌드 · 하드코딩 검사 (Python)
```

- **동화Lab 묶음의 HTML 파일은 혼자 열린다.** 업로드할 때 토큰 CSS를 파일 안에 넣었다. 저장소 원본 HTML은 `dist/tokens.css`를 불러오므로 폴더 구조가 그대로일 때만 제대로 보인다. 글꼴(Pretendard)은 인터넷에서 받는다 — 막혀 있으면 시스템 글꼴로 보인다
- **문서를 손으로 고쳤으면** `docs/`의 원문과 `dds-for-claude.md` 안의 같은 내용을 함께 고친다
