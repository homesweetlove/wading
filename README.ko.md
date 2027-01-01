<p align="center">
  <a href="./README.md">English</a> |
  <strong>한국어</strong> |
  <a href="./README.ja.md">日本語</a> |
  <a href="./README.zh-CN.md">简体中文</a> |
  <a href="./README.es.md">Español</a> |
  <a href="./README.de.md">Deutsch</a> |
  <a href="./README.fr.md">Français</a>
</p>

# Wading — 여섯 가지 React 테마의 모바일 청첩장 (모바일 청첩장)

**Wading**은 **React, TypeScript, Vite**로 만든 반응형 **디지털 웨딩 청첩장**(디지털 웨딩 청첩장 / 모바일 청첩장)입니다. Paper Letter, Garden Film, Midnight Ceremony, Rose Atelier, Coastal Postcard, Modern Vow의 여섯 테마는 색만 바꾸는 것이 아니라, 각각 다른 레이아웃, 타이포그래피, 모션을 사용합니다.

라이브 데모: [wading.vercel.app](https://wading.vercel.app)

[![CI](https://github.com/homesweetlove/wading/actions/workflows/ci.yml/badge.svg)](https://github.com/homesweetlove/wading/actions/workflows/ci.yml)
![React](https://img.shields.io/badge/React-19-61DAFB?logo=react&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-5.8-3178C6?logo=typescript&logoColor=white)
![Vite](https://img.shields.io/badge/Vite-6-646CFF?logo=vite&logoColor=white)
![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-4-06B6D4?logo=tailwindcss&logoColor=white)
[![Live Demo](https://img.shields.io/badge/Live_Demo-wading.vercel.app-000000?logo=vercel&logoColor=white)](https://wading.vercel.app)

![wading demo](docs/demo.gif)

샘플 청첩장은 `Jihoon & Minji`, `2026.10.24`, `Grand Hyatt Seoul`(그랜드 하얏트 서울) 기준입니다.

## 기능

- 오른쪽 아래 테마 버튼으로 전환하는 여섯 가지 웨딩 청첩장 레이아웃
- 데스크톱, 태블릿, 모바일을 위한 반응형 페이지
- 일, 시간, 분, 초 단위의 실시간 D-Day 카운트다운
- 예식 날짜, 시간, 장소, 홀, 주소
- 예식장 주소의 네이버 지도 검색 링크
- 신랑과 신부 계좌번호 복사 버튼(클립보드가 차단되면 prompt로 대체)
- 테마 선택은 `localStorage`(`wading_wedding_theme`)에 저장되고 다음 방문 때 복원
- `?theme=rose-atelier`처럼 공유할 수 있는 테마 링크. 유효한 URL 테마는 저장된 선택보다 우선하며, 알 수 없는 값은 저장된 테마 또는 `paper-letter`로 돌아감
- 테마 간 모션 전환과 스크롤 reveal. `MotionConfig reducedMotion="user"`는 방문자의 동작 줄이기 설정을 따름
- API 키나 환경 변수가 필요하지 않음

## 테마

| 테마 | ID | 모습 |
| --- | --- | --- |
| Paper Letter | `paper-letter` | 아이보리와 브라운, 세리프 서체, 편지형 청첩장, 절제된 fade와 reveal |
| Garden Film | `garden-film` | 세이지 그린, 필름과 Polaroid 프레임, 비대칭 히어로, 스크롤 시 프레임이 서로 다른 방향에서 등장 |
| Midnight Ceremony | `midnight-ceremony` | 딥 네이비와 골드, 큰 서체, 라인 reveal, 이벤트 포스터처럼 표현한 날짜와 장소 |
| Rose Atelier | `rose-atelier` | 버건디 리본과 블러시, 편지·날짜·장소로 이어지는 아치형 청첩장 |
| Coastal Postcard | `coastal-postcard` | 코발트와 크림, 돛단배와 파도 일러스트, 넓은 화면에서는 엽서 앞·뒷면을 나란히, 휴대폰에서는 세로로 배치 |
| Modern Vow | `modern-vow` | 버터 옐로와 오렌지, 굵은 산세리프 서체, 절취선이 있는 티켓. 모바일에서는 절취 부분이 청첩장 아래로 이동 |

Rose Atelier, Coastal Postcard, Modern Vow는 SVG와 CSS로 일러스트를 그리므로, 이 디자인들은 별도의 이미지 파일을 불러오지 않습니다.

## 테마가 선택되는 방식

```mermaid
flowchart TD
  A[Open the invitation] --> B{"?theme= is a known theme ID?"}
  B -- Yes --> E[Use the URL theme]
  B -- No --> C{"Saved wading_wedding_theme is valid?"}
  C -- Yes --> F[Use the saved theme]
  C -- No --> G[Use paper-letter]
  E --> H[Render one of six layouts]
  F --> H
  G --> H
  H --> I[Theme picker updates the choice]
  I --> J[Save to localStorage]
  J --> H
```

## 빠른 시작

Node.js 20 이상을 권장합니다. CI는 Node.js 22를 사용합니다.

```bash
git clone https://github.com/homesweetlove/wading.git
cd wading
npm install
npm run dev
```

개발 서버는 [http://localhost:3000](http://localhost:3000)에서 대기합니다.

| 명령 | 하는 일 |
| --- | --- |
| `npm run dev` | 포트 3000에서 Vite 시작 |
| `npm run lint` | `tsc --noEmit`으로 타입 검사 |
| `npm run build` | `dist`로 프로덕션 빌드 |
| `npm run preview` | 프로덕션 빌드 미리보기 |
| `npm run clean` | `dist` 삭제 |

쿼리 문자열로 특정 디자인을 열 수 있습니다. 예:

```text
http://localhost:3000/?theme=coastal-postcard
```

## 웨딩 정보 수정

샘플 데이터는 `src/components/WeddingExperience.tsx` 상단 근처의 `wedding` 객체에 있습니다.

```ts
const wedding = {
  groom: 'Jihoon',
  bride: 'Minji',
  date: new Date('2026-10-24T12:30:00+09:00'),
  venue: '그랜드 하얏트 서울',
  hall: 'Grand Ballroom',
  address: '서울특별시 용산구 소월로 322',
  // ...
};
```

실제 배포 전에 이름, 날짜와 시간, 장소와 홀, 주소, 초대 문구, 계좌를 바꾸세요. 저장소의 계좌번호와 이름은 샘플 값입니다.

## 테마 추가

테마 메타데이터는 `src/theme.ts`에 있습니다.

1. `ThemeId`에 ID를 추가합니다.
2. `WEDDING_THEMES`에 미리보기 메타데이터를 추가합니다.
3. `src/components/WeddingExperience.tsx`에 레이아웃 컴포넌트를 추가합니다.
4. `SelectedExperience`에서 해당 컴포넌트로 분기합니다.
5. `src/index.css`에 테마 스타일을 추가합니다.

여기서 테마는 색상 토큰만이 아니라 페이지 구조를 바꿉니다.

## 기술 스택

| 영역 | 선택 |
| --- | --- |
| UI | React 19, TypeScript |
| 번들러 | Vite 6, `@vitejs/plugin-react` |
| 스타일 | `@tailwindcss/vite`를 통한 Tailwind CSS 4, 그리고 `src/index.css`의 테마 CSS |
| 모션 | Motion (`motion/react`) |
| 아이콘 | lucide-react |
| 호스팅 | Vercel 정적 빌드 |
| CI | GitHub Actions: `npm ci`, `npm run lint`, `npm run build`, 이어서 Chrome에서 Playwright 검사 |

`package.json`에는 이전 3D 청첩장에서 남은 `three`, `@react-three/fiber`, `@react-three/drei`, `canvas-confetti`가 아직 있습니다. 현재 화면은 그 컴포넌트들을 사용하지 않습니다.

## 저장소 구조

```text
wading/
├─ .github/
│  ├─ workflows/ci.yml          # Type check, build, Chrome theme smoke test
│  └─ scripts/themes.py         # Playwright checks for all six themes
├─ src/
│  ├─ App.tsx                   # Theme from URL, then localStorage, then default
│  ├─ main.tsx
│  ├─ index.css
│  ├─ theme.ts                  # Theme IDs and picker metadata
│  ├─ lib/utils.ts
│  └─ components/
│     ├─ WeddingExperience.tsx  # Six wedding layouts and sample wedding data
│     ├─ ThemePicker.tsx        # Theme preview and selection
│     └─ ErrorBoundary.tsx
├─ index.html
├─ vite.config.ts
├─ vercel.json
├─ DEPLOYMENT.md
├─ README.md
├─ README.ko.md
├─ README.ja.md
├─ README.zh-CN.md
├─ README.es.md
├─ README.de.md
└─ README.fr.md
```

이전 3D 청첩장 파일은 `src/components/` 아래에 남아 있으며(`Background3D.tsx`, `Button3D.tsx`, `EmotionalCouple.tsx`, `InvitationContent.tsx`, `MobileInvitation.tsx`, `PCInvitation.tsx`, `ThreeScene.tsx`), `App.tsx`가 마운트하지 않습니다.

## 배포

`vercel.json`에도 기록된 Vercel 설정:

- Framework: Vite
- Build command: `npm run build`
- Output directory: `dist`

`vercel.json`은 애플리케이션 경로를 `index.html`로 rewrite합니다. Vercel Git 연동이 연결되어 있으면 `main`에 push할 때 자동으로 배포될 수 있습니다. [DEPLOYMENT.md](./DEPLOYMENT.md)를 참고하세요.

배포 전:

```bash
npm ci
npm run lint
npm run build
```

## CI

`.github/workflows/ci.yml`은 `main`으로의 push와 pull request에서 실행됩니다.

```text
npm ci
  → npm run lint
  → npm run build
  → Playwright in Chrome (.github/scripts/themes.py)
```

브라우저 검사는 여섯 가지 `?theme=` 값을 각각 360px와 1366px에서 열고, 해당 레이아웃과 `data-theme`를 확인하며, 페이지가 가로로 넘치지 않는지 검사하고, 알 수 없는 테마를 거부하며, 테마 선택기에서 Paper Letter로 다시 전환합니다.

## 한계

- 현재 청첩장에는 방명록 서버나 데이터베이스가 없습니다.
- 사진은 실제 웨딩 사진이 아니라 디자인용 프레임입니다.
- 계좌번호와 이름은 샘플입니다.
- 실제 청첩장을 공유하기 전에 개인 정보를 교체하세요.

## Google AI Studio

앱은 Gemini나 Google AI API를 호출하지 않습니다. 생성된 스타터에서 남아 있던 AI Studio 제목, `GEMINI_API_KEY` 주입, `.env.example`, `metadata.json`은 제거했습니다.
