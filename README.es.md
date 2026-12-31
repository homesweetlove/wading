<p align="center">
  <a href="./README.md">English</a> |
  <a href="./README.ko.md">한국어</a> |
  <a href="./README.ja.md">日本語</a> |
  <a href="./README.zh-CN.md">简体中文</a> |
  <strong>Español</strong> |
  <a href="./README.de.md">Deutsch</a> |
  <a href="./README.fr.md">Français</a>
</p>

# Wading — Invitación de boda móvil (모바일 청첩장) con seis temas de React

**Wading** es una **invitación digital de boda** (디지털 웨딩 청첩장 / 모바일 청첩장) adaptable, construida con **React, TypeScript y Vite**. Seis temas — Paper Letter, Garden Film, Midnight Ceremony, Rose Atelier, Coastal Postcard y Modern Vow — usan cada uno un diseño, un sistema tipográfico y un movimiento distintos, no solo un cambio de color.

Demo en vivo: [wading.vercel.app](https://wading.vercel.app)

[![CI](https://github.com/homesweetlove/wading/actions/workflows/ci.yml/badge.svg)](https://github.com/homesweetlove/wading/actions/workflows/ci.yml)
![React](https://img.shields.io/badge/React-19-61DAFB?logo=react&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-5.8-3178C6?logo=typescript&logoColor=white)
![Vite](https://img.shields.io/badge/Vite-6-646CFF?logo=vite&logoColor=white)
![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-4-06B6D4?logo=tailwindcss&logoColor=white)
[![Live Demo](https://img.shields.io/badge/Live_Demo-wading.vercel.app-000000?logo=vercel&logoColor=white)](https://wading.vercel.app)

![wading demo](docs/demo.gif)

La invitación de ejemplo es para `Jihoon & Minji`, `2026.10.24`, en `Grand Hyatt Seoul` (그랜드 하얏트 서울).

## Funciones

- Seis diseños de invitación de boda, que se cambian con el botón de tema de la esquina inferior derecha
- Páginas adaptables para escritorio, tableta y móvil
- Cuenta atrás D-Day en vivo en días, horas, minutos y segundos
- Fecha, hora, lugar, salón y dirección de la ceremonia
- Enlace de búsqueda de Naver Map para la dirección del lugar
- Botones para copiar las cuentas bancarias del novio y de la novia (si el portapapeles está bloqueado, se usa un prompt)
- La elección de tema se guarda en `localStorage` (`wading_wedding_theme`) y se restaura en la siguiente visita
- Enlaces de tema compartibles como `?theme=rose-atelier`; un tema válido en la URL anula la elección guardada, y un valor desconocido vuelve al tema guardado o a `paper-letter`
- Transiciones de movimiento entre temas, además de reveals al hacer scroll; `MotionConfig reducedMotion="user"` sigue el ajuste de movimiento reducido del visitante
- No se requiere clave de API ni variable de entorno

## Temas

| Tema | ID | Aspecto |
| --- | --- | --- |
| Paper Letter | `paper-letter` | Marfil y marrón, tipografía serif, invitación en forma de carta, fade y reveal contenidos |
| Garden Film | `garden-film` | Verde salvia, marcos de película y Polaroid, héroe asimétrico, los marcos entran desde distintas direcciones al hacer scroll |
| Midnight Ceremony | `midnight-ceremony` | Azul marino profundo y dorado, tipografía de gran tamaño, reveals de línea, fecha y lugar como un cartel de evento |
| Rose Atelier | `rose-atelier` | Cinta burdeos y rosa blush, invitación en arco que conduce a la carta, la fecha y el lugar |
| Coastal Postcard | `coastal-postcard` | Cobalto y crema, ilustración de velero y olas, anverso y reverso de la postal lado a lado en pantallas anchas y apilados en teléfonos |
| Modern Vow | `modern-vow` | Amarillo mantequilla y naranja, tipografía sans en negrita, ticket perforado; en móvil el talón pasa debajo de la invitación |

Rose Atelier, Coastal Postcard y Modern Vow dibujan sus ilustraciones con SVG y CSS, así que esos diseños no cargan archivos de imagen aparte.

## Cómo se elige un tema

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

## Inicio rápido

Se recomienda Node.js 20 o posterior. CI usa Node.js 22.

```bash
git clone https://github.com/homesweetlove/wading.git
cd wading
npm install
npm run dev
```

El servidor de desarrollo escucha en [http://localhost:3000](http://localhost:3000).

| Comando | Qué hace |
| --- | --- |
| `npm run dev` | Inicia Vite en el puerto 3000 |
| `npm run lint` | Comprueba tipos con `tsc --noEmit` |
| `npm run build` | Compilación de producción a `dist` |
| `npm run preview` | Previsualiza la compilación de producción |
| `npm run clean` | Elimina `dist` |

Abre un diseño concreto con una cadena de consulta, por ejemplo:

```text
http://localhost:3000/?theme=coastal-postcard
```

## Editar los datos de la boda

Los datos de ejemplo están en el objeto `wedding`, cerca del inicio de `src/components/WeddingExperience.tsx`.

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

Sustituye los nombres, la fecha y la hora, el lugar y el salón, la dirección, el mensaje de invitación y las cuentas bancarias antes de un despliegue real. Los números de cuenta y los nombres del repositorio son valores de ejemplo.

## Añadir un tema

Los metadatos de tema están en `src/theme.ts`.

1. Añade un ID a `ThemeId`.
2. Añade metadatos de vista previa a `WEDDING_THEMES`.
3. Añade un componente de diseño en `src/components/WeddingExperience.tsx`.
4. Deriva hacia él desde `SelectedExperience`.
5. Añade los estilos del tema en `src/index.css`.

Aquí un tema sustituye la estructura de la página, no solo los tokens de color.

## Stack técnico

| Área | Elección |
| --- | --- |
| UI | React 19, TypeScript |
| Empaquetador | Vite 6, `@vitejs/plugin-react` |
| Estilos | Tailwind CSS 4 mediante `@tailwindcss/vite`, más CSS de tema en `src/index.css` |
| Movimiento | Motion (`motion/react`) |
| Iconos | lucide-react |
| Alojamiento | Compilación estática en Vercel |
| CI | GitHub Actions: `npm ci`, `npm run lint`, `npm run build` y después una comprobación de Playwright en Chrome |

`package.json` todavía lista `three`, `@react-three/fiber`, `@react-three/drei` y `canvas-confetti` de la invitación 3D anterior. La pantalla actual no usa esos componentes.

## Estructura del repositorio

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

Los archivos antiguos de la invitación 3D permanecen en `src/components/` (`Background3D.tsx`, `Button3D.tsx`, `EmotionalCouple.tsx`, `InvitationContent.tsx`, `MobileInvitation.tsx`, `PCInvitation.tsx`, `ThreeScene.tsx`) y `App.tsx` no los monta.

## Despliegue

Ajustes de Vercel, también registrados en `vercel.json`:

- Framework: Vite
- Build command: `npm run build`
- Output directory: `dist`

`vercel.json` reescribe las rutas de la aplicación a `index.html`. Un push a `main` puede desplegar automáticamente cuando la integración Git de Vercel está conectada. Consulta [DEPLOYMENT.md](./DEPLOYMENT.md).

Antes de desplegar:

```bash
npm ci
npm run lint
npm run build
```

## CI

`.github/workflows/ci.yml` se ejecuta en pushes y pull requests a `main`:

```text
npm ci
  → npm run lint
  → npm run build
  → Playwright in Chrome (.github/scripts/themes.py)
```

La comprobación del navegador abre cada uno de los seis valores `?theme=` a 360px y 1366px, confirma el diseño correspondiente y `data-theme`, comprueba que la página no desborde en horizontal, rechaza un tema desconocido y vuelve a Paper Letter desde el selector de temas.

## Limitaciones

- No hay servidor ni base de datos de libro de visitas en la invitación actual.
- Las fotos son marcos de diseño, no fotos reales de boda.
- Los números de cuenta y los nombres son de ejemplo.
- Sustituye los datos personales antes de compartir una invitación real.

## Google AI Studio

La aplicación no llama a Gemini ni a la API de Google AI. Se eliminaron el título restante de AI Studio, la inyección de `GEMINI_API_KEY`, `.env.example` y `metadata.json` del starter generado.
