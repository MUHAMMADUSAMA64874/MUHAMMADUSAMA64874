[![Muhammad Usama — Senior Full-Stack & AI Engineer](assets/profile-intro.svg)](https://muhammadusama64874.vercel.app/)

<div align="center">

**Karachi, Pakistan · Available for remote work**

<a href="https://muhammadusama64874.vercel.app/"><img src="https://img.shields.io/badge/Portfolio-c2fa40?style=for-the-badge&amp;logo=googlechrome&amp;logoColor=10110f" width="106" alt="Portfolio"></a>
<a href="https://www.linkedin.com/in/muhammad-usama-5996bb24b/"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&amp;logo=linkedin&amp;logoColor=white" width="81" alt="LinkedIn"></a>
<a href="https://muhammadusama64874.vercel.app/n8n-hub.html"><img src="https://img.shields.io/badge/Workflows-252a34?style=for-the-badge&amp;logo=n8n&amp;logoColor=ff806b" width="115" alt="Workflows"></a>

</div>

I build **full-stack applications and AI tools** for e-commerce, reporting and document search. I’ve shipped **81+ workflows** with n8n and Make. I also led a six-language migration from Joomla to WordPress and mapped **3,474 legacy URLs**.

## 🔀 Open-source contributions

**13 merged pull requests across 10 external repositories** · [View all merged PRs](https://github.com/search?q=author%3AMUHAMMADUSAMA64874+is%3Apr+is%3Amerged+is%3Apublic+-user%3AMUHAMMADUSAMA64874&type=pullrequests)

| Project | What changed |
| --- | --- |
| **llmman** | Each chat keeps its [unsent draft](https://github.com/llmmanorg/llmman/pull/1284) and [attachments](https://github.com/llmmanorg/llmman/pull/1358) even if you switch chats while a file is loading. A [save warning](https://github.com/llmmanorg/llmman/pull/1405) tells you whether the messages or just the chat list failed to save. |
| **Obyflow** | The [Node.js and Python SDKs](https://github.com/Obyflow/obyflow/pull/302) now return Milvus search results even when telemetry fails to record a filter such as `id > 0`. |
| **pyexcel** | [pyexcel-xlsxr](https://github.com/pyexcel/pyexcel-xlsxr/pull/18) reads `43879` as **18 February 2020** in a date cell and keeps it numeric in a plain cell. [pyexcel-xlsx](https://github.com/pyexcel/pyexcel-xlsx/pull/68) can filter hidden sheets in read-only mode on older versions of openpyxl. |
| **WAHA** | [Generated clients](https://github.com/devlikeapro/waha/pull/2425) now accept messages without `mediaUrl`. I also [co-authored the MCP fix](https://github.com/devlikeapro/waha/commit/26336091a8f8b8e48c6bef22eb56f61fe13c8888) that returns HTTP 405 for unsupported GET and DELETE requests. |

<details>
<summary><strong>Six more merged PRs</strong> · Anti-slop, Lilyzono, tincan, whynot and GitHub Readme Stats Fast</summary>

- **[Anti-slop v4.1.5](https://github.com/miqdadbadjuber/anti-slop/releases/tag/v4.1.5)** · I fixed [stylesheet resolution after redirects and screenshot masking](https://github.com/miqdadbadjuber/anti-slop/pull/87) and added [regression tests and CI checks](https://github.com/miqdadbadjuber/anti-slop/pull/83) for failed updates and invalid inputs.
- **[Lilyzono](https://github.com/lilyzono-world/lilyzono/pull/118)** · The XLSX importer keeps every line of a translation when the page number spans several rows.
- **[tincan CLI](https://github.com/bilalyazicioglu/tincan-cli/pull/218)** · Pressing Enter on an overlong message keeps the text in the editor and shows the character count and limit.
- **[whynot](https://github.com/thecodeworm/whynot/pull/148)** · JSON output now warns when cron will split a command at an unescaped `%`.
- **[GitHub Readme Stats Fast](https://github.com/Pranesh-2005/github-readme-stats-fast/pull/42)** · The commit count label and screen reader description now specify the default 12-month window.

</details>

**Proposed changes** · [Retry a failed chat save in llmman](https://github.com/llmmanorg/llmman/pull/1459) · [Check formatting on forked PRs in GitHub Readme Streak Stats](https://github.com/DenverCoder1/github-readme-streak-stats/pull/978)

### Code reviews that led to fixes

- **[n8n · Rename Keys](https://github.com/n8n-io/n8n/pull/47349#issuecomment-8123614659)** · I found that swapping `price.usd` and `qty` could overwrite `price`. The author [added my example as a regression test](https://github.com/n8n-io/n8n/pull/47349#issuecomment-8123837808), and I [verified the fix](https://github.com/n8n-io/n8n/pull/47349#issuecomment-8124248482) with 12 tests and three workflows.
- **[PapaParse](https://github.com/mholt/PapaParse/pull/1254#pullrequestreview-6516609117)** · Reading a getter twice per row changed CSV values from `10, 20` to `20, 40`. I verified that the [fix](https://github.com/mholt/PapaParse/pull/1254/commits/e202a095c12bb4238c40efbe68aed8ba8efe16d3) restored the original values and passed all 68 export tests.
- **[n8n · Quick Base](https://github.com/n8n-io/n8n/pull/48751#pullrequestreview-6516402611)** · I showed how requesting 100 records and receiving 60 could skip the next 40. The [fix](https://github.com/n8n-io/n8n/commit/c5599ed4641199d3f20687cc4a6fdb133dc273ba) advances by the number returned.
- **[CopilotKit · OpenDots](https://github.com/CopilotKit/OpenDots/pull/218#pullrequestreview-6516298202)** · I found that sending a message could silently save a recovered draft. The [author’s fix](https://github.com/CopilotKit/OpenDots/pull/218#issuecomment-8103841102) waits for the user to save or discard it.

## 🚀 Selected projects

### [Minesweeper AI](https://github.com/MUHAMMADUSAMA64874/minesweeper-ml) · Python & PyTorch

My hybrid solver won **389 of 1,000 expert games**. The rules-only solver won **196** on the same boards. It computes exact probabilities where feasible and uses a neural network to estimate risk on larger groups of cells.

[Benchmark CSV](https://github.com/MUHAMMADUSAMA64874/minesweeper-ml/blob/main/results/comparison_expert.csv) · [Solver](https://github.com/MUHAMMADUSAMA64874/minesweeper-ml/blob/main/agents/hybrid_agent.py) · [Evaluation code](https://github.com/MUHAMMADUSAMA64874/minesweeper-ml/blob/main/evaluate.py)

| Project | What it does |
| --- | --- |
| [Choreographer Studio](https://github.com/MUHAMMADUSAMA64874/choreographer-studio) | Turns movement from a video into a 3D routine in the browser. [Practise a step](https://choreographer-studio.pages.dev/) by looping it, slowing it down or mirroring it. |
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
  <img width="400" src="https://raw.githubusercontent.com/MUHAMMADUSAMA64874/MUHAMMADUSAMA64874/main/assets/github-stats.svg?v=4766d79b7f1c" alt="GitHub rank, commits, pull requests, code reviews, issues, stars and repositories contributed to">
  <img width="400" src="https://raw.githubusercontent.com/MUHAMMADUSAMA64874/MUHAMMADUSAMA64874/main/assets/github-streak.svg?v=e91e5e12c4b8" alt="Total GitHub contributions, current streak and longest streak">
</p>

<p align="center"><a href="https://github.com/MUHAMMADUSAMA64874#js-contribution-activity">Contribution history</a> · <a href="https://github.com/MUHAMMADUSAMA64874/MUHAMMADUSAMA64874/actions/workflows/snake.yml">Daily refresh</a></p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/github-snake-dark.svg?v=53257375277" />
  <source media="(prefers-color-scheme: light)" srcset="assets/github-snake.svg?v=53257375277" />
  <img alt="Snake eating my GitHub contributions" src="assets/github-snake.svg?v=53257375277" />
</picture>

---

<p align="center"><strong>Hiring a full-stack or AI engineer?</strong> <a href="https://www.linkedin.com/in/muhammad-usama-5996bb24b/">Connect on LinkedIn</a> · <a href="https://muhammadusama64874.vercel.app/">View my portfolio</a> · <a href="https://muhammadusama64874.vercel.app/Muhammad-Usama-CV.pdf">Download CV</a></p>
