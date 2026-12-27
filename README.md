[![Muhammad Usama — Senior Full-Stack & AI Engineer](assets/profile-intro.svg)](https://muhammadusama64874.vercel.app/)

<div align="center">

**Karachi, Pakistan · Available for remote work**

<a href="https://muhammadusama64874.vercel.app/"><img src="https://img.shields.io/badge/Portfolio-c2fa40?style=for-the-badge&amp;logo=googlechrome&amp;logoColor=10110f" width="106" alt="Portfolio"></a>
<a href="https://www.linkedin.com/in/muhammad-usama-5996bb24b/"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&amp;logo=linkedin&amp;logoColor=white" width="81" alt="LinkedIn"></a>
<a href="https://muhammadusama64874.vercel.app/n8n-hub.html"><img src="https://img.shields.io/badge/Workflows-252a34?style=for-the-badge&amp;logo=n8n&amp;logoColor=ff806b" width="115" alt="Workflows"></a>

</div>

I build **full-stack applications and AI tools** for e-commerce, reporting and document search. I’ve shipped **81+ workflows** with n8n and Make. I also led a six-language migration from Joomla to WordPress and mapped **3,474 legacy URLs**.

## 🔀 Open-source contributions

- **[Anti-slop v4.1.5](https://github.com/miqdadbadjuber/anti-slop/releases/tag/v4.1.5)** · I fixed how Live Link resolves CSS after redirects and applies screenshot masks. I also added regression tests and CI checks. Both [#83](https://github.com/miqdadbadjuber/anti-slop/pull/83) and [#87](https://github.com/miqdadbadjuber/anti-slop/pull/87) shipped in this release.
- **[WAHA](https://github.com/devlikeapro/waha/pull/2425)** · My merged OpenAPI change lets generated clients handle messages without `mediaUrl`. I also [co-authored the MCP fix](https://github.com/devlikeapro/waha/commit/26336091a8f8b8e48c6bef22eb56f61fe13c8888) that returns HTTP 405 for unsupported GET and DELETE requests.
- **[GitHub Readme Streak Stats #978](https://github.com/DenverCoder1/github-readme-streak-stats/pull/978)** · I proposed a workflow that checks formatting on pull requests from forks without trying to push changes back to them.
- **[GitHub Readme Stats Fast #42](https://github.com/Pranesh-2005/github-readme-stats-fast/pull/42)** · My PR clarifies that the default commit count covers the past 12 months. It updates both the visible label and the screen reader text.

### Code reviews that led to fixes

- **[PapaParse #1254](https://github.com/mholt/PapaParse/pull/1254#pullrequestreview-6516609117)** · I showed how reading a getter twice per row changed CSV values from `10, 20` to `20, 40`. I verified that the [author’s fix](https://github.com/mholt/PapaParse/pull/1254/commits/e202a095c12bb4238c40efbe68aed8ba8efe16d3) restored the original values and passed all 68 export tests.
- **[n8n · Quick Base](https://github.com/n8n-io/n8n/pull/48751#pullrequestreview-6516402611)** · I showed how requesting 100 records and receiving 60 could skip the next 40. The [author’s fix](https://github.com/n8n-io/n8n/commit/c5599ed4641199d3f20687cc4a6fdb133dc273ba) advances by the number of records returned and adds a regression test for that case.
- **[CopilotKit · OpenDots](https://github.com/CopilotKit/OpenDots/pull/218#pullrequestreview-6516298202)** · I found that sending a chat message could save a recovered draft before the user chose what to do with it. The [author reproduced and fixed it](https://github.com/CopilotKit/OpenDots/pull/218#issuecomment-8103841102). Chat now waits for the user to save or discard the draft.

## 🚀 Selected projects

### [Minesweeper AI](https://github.com/MUHAMMADUSAMA64874/minesweeper-ml) · Python & PyTorch

My hybrid solver won **389 of 1,000 expert games**. The rules-only solver won **196** on the same boards. It computes exact probabilities where feasible and uses a neural network to estimate risk on larger groups of cells.

[Benchmark CSV](https://github.com/MUHAMMADUSAMA64874/minesweeper-ml/blob/main/results/comparison_expert.csv) · [Solver](https://github.com/MUHAMMADUSAMA64874/minesweeper-ml/blob/main/agents/hybrid_agent.py) · [Evaluation code](https://github.com/MUHAMMADUSAMA64874/minesweeper-ml/blob/main/evaluate.py)

| Project | What it does |
| --- | --- |
| [Order processing · n8n](https://github.com/MUHAMMADUSAMA64874/n8n-E-commerce-Order-Processor) | Validates incoming orders, checks inventory and routes low-stock items for attention before fulfilment. |
| [WristLab · D Watch 7](https://github.com/MUHAMMADUSAMA64874/Dwatch7) | Displays live Bluetooth telemetry and documents how I decoded the watch protocol. [Explore the dashboard and 20 games](https://muhammadusama64874.github.io/Dwatch7/). |
| [Background removal · FastAPI](https://github.com/MUHAMMADUSAMA64874/bg-removal-service) | Reuses a single inference session to process image uploads. Includes a browser test page and Docker setup. |
| [Motion Arcade · MediaPipe & Three.js](https://github.com/MUHAMMADUSAMA64874/hand_detection_game/pull/2) | [Play Fruit Frenzy and Skybound](https://handdetectiongamecamera.vercel.app/) with hand gestures. Swipe with one finger to slice fruit or pinch to jump between islands. Camera frames stay in the browser. |
| [ESP32 controller · BLE](https://github.com/MUHAMMADUSAMA64874/Game-Contorller-ESP32) | Pairs a wireless gamepad with a PC or phone. Includes firmware, wiring instructions and a Python tester. |

<details>
<summary><strong>More work in commerce, AI and 3D</strong></summary>

| Project | What I built |
| --- | --- |
| [PDF search](https://muhammadusama64874.vercel.app/n8n-hub.html#vector-database-b03d8a39) | A 16-node RAG workflow that answers questions about PDFs using Gemini, Supabase and Claude. |
| [Course bookings](https://muhammadusama64874.vercel.app/#project-chef-academy) | A PHP waitlist that alerts admissions on the fifth request for a full class. [Demo logic](https://muhammadusama64874.vercel.app/js/booking-example.js) |
| [Monthly reports](https://muhammadusama64874.vercel.app/#project-n8n-workflow-hub) | n8n calculates metrics in code, uses Ollama for chart data and builds a Google Slides deck. |
| [3D workshop](https://muhammadusama64874.vercel.app/#project-seercon) | An interactive Three.js workshop with a moving crane, an exploded view and image fallbacks for devices without WebGL. |
| [ASL prototype](https://muhammadusama64874.vercel.app/#project-asl-gesture-interpreter) | An Android app that recognises hand shapes on the phone with MediaPipe and TensorFlow Lite. |
| [QRlytics](https://muhammadusama64874.vercel.app/#project-qrlytics) | A Laravel dashboard for editing QR destinations and tracking campaign scans. Staging preview. |

</details>

[Explore the portfolio →](https://muhammadusama64874.vercel.app/#archive) · [Browse automation workflows →](https://muhammadusama64874.vercel.app/n8n-hub.html)

## 🛠️ Tech stack

<p><img src="https://skillicons.dev/icons?i=react,js,threejs,python,pytorch,fastapi,php,laravel,wordpress,mysql,supabase,docker&amp;perline=12" alt="React, JavaScript, Three.js, Python, PyTorch, FastAPI, PHP, Laravel, WordPress, MySQL, Supabase and Docker"></p>

**Web & commerce** · React, Three.js, Laravel, WordPress, WooCommerce, Shopify Liquid<br>
**AI & automation** · Python, PyTorch, MediaPipe, vector search, Ollama, n8n, Make<br>
**APIs & data** · FastAPI, webhooks, MySQL, PostgreSQL, Supabase, Docker

**BS Computer Science** · KIET, 2022–2026

## 📊 GitHub activity

<p align="center">
  <img width="400" src="https://raw.githubusercontent.com/MUHAMMADUSAMA64874/MUHAMMADUSAMA64874/main/assets/github-stats.svg?v=16b2d279fc8f" alt="GitHub rank, commits, pull requests, code reviews, issues, stars and repositories contributed to">
  <img width="400" src="https://raw.githubusercontent.com/MUHAMMADUSAMA64874/MUHAMMADUSAMA64874/main/assets/github-streak.svg?v=0c2660b111e8" alt="Total GitHub contributions, current streak and longest streak">
</p>

<p align="center"><a href="https://github.com/MUHAMMADUSAMA64874#js-contribution-activity">Contribution history</a> · <a href="https://github.com/MUHAMMADUSAMA64874/MUHAMMADUSAMA64874/actions/workflows/snake.yml">Daily refresh</a></p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/github-snake-dark.svg?v=52063794050" />
  <source media="(prefers-color-scheme: light)" srcset="assets/github-snake.svg?v=52063794050" />
  <img alt="Snake eating my GitHub contributions" src="assets/github-snake.svg?v=52063794050" />
</picture>

---

<p align="center"><strong>Hiring a full-stack or AI engineer?</strong> <a href="https://www.linkedin.com/in/muhammad-usama-5996bb24b/">Connect on LinkedIn</a> · <a href="https://muhammadusama64874.vercel.app/">View my portfolio</a> · <a href="https://muhammadusama64874.vercel.app/Muhammad-Usama-CV.pdf">Download CV</a></p>
