<p align="center">
  <strong>English</strong> |
  <a href="./README.ko.md">한국어</a> |
  <a href="./README.ja.md">日本語</a> |
  <a href="./README.zh-CN.md">简体中文</a> |
  <a href="./README.es.md">Español</a> |
  <a href="./README.de.md">Deutsch</a> |
  <a href="./README.fr.md">Français</a>
</p>

# Wading — Mobile Wedding Invitation (모바일 청첩장) with Six React Themes

**Wading** is a responsive **digital wedding invitation** (디지털 웨딩 청첩장 / 모바일 청첩장) built with **React, TypeScript, and Vite**. Six themes — Paper Letter, Garden Film, Midnight Ceremony, Rose Atelier, Coastal Postcard, and Modern Vow — each use a different layout, type system, and motion, not just a color swap.

Live demo: [wading.vercel.app](https://wading.vercel.app)

[![CI](https://github.com/homesweetlove/wading/actions/workflows/ci.yml/badge.svg)](https://github.com/homesweetlove/wading/actions/workflows/ci.yml)
![React](https://img.shields.io/badge/React-19-61DAFB?logo=react&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-5.8-3178C6?logo=typescript&logoColor=white)
![Vite](https://img.shields.io/badge/Vite-6-646CFF?logo=vite&logoColor=white)
![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-4-06B6D4?logo=tailwindcss&logoColor=white)
[![Live Demo](https://img.shields.io/badge/Live_Demo-wading.vercel.app-000000?logo=vercel&logoColor=white)](https://wading.vercel.app)

![wading demo](docs/demo.gif)

The sample invitation is for `Jihoon & Minji`, `2026.10.24`, at `Grand Hyatt Seoul` (그랜드 하얏트 서울).

## Features

- Six wedding invitation layouts, switched from the theme button at the bottom-right
- Responsive pages for desktop, tablet, and mobile
- Live D-Day countdown in days, hours, minutes, and seconds
- Ceremony date, time, venue, hall, and address
- Naver Map search link for the venue address
- Copy buttons for the groom and bride bank accounts (falls back to a prompt if the clipboard is blocked)
- Theme choice saved in `localStorage` (`wading_wedding_theme`) and restored on the next visit
- Shareable theme links such as `?theme=rose-atelier`; a valid URL theme overrides the saved choice, and an unknown value falls back to the saved theme or `paper-letter`
- Motion transitions between themes, plus scroll reveals; `MotionConfig reducedMotion="user"` follows the visitor's reduced-motion setting
- No API key or environment variable required

## Themes

| Theme | ID | Look |
| --- | --- | --- |
| Paper Letter | `paper-letter` | Ivory and brown, serif type, letter-style invitation, restrained fade and reveal |
| Garden Film | `garden-film` | Sage green, film and Polaroid frames, asymmetric hero, frames enter from different directions on scroll |
| Midnight Ceremony | `midnight-ceremony` | Deep navy and gold, oversized type, line reveals, event-poster date and venue |
| Rose Atelier | `rose-atelier` | Burgundy ribbon and blush, arched invitation leading into the letter, date, and venue |
| Coastal Postcard | `coastal-postcard` | Cobalt and cream, sailboat and wave illustration, postcard front and back side by side on wide screens and stacked on phones |
| Modern Vow | `modern-vow` | Butter yellow and orange, bold sans type, perforated ticket; the stub moves below the invitation on mobile |

Rose Atelier, Coastal Postcard, and Modern Vow draw their illustrations with SVG and CSS, so those designs do not load separate image files.

## How a Theme Is Chosen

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

## Quickstart

Node.js 20 or newer is recommended. CI uses Node.js 22.

```bash
git clone https://github.com/homesweetlove/wading.git
cd wading
npm install
npm run dev
```

The dev server listens on [http://localhost:3000](http://localhost:3000).

| Command | What it does |
| --- | --- |
| `npm run dev` | Start Vite on port 3000 |
| `npm run lint` | Type-check with `tsc --noEmit` |
| `npm run build` | Production build to `dist` |
| `npm run preview` | Preview the production build |
| `npm run clean` | Remove `dist` |

Open a specific design with a query string, for example:

```text
http://localhost:3000/?theme=coastal-postcard
```

## Edit the Wedding Details

Sample data lives in the `wedding` object near the top of `src/components/WeddingExperience.tsx`.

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

Replace the names, date and time, venue and hall, address, invitation message, and bank accounts before a real deployment. Account numbers and names in the repo are sample values.

## Add a Theme

Theme metadata is in `src/theme.ts`.

1. Add an ID to `ThemeId`.
2. Add preview metadata to `WEDDING_THEMES`.
3. Add a layout component in `src/components/WeddingExperience.tsx`.
4. Branch to it from `SelectedExperience`.
5. Add the theme styles in `src/index.css`.

A theme here replaces the page structure, not only color tokens.

## Tech Stack

| Area | Choice |
| --- | --- |
| UI | React 19, TypeScript |
| Bundler | Vite 6, `@vitejs/plugin-react` |
| Styling | Tailwind CSS 4 via `@tailwindcss/vite`, plus theme CSS in `src/index.css` |
| Motion | Motion (`motion/react`) |
| Icons | lucide-react |
| Hosting | Vercel static build |
| CI | GitHub Actions: `npm ci`, `npm run lint`, `npm run build`, then a Playwright check in Chrome |

`package.json` still lists `three`, `@react-three/fiber`, `@react-three/drei`, and `canvas-confetti` from the earlier 3D invitation. The current screen does not use those components.

## Repository Structure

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

Older 3D invitation files remain under `src/components/` (`Background3D.tsx`, `Button3D.tsx`, `EmotionalCouple.tsx`, `InvitationContent.tsx`, `MobileInvitation.tsx`, `PCInvitation.tsx`, `ThreeScene.tsx`) and are not mounted by `App.tsx`.

## Deployment

Vercel settings, also recorded in `vercel.json`:

- Framework: Vite
- Build command: `npm run build`
- Output directory: `dist`

`vercel.json` rewrites application paths to `index.html`. A push to `main` can deploy automatically when the Vercel Git integration is connected. See [DEPLOYMENT.md](./DEPLOYMENT.md).

Before deploying:

```bash
npm ci
npm run lint
npm run build
```

## CI

`.github/workflows/ci.yml` runs on pushes and pull requests to `main`:

```text
npm ci
  → npm run lint
  → npm run build
  → Playwright in Chrome (.github/scripts/themes.py)
```

The browser check opens each of the six `?theme=` values at 360px and 1366px, confirms the matching layout and `data-theme`, checks that the page does not overflow horizontally, rejects an unknown theme, and switches back to Paper Letter from the theme picker.

## Limitations

- No guestbook server or database in the current invitation.
- Photos are design frames, not real wedding photos.
- Account numbers and names are samples.
- Replace personal details before sharing a real invitation.

## Google AI Studio

The app does not call Gemini or the Google AI API. Leftover AI Studio title, `GEMINI_API_KEY` injection, `.env.example`, and `metadata.json` from the generated starter were removed.
