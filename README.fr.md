<p align="center">
  <a href="./README.md">English</a> |
  <a href="./README.ko.md">한국어</a> |
  <a href="./README.ja.md">日本語</a> |
  <a href="./README.zh-CN.md">简体中文</a> |
  <a href="./README.es.md">Español</a> |
  <a href="./README.de.md">Deutsch</a> |
  <strong>Français</strong>
</p>

# Wading — Faire-part de mariage mobile (모바일 청첩장) avec six thèmes React

**Wading** est un **faire-part de mariage numérique** (디지털 웨딩 청첩장 / 모바일 청첩장) responsive, construit avec **React, TypeScript et Vite**. Six thèmes — Paper Letter, Garden Film, Midnight Ceremony, Rose Atelier, Coastal Postcard et Modern Vow — utilisent chacun une mise en page, un système typographique et un mouvement différents, et pas seulement un changement de couleur.

Démo en direct : [wading.vercel.app](https://wading.vercel.app)

[![CI](https://github.com/homesweetlove/wading/actions/workflows/ci.yml/badge.svg)](https://github.com/homesweetlove/wading/actions/workflows/ci.yml)
![React](https://img.shields.io/badge/React-19-61DAFB?logo=react&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-5.8-3178C6?logo=typescript&logoColor=white)
![Vite](https://img.shields.io/badge/Vite-6-646CFF?logo=vite&logoColor=white)
![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-4-06B6D4?logo=tailwindcss&logoColor=white)
[![Live Demo](https://img.shields.io/badge/Live_Demo-wading.vercel.app-000000?logo=vercel&logoColor=white)](https://wading.vercel.app)

![wading demo](docs/demo.gif)

Le faire-part d’exemple concerne `Jihoon & Minji`, `2026.10.24`, au `Grand Hyatt Seoul` (그랜드 하얏트 서울).

## Fonctionnalités

- Six mises en page de faire-part de mariage, commutées depuis le bouton de thème en bas à droite
- Pages responsive pour ordinateur, tablette et mobile
- Compte à rebours D-Day en direct en jours, heures, minutes et secondes
- Date, heure, lieu, salle et adresse de la cérémonie
- Lien de recherche Naver Map pour l’adresse du lieu
- Boutons de copie des comptes bancaires du marié et de la mariée (repli vers un prompt si le presse-papiers est bloqué)
- Le choix de thème est enregistré dans `localStorage` (`wading_wedding_theme`) et restauré à la visite suivante
- Liens de thème partageables tels que `?theme=rose-atelier` ; un thème d’URL valide remplace le choix enregistré, et une valeur inconnue revient au thème enregistré ou à `paper-letter`
- Transitions de mouvement entre les thèmes, plus des reveals au défilement ; `MotionConfig reducedMotion="user"` suit le réglage de mouvement réduit du visiteur
- Aucune clé d’API ni variable d’environnement requise

## Thèmes

| Thème | ID | Apparence |
| --- | --- | --- |
| Paper Letter | `paper-letter` | Ivoire et brun, caractères à empattement, faire-part en forme de lettre, fade et reveal retenus |
| Garden Film | `garden-film` | Vert sauge, cadres film et Polaroid, hero asymétrique, les cadres entrent depuis des directions différentes au défilement |
| Midnight Ceremony | `midnight-ceremony` | Bleu marine profond et or, caractères surdimensionnés, reveals de ligne, date et lieu comme une affiche d’événement |
| Rose Atelier | `rose-atelier` | Ruban bordeaux et blush, faire-part en arche menant à la lettre, à la date et au lieu |
| Coastal Postcard | `coastal-postcard` | Cobalt et crème, illustration de voilier et de vagues, recto et verso de carte postale côte à côte sur les grands écrans et empilés sur les téléphones |
| Modern Vow | `modern-vow` | Jaune beurre et orange, caractères sans empattement en gras, ticket perforé ; sur mobile, le talon passe sous le faire-part |

Rose Atelier, Coastal Postcard et Modern Vow dessinent leurs illustrations avec SVG et CSS, donc ces designs ne chargent pas de fichiers image séparés.

## Comment un thème est choisi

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

## Démarrage rapide

Node.js 20 ou plus récent est recommandé. La CI utilise Node.js 22.

```bash
git clone https://github.com/homesweetlove/wading.git
cd wading
npm install
npm run dev
```

Le serveur de développement écoute sur [http://localhost:3000](http://localhost:3000).

| Commande | Effet |
| --- | --- |
| `npm run dev` | Démarrer Vite sur le port 3000 |
| `npm run lint` | Vérifier les types avec `tsc --noEmit` |
| `npm run build` | Build de production vers `dist` |
| `npm run preview` | Prévisualiser le build de production |
| `npm run clean` | Supprimer `dist` |

Ouvrez un design précis avec une chaîne de requête, par exemple :

```text
http://localhost:3000/?theme=coastal-postcard
```

## Modifier les informations du mariage

Les données d’exemple se trouvent dans l’objet `wedding`, près du début de `src/components/WeddingExperience.tsx`.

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

Remplacez les noms, la date et l’heure, le lieu et la salle, l’adresse, le message d’invitation et les comptes bancaires avant un déploiement réel. Les numéros de compte et les noms du dépôt sont des valeurs d’exemple.

## Ajouter un thème

Les métadonnées de thème se trouvent dans `src/theme.ts`.

1. Ajoutez un ID à `ThemeId`.
2. Ajoutez des métadonnées d’aperçu à `WEDDING_THEMES`.
3. Ajoutez un composant de mise en page dans `src/components/WeddingExperience.tsx`.
4. Branchez-le depuis `SelectedExperience`.
5. Ajoutez les styles du thème dans `src/index.css`.

Ici, un thème remplace la structure de la page, pas seulement les tokens de couleur.

## Stack technique

| Domaine | Choix |
| --- | --- |
| UI | React 19, TypeScript |
| Bundler | Vite 6, `@vitejs/plugin-react` |
| Styles | Tailwind CSS 4 via `@tailwindcss/vite`, plus le CSS de thème dans `src/index.css` |
| Mouvement | Motion (`motion/react`) |
| Icônes | lucide-react |
| Hébergement | Build statique Vercel |
| CI | GitHub Actions : `npm ci`, `npm run lint`, `npm run build`, puis une vérification Playwright dans Chrome |

`package.json` liste encore `three`, `@react-three/fiber`, `@react-three/drei` et `canvas-confetti` issus de l’ancien faire-part 3D. L’écran actuel n’utilise pas ces composants.

## Structure du dépôt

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

Les anciens fichiers du faire-part 3D restent sous `src/components/` (`Background3D.tsx`, `Button3D.tsx`, `EmotionalCouple.tsx`, `InvitationContent.tsx`, `MobileInvitation.tsx`, `PCInvitation.tsx`, `ThreeScene.tsx`) et ne sont pas montés par `App.tsx`.

## Déploiement

Réglages Vercel, également consignés dans `vercel.json` :

- Framework: Vite
- Build command: `npm run build`
- Output directory: `dist`

`vercel.json` réécrit les chemins de l’application vers `index.html`. Un push vers `main` peut déployer automatiquement lorsque l’intégration Git de Vercel est connectée. Voir [DEPLOYMENT.md](./DEPLOYMENT.md).

Avant le déploiement :

```bash
npm ci
npm run lint
npm run build
```

## CI

`.github/workflows/ci.yml` s’exécute sur les push et les pull requests vers `main` :

```text
npm ci
  → npm run lint
  → npm run build
  → Playwright in Chrome (.github/scripts/themes.py)
```

La vérification navigateur ouvre chacune des six valeurs `?theme=` à 360px et 1366px, confirme la mise en page correspondante et `data-theme`, vérifie que la page ne déborde pas horizontalement, rejette un thème inconnu, et revient à Paper Letter depuis le sélecteur de thèmes.

## Limitations

- Pas de serveur ni de base de données de livre d’or dans le faire-part actuel.
- Les photos sont des cadres de design, pas de vraies photos de mariage.
- Les numéros de compte et les noms sont des exemples.
- Remplacez les informations personnelles avant de partager un vrai faire-part.

## Google AI Studio

L’application n’appelle ni Gemini ni l’API Google AI. Le titre AI Studio restant, l’injection de `GEMINI_API_KEY`, `.env.example` et `metadata.json` issus du starter généré ont été retirés.
