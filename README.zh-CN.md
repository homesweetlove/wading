<p align="center">
  <a href="./README.md">English</a> |
  <a href="./README.ko.md">한국어</a> |
  <a href="./README.ja.md">日本語</a> |
  <strong>简体中文</strong> |
  <a href="./README.es.md">Español</a> |
  <a href="./README.de.md">Deutsch</a> |
  <a href="./README.fr.md">Français</a>
</p>

# Wading — 带有六套 React 主题的移动婚礼请柬（모바일 청첩장）

**Wading** 是用 **React、TypeScript 和 Vite** 构建的响应式 **数字婚礼请柬**（디지털 웨딩 청첩장 / 모바일 청첩장）。Paper Letter、Garden Film、Midnight Ceremony、Rose Atelier、Coastal Postcard 和 Modern Vow 这六套主题各自使用不同的布局、字体体系和动效，而不是只更换颜色。

在线演示：[wading.vercel.app](https://wading.vercel.app)

[![CI](https://github.com/homesweetlove/wading/actions/workflows/ci.yml/badge.svg)](https://github.com/homesweetlove/wading/actions/workflows/ci.yml)
![React](https://img.shields.io/badge/React-19-61DAFB?logo=react&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-5.8-3178C6?logo=typescript&logoColor=white)
![Vite](https://img.shields.io/badge/Vite-6-646CFF?logo=vite&logoColor=white)
![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-4-06B6D4?logo=tailwindcss&logoColor=white)
[![Live Demo](https://img.shields.io/badge/Live_Demo-wading.vercel.app-000000?logo=vercel&logoColor=white)](https://wading.vercel.app)

![wading demo](docs/demo.gif)

示例请柬对应 `Jihoon & Minji`、`2026.10.24`、`Grand Hyatt Seoul`（그랜드 하얏트 서울）。

## 功能

- 六套婚礼请柬布局，通过右下角的主题按钮切换
- 面向桌面、平板和手机的响应式页面
- 以天、小时、分钟和秒显示的实时 D-Day 倒计时
- 仪式日期、时间、场地、宴会厅和地址
- 场地地址的 Naver Map 搜索链接
- 新郎和新娘银行账户的复制按钮（如果剪贴板被阻止，则回退到 prompt）
- 主题选择保存在 `localStorage`（`wading_wedding_theme`）中，并在下次访问时恢复
- 可分享的主题链接，例如 `?theme=rose-atelier`；有效的 URL 主题会覆盖已保存的选择，未知值则回退到已保存的主题或 `paper-letter`
- 主题之间的动效过渡，以及滚动 reveal；`MotionConfig reducedMotion="user"` 会遵循访客的减少动态效果设置
- 不需要 API 密钥或环境变量

## 主题

| 主题 | ID | 外观 |
| --- | --- | --- |
| Paper Letter | `paper-letter` | 象牙白与棕色、衬线字体、信函式请柬、克制的 fade 与 reveal |
| Garden Film | `garden-film` | 鼠尾草绿、胶片与 Polaroid 边框、不对称主视觉、滚动时边框从不同方向进入 |
| Midnight Ceremony | `midnight-ceremony` | 深海军蓝与金色、超大字体、线条 reveal、活动海报式的日期与场地 |
| Rose Atelier | `rose-atelier` | 勃艮第丝带与腮红粉、拱形请柬，随后进入信件、日期与场地 |
| Coastal Postcard | `coastal-postcard` | 钴蓝与奶油色、帆船与波浪插画；宽屏上明信片正反面并排，手机上纵向堆叠 |
| Modern Vow | `modern-vow` | 黄油黄与橙色、粗无衬线字体、带齿孔的票券；在移动端，票根会移到请柬下方 |

Rose Atelier、Coastal Postcard 和 Modern Vow 用 SVG 和 CSS 绘制插画，因此这些设计不会加载单独的图片文件。

## 主题如何被选定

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

## 快速开始

建议使用 Node.js 20 或更新版本。CI 使用 Node.js 22。

```bash
git clone https://github.com/homesweetlove/wading.git
cd wading
npm install
npm run dev
```

开发服务器监听 [http://localhost:3000](http://localhost:3000)。

| 命令 | 作用 |
| --- | --- |
| `npm run dev` | 在端口 3000 启动 Vite |
| `npm run lint` | 使用 `tsc --noEmit` 做类型检查 |
| `npm run build` | 生产构建到 `dist` |
| `npm run preview` | 预览生产构建 |
| `npm run clean` | 删除 `dist` |

可以用查询字符串打开特定设计，例如：

```text
http://localhost:3000/?theme=coastal-postcard
```

## 编辑婚礼信息

示例数据位于 `src/components/WeddingExperience.tsx` 顶部附近的 `wedding` 对象中。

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

正式部署前，请替换姓名、日期和时间、场地和宴会厅、地址、邀请文案以及银行账户。仓库中的账号和姓名是示例值。

## 添加主题

主题元数据位于 `src/theme.ts`。

1. 向 `ThemeId` 添加一个 ID。
2. 向 `WEDDING_THEMES` 添加预览元数据。
3. 在 `src/components/WeddingExperience.tsx` 中添加布局组件。
4. 从 `SelectedExperience` 分支到该组件。
5. 在 `src/index.css` 中添加该主题的样式。

这里的主题会替换页面结构，而不只是颜色 token。

## 技术栈

| 领域 | 选择 |
| --- | --- |
| UI | React 19, TypeScript |
| 打包工具 | Vite 6, `@vitejs/plugin-react` |
| 样式 | 通过 `@tailwindcss/vite` 使用 Tailwind CSS 4，以及 `src/index.css` 中的主题 CSS |
| 动效 | Motion (`motion/react`) |
| 图标 | lucide-react |
| 托管 | Vercel 静态构建 |
| CI | GitHub Actions：`npm ci`、`npm run lint`、`npm run build`，然后在 Chrome 中进行 Playwright 检查 |

`package.json` 仍列出早期 3D 请柬留下的 `three`、`@react-three/fiber`、`@react-three/drei` 和 `canvas-confetti`。当前界面不使用这些组件。

## 仓库结构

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

较早的 3D 请柬文件仍保留在 `src/components/` 下（`Background3D.tsx`、`Button3D.tsx`、`EmotionalCouple.tsx`、`InvitationContent.tsx`、`MobileInvitation.tsx`、`PCInvitation.tsx`、`ThreeScene.tsx`），并且不会被 `App.tsx` 挂载。

## 部署

Vercel 设置，也记录在 `vercel.json` 中：

- Framework: Vite
- Build command: `npm run build`
- Output directory: `dist`

`vercel.json` 会把应用路径 rewrite 到 `index.html`。在已连接 Vercel Git 集成时，向 `main` 推送可以自动部署。参见 [DEPLOYMENT.md](./DEPLOYMENT.md)。

部署前：

```bash
npm ci
npm run lint
npm run build
```

## CI

`.github/workflows/ci.yml` 会在向 `main` 的推送和拉取请求上运行：

```text
npm ci
  → npm run lint
  → npm run build
  → Playwright in Chrome (.github/scripts/themes.py)
```

浏览器检查会在 360px 和 1366px 下分别打开六个 `?theme=` 值，确认对应布局和 `data-theme`，检查页面不会横向溢出，拒绝未知主题，并从主题选择器切回 Paper Letter。

## 限制

- 当前请柬没有留言簿服务器或数据库。
- 照片是设计边框，不是真实婚礼照片。
- 账号和姓名是示例。
- 分享真实请柬前，请替换个人信息。

## Google AI Studio

应用不会调用 Gemini 或 Google AI API。生成 starter 中残留的 AI Studio 标题、`GEMINI_API_KEY` 注入、`.env.example` 和 `metadata.json` 已被移除。
