<p align="center">
  <a href="./README.md">English</a> |
  <a href="./README.ko.md">한국어</a> |
  <strong>日本語</strong> |
  <a href="./README.zh-CN.md">简体中文</a> |
  <a href="./README.es.md">Español</a> |
  <a href="./README.de.md">Deutsch</a> |
  <a href="./README.fr.md">Français</a>
</p>

# Wading — 6つの React テーマを備えたモバイルウェディング招待状（모바일 청첩장）

**Wading** は **React、TypeScript、Vite** で作られたレスポンシブな **デジタルウェディング招待状**（디지털 웨딩 청첩장 / 모바일 청첩장）です。Paper Letter、Garden Film、Midnight Ceremony、Rose Atelier、Coastal Postcard、Modern Vow の 6 つのテーマは、色だけを差し替えるのではなく、それぞれ異なるレイアウト、書体、モーションを使います。

ライブデモ: [wading.vercel.app](https://wading.vercel.app)

[![CI](https://github.com/homesweetlove/wading/actions/workflows/ci.yml/badge.svg)](https://github.com/homesweetlove/wading/actions/workflows/ci.yml)
![React](https://img.shields.io/badge/React-19-61DAFB?logo=react&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-5.8-3178C6?logo=typescript&logoColor=white)
![Vite](https://img.shields.io/badge/Vite-6-646CFF?logo=vite&logoColor=white)
![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-4-06B6D4?logo=tailwindcss&logoColor=white)
[![Live Demo](https://img.shields.io/badge/Live_Demo-wading.vercel.app-000000?logo=vercel&logoColor=white)](https://wading.vercel.app)

![wading demo](docs/demo.gif)

サンプルの招待状は `Jihoon & Minji`、`2026.10.24`、`Grand Hyatt Seoul`（그랜드 하얏트 서울）です。

## 機能

- 右下のテーマボタンで切り替える 6 種類のウェディング招待状レイアウト
- デスクトップ、タブレット、モバイル向けのレスポンシブページ
- 日、時間、分、秒単位のライブ D-Day カウントダウン
- 挙式の日付、時刻、会場、ホール、住所
- 会場住所の Naver Map 検索リンク
- 新郎と新婦の口座番号のコピーボタン（クリップボードがブロックされている場合は prompt にフォールバック）
- テーマの選択は `localStorage`（`wading_wedding_theme`）に保存され、次回訪問時に復元
- `?theme=rose-atelier` のような共有可能なテーマリンク。有効な URL テーマは保存済みの選択より優先され、不明な値は保存済みテーマまたは `paper-letter` にフォールバック
- テーマ間のモーション遷移とスクロール reveal。`MotionConfig reducedMotion="user"` は訪問者の reduced-motion 設定に従う
- API キーや環境変数は不要

## テーマ

| テーマ | ID | 見た目 |
| --- | --- | --- |
| Paper Letter | `paper-letter` | アイボリーとブラウン、セリフ書体、手紙形式の招待状、控えめな fade と reveal |
| Garden Film | `garden-film` | セージグリーン、フィルムと Polaroid のフレーム、非対称のヒーロー、スクロール時にフレームが異なる方向から登場 |
| Midnight Ceremony | `midnight-ceremony` | 深いネイビーとゴールド、大きな書体、ライン reveal、イベントポスターのような日付と会場 |
| Rose Atelier | `rose-atelier` | バーガンディのリボンとブラッシュ、手紙・日付・会場へ続くアーチ型の招待状 |
| Coastal Postcard | `coastal-postcard` | コバルトとクリーム、帆船と波のイラスト、広い画面ではポストカードの表と裏を並べ、スマートフォンでは縦に配置 |
| Modern Vow | `modern-vow` | バターイエローとオレンジ、太いサンセリフ書体、ミシン目付きチケット。モバイルでは切り取り部分が招待状の下に移動 |

Rose Atelier、Coastal Postcard、Modern Vow は SVG と CSS でイラストを描くため、これらのデザインは別の画像ファイルを読み込みません。

## テーマの選ばれ方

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

## クイックスタート

Node.js 20 以降を推奨します。CI は Node.js 22 を使います。

```bash
git clone https://github.com/homesweetlove/wading.git
cd wading
npm install
npm run dev
```

開発サーバーは [http://localhost:3000](http://localhost:3000) で待ち受けます。

| コマンド | 内容 |
| --- | --- |
| `npm run dev` | ポート 3000 で Vite を起動 |
| `npm run lint` | `tsc --noEmit` で型チェック |
| `npm run build` | `dist` への本番ビルド |
| `npm run preview` | 本番ビルドのプレビュー |
| `npm run clean` | `dist` を削除 |

クエリ文字列で特定のデザインを開けます。例:

```text
http://localhost:3000/?theme=coastal-postcard
```

## ウェディング情報の編集

サンプルデータは `src/components/WeddingExperience.tsx` の先頭付近にある `wedding` オブジェクトにあります。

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

本番デプロイの前に、名前、日付と時刻、会場とホール、住所、招待メッセージ、口座を差し替えてください。リポジトリ内の口座番号と名前はサンプル値です。

## テーマの追加

テーマのメタデータは `src/theme.ts` にあります。

1. `ThemeId` に ID を追加します。
2. `WEDDING_THEMES` にプレビュー用メタデータを追加します。
3. `src/components/WeddingExperience.tsx` にレイアウトコンポーネントを追加します。
4. `SelectedExperience` からそのコンポーネントへ分岐します。
5. `src/index.css` にテーマのスタイルを追加します。

ここでのテーマは、カラートークンだけでなくページ構造を置き換えます。

## 技術スタック

| 領域 | 選択 |
| --- | --- |
| UI | React 19, TypeScript |
| バンドラー | Vite 6, `@vitejs/plugin-react` |
| スタイリング | `@tailwindcss/vite` 経由の Tailwind CSS 4、および `src/index.css` のテーマ CSS |
| モーション | Motion (`motion/react`) |
| アイコン | lucide-react |
| ホスティング | Vercel の静的ビルド |
| CI | GitHub Actions: `npm ci`、`npm run lint`、`npm run build`、続いて Chrome での Playwright チェック |

`package.json` には、以前の 3D 招待状由来の `three`、`@react-three/fiber`、`@react-three/drei`、`canvas-confetti` がまだ記載されています。現在の画面はそれらのコンポーネントを使いません。

## リポジトリ構成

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

以前の 3D 招待状ファイルは `src/components/` 配下に残っており（`Background3D.tsx`、`Button3D.tsx`、`EmotionalCouple.tsx`、`InvitationContent.tsx`、`MobileInvitation.tsx`、`PCInvitation.tsx`、`ThreeScene.tsx`）、`App.tsx` からはマウントされません。

## デプロイ

`vercel.json` にも記録されている Vercel の設定:

- Framework: Vite
- Build command: `npm run build`
- Output directory: `dist`

`vercel.json` はアプリケーションのパスを `index.html` に rewrite します。Vercel の Git 連携が接続されていれば、`main` への push で自動デプロイできます。[DEPLOYMENT.md](./DEPLOYMENT.md) を参照してください。

デプロイ前:

```bash
npm ci
npm run lint
npm run build
```

## CI

`.github/workflows/ci.yml` は `main` への push と pull request で実行されます。

```text
npm ci
  → npm run lint
  → npm run build
  → Playwright in Chrome (.github/scripts/themes.py)
```

ブラウザチェックは 6 つの `?theme=` 値をそれぞれ 360px と 1366px で開き、対応するレイアウトと `data-theme` を確認し、ページが横方向にはみ出さないことを検査し、不明なテーマを拒否し、テーマピッカーから Paper Letter に戻します。

## 制限

- 現在の招待状にゲストブックのサーバーやデータベースはありません。
- 写真は実際のウェディング写真ではなく、デザイン用のフレームです。
- 口座番号と名前はサンプルです。
- 実際の招待状を共有する前に、個人情報を差し替えてください。

## Google AI Studio

アプリは Gemini や Google AI API を呼び出しません。生成されたスターターから残っていた AI Studio のタイトル、`GEMINI_API_KEY` の注入、`.env.example`、`metadata.json` は削除しました。
