<p align="center">
  <a href="./README.md">English</a> |
  <a href="./README.ko.md">한국어</a> |
  <a href="./README.ja.md">日本語</a> |
  <a href="./README.zh-CN.md">简体中文</a> |
  <a href="./README.es.md">Español</a> |
  <strong>Deutsch</strong> |
  <a href="./README.fr.md">Français</a>
</p>

# Wading — Mobile Hochzeitseinladung (모바일 청첩장) mit sechs React-Themes

**Wading** ist eine responsive **digitale Hochzeitseinladung** (디지털 웨딩 청첩장 / 모바일 청첩장), gebaut mit **React, TypeScript und Vite**. Sechs Themes — Paper Letter, Garden Film, Midnight Ceremony, Rose Atelier, Coastal Postcard und Modern Vow — verwenden jeweils ein anderes Layout, Schriftsystem und Motion, nicht nur einen Farbwechsel.

Live-Demo: [wading.vercel.app](https://wading.vercel.app)

[![CI](https://github.com/homesweetlove/wading/actions/workflows/ci.yml/badge.svg)](https://github.com/homesweetlove/wading/actions/workflows/ci.yml)
![React](https://img.shields.io/badge/React-19-61DAFB?logo=react&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-5.8-3178C6?logo=typescript&logoColor=white)
![Vite](https://img.shields.io/badge/Vite-6-646CFF?logo=vite&logoColor=white)
![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-4-06B6D4?logo=tailwindcss&logoColor=white)
[![Live Demo](https://img.shields.io/badge/Live_Demo-wading.vercel.app-000000?logo=vercel&logoColor=white)](https://wading.vercel.app)

![wading demo](docs/demo.gif)

Die Beispiel-Einladung gilt für `Jihoon & Minji`, `2026.10.24`, im `Grand Hyatt Seoul` (그랜드 하얏트 서울).

## Funktionen

- Sechs Hochzeitseinladungs-Layouts, umschaltbar über die Theme-Schaltfläche unten rechts
- Responsive Seiten für Desktop, Tablet und Mobilgerät
- Live-D-Day-Countdown in Tagen, Stunden, Minuten und Sekunden
- Datum, Uhrzeit, Ort, Saal und Adresse der Zeremonie
- Naver-Map-Suchlink für die Adresse des Veranstaltungsorts
- Kopierschaltflächen für die Bankkonten von Bräutigam und Braut (fällt auf einen Prompt zurück, wenn die Zwischenablage blockiert ist)
- Die Theme-Wahl wird in `localStorage` (`wading_wedding_theme`) gespeichert und beim nächsten Besuch wiederhergestellt
- Teilbare Theme-Links wie `?theme=rose-atelier`; ein gültiges URL-Theme überschreibt die gespeicherte Wahl, und ein unbekannter Wert fällt auf das gespeicherte Theme oder `paper-letter` zurück
- Motion-Übergänge zwischen Themes sowie Scroll-Reveals; `MotionConfig reducedMotion="user"` folgt der Reduced-Motion-Einstellung des Besuchers
- Kein API-Schlüssel und keine Umgebungsvariable erforderlich

## Themes

| Theme | ID | Erscheinungsbild |
| --- | --- | --- |
| Paper Letter | `paper-letter` | Elfenbein und Braun, Serifenschrift, Einladung im Briefstil, zurückhaltendes Fade und Reveal |
| Garden Film | `garden-film` | Salbeigrün, Film- und Polaroid-Rahmen, asymmetrischer Hero, Rahmen erscheinen beim Scrollen aus verschiedenen Richtungen |
| Midnight Ceremony | `midnight-ceremony` | Tiefes Navy und Gold, übergroße Schrift, Linien-Reveals, Datum und Ort wie auf einem Event-Poster |
| Rose Atelier | `rose-atelier` | Bordeauxfarbenes Band und Blush, bogenförmige Einladung, die zu Brief, Datum und Ort führt |
| Coastal Postcard | `coastal-postcard` | Kobalt und Creme, Segelboot- und Wellenillustration, Postkarten Vorder- und Rückseite nebeneinander auf breiten Bildschirmen und gestapelt auf Telefonen |
| Modern Vow | `modern-vow` | Buttergelb und Orange, fette serifenlose Schrift, perforiertes Ticket; auf Mobilgeräten wandert der Abriss unter die Einladung |

Rose Atelier, Coastal Postcard und Modern Vow zeichnen ihre Illustrationen mit SVG und CSS, daher laden diese Designs keine separaten Bilddateien.

## Wie ein Theme gewählt wird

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

## Schnellstart

Node.js 20 oder neuer wird empfohlen. CI verwendet Node.js 22.

```bash
git clone https://github.com/homesweetlove/wading.git
cd wading
npm install
npm run dev
```

Der Dev-Server lauscht auf [http://localhost:3000](http://localhost:3000).

| Befehl | Wirkung |
| --- | --- |
| `npm run dev` | Vite auf Port 3000 starten |
| `npm run lint` | Typprüfung mit `tsc --noEmit` |
| `npm run build` | Produktions-Build nach `dist` |
| `npm run preview` | Produktions-Build vorschauen |
| `npm run clean` | `dist` entfernen |

Ein bestimmtes Design mit einer Query-Zeichenfolge öffnen, zum Beispiel:

```text
http://localhost:3000/?theme=coastal-postcard
```

## Hochzeitsdaten bearbeiten

Beispieldaten liegen im Objekt `wedding` nahe dem Anfang von `src/components/WeddingExperience.tsx`.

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

Ersetzen Sie Namen, Datum und Uhrzeit, Ort und Saal, Adresse, Einladungstext und Bankkonten vor einem echten Deployment. Kontonummern und Namen im Repository sind Beispielwerte.

## Ein Theme hinzufügen

Theme-Metadaten liegen in `src/theme.ts`.

1. Eine ID zu `ThemeId` hinzufügen.
2. Vorschau-Metadaten zu `WEDDING_THEMES` hinzufügen.
3. Eine Layout-Komponente in `src/components/WeddingExperience.tsx` hinzufügen.
4. Von `SelectedExperience` dorthin verzweigen.
5. Die Theme-Stile in `src/index.css` hinzufügen.

Ein Theme ersetzt hier die Seitenstruktur, nicht nur Farb-Tokens.

## Tech-Stack

| Bereich | Wahl |
| --- | --- |
| UI | React 19, TypeScript |
| Bundler | Vite 6, `@vitejs/plugin-react` |
| Styling | Tailwind CSS 4 über `@tailwindcss/vite`, plus Theme-CSS in `src/index.css` |
| Motion | Motion (`motion/react`) |
| Icons | lucide-react |
| Hosting | Statischer Vercel-Build |
| CI | GitHub Actions: `npm ci`, `npm run lint`, `npm run build`, danach eine Playwright-Prüfung in Chrome |

`package.json` listet weiterhin `three`, `@react-three/fiber`, `@react-three/drei` und `canvas-confetti` aus der früheren 3D-Einladung. Der aktuelle Bildschirm verwendet diese Komponenten nicht.

## Repository-Struktur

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

Ältere 3D-Einladungsdateien bleiben unter `src/components/` (`Background3D.tsx`, `Button3D.tsx`, `EmotionalCouple.tsx`, `InvitationContent.tsx`, `MobileInvitation.tsx`, `PCInvitation.tsx`, `ThreeScene.tsx`) und werden von `App.tsx` nicht eingebunden.

## Deployment

Vercel-Einstellungen, ebenfalls in `vercel.json` festgehalten:

- Framework: Vite
- Build command: `npm run build`
- Output directory: `dist`

`vercel.json` schreibt Anwendungspfade auf `index.html` um. Ein Push auf `main` kann automatisch deployen, wenn die Vercel-Git-Integration verbunden ist. Siehe [DEPLOYMENT.md](./DEPLOYMENT.md).

Vor dem Deployment:

```bash
npm ci
npm run lint
npm run build
```

## CI

`.github/workflows/ci.yml` läuft bei Pushes und Pull Requests auf `main`:

```text
npm ci
  → npm run lint
  → npm run build
  → Playwright in Chrome (.github/scripts/themes.py)
```

Die Browserprüfung öffnet jeden der sechs `?theme=`-Werte bei 360px und 1366px, bestätigt das passende Layout und `data-theme`, prüft, dass die Seite horizontal nicht überläuft, weist ein unbekanntes Theme zurück und wechselt über den Theme-Picker zurück zu Paper Letter.

## Einschränkungen

- Kein Gästebuch-Server und keine Datenbank in der aktuellen Einladung.
- Fotos sind Designrahmen, keine echten Hochzeitsfotos.
- Kontonummern und Namen sind Beispiele.
- Persönliche Angaben vor dem Teilen einer echten Einladung ersetzen.

## Google AI Studio

Die App ruft weder Gemini noch die Google AI API auf. Übrig gebliebener AI-Studio-Titel, `GEMINI_API_KEY`-Injektion, `.env.example` und `metadata.json` aus dem generierten Starter wurden entfernt.
