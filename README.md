[![Muhammad Usama — Senior Full-Stack & AI Engineer](assets/profile.svg)](https://muhammadusama64874.github.io/Portfolio/)

**[Portfolio](https://muhammadusama64874.github.io/Portfolio/)** · **[LinkedIn](https://www.linkedin.com/in/muhammad-usama-5996bb24b/)** · **[Workflow library](https://muhammadusama64874.github.io/Portfolio/n8n-hub.html)**<br/>Karachi, Pakistan · Open to remote roles

I build web apps with **React, Laravel and WordPress** and use **Python** for APIs and machine learning. I’ve shipped **81+ workflows** with n8n and Make.

For [monthly reporting](https://muhammadusama64874.github.io/Portfolio/#project-n8n-workflow-hub), I kept the arithmetic in code. A local model running through Ollama prepares chart data from those figures. The workflow builds a Google Slides deck and logs delivery.

## Selected work

### [Minesweeper AI](https://github.com/MUHAMMADUSAMA64874/minesweeper-ml) · Python, PyTorch

On the same **1,000 expert boards**, my hybrid solver won **389 games**, up from **196** for the rules-only baseline. The solver uses logic to find safe moves, calculates exact mine probabilities when feasible, and falls back to a neural network for larger groups of cells.

[Solver](https://github.com/MUHAMMADUSAMA64874/minesweeper-ml/blob/main/agents/hybrid_agent.py) · [Evaluation code](https://github.com/MUHAMMADUSAMA64874/minesweeper-ml/blob/main/evaluate.py) · [Benchmark results](https://github.com/MUHAMMADUSAMA64874/minesweeper-ml/blob/main/results/comparison_expert.csv)

### [Document search](https://muhammadusama64874.github.io/Portfolio/n8n-hub.html#vector-database-b03d8a39) · n8n, Supabase

I built a 16-node retrieval-augmented generation (RAG) workflow for answering questions about PDFs. Gemini embeds the passages, Supabase retrieves the closest matches, and Claude drafts an answer using those passages.

### Course bookings · PHP, MySQL

I led a six-language migration from Joomla to WordPress and mapped **3,474 legacy URLs**. My plugin checks seats for the selected date. If the class is full, it offers a waitlist and alerts admissions when the fifth request arrives.

[Try the booking demo](https://muhammadusama64874.github.io/Portfolio/#project-chef-academy) · [Routing code](https://github.com/MUHAMMADUSAMA64874/Portfolio/blob/main/js/booking-example.js)

## More projects

- [QRlytics](https://muhammadusama64874.github.io/Portfolio/#project-qrlytics) — A Laravel and MySQL dashboard for changing where printed QR codes lead and tracking scans by campaign. Staging preview.
- [Interactive steel workshop](https://muhammadusama64874.github.io/Portfolio/#project-seercon) — A Three.js model with a moving crane and an exploded view. I rendered both views as images for devices without WebGL.
- [On-device ASL prototype](https://muhammadusama64874.github.io/Portfolio/#project-asl-gesture-interpreter) — An Android camera app that recognises individual hand shapes with MediaPipe and TensorFlow Lite.
- [Background removal API](https://github.com/MUHAMMADUSAMA64874/bg-removal-service/blob/main/app.py) — A Dockerised FastAPI service that reuses the inference session across image uploads.

## Open source

- [WAHA #2425](https://github.com/devlikeapro/waha/pull/2425) · **Merged** — I corrected the OpenAPI schema so clients can handle messages without `mediaUrl`.
- [Anti-slop #83](https://github.com/miqdadbadjuber/anti-slop/pull/83) and [#87](https://github.com/miqdadbadjuber/anti-slop/pull/87) — I wrote regression tests for failed skill updates and proposed fixes for CSS paths and screenshot masks across page states.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/github-snake-dark.svg?v=50992221714" />
  <source media="(prefers-color-scheme: light)" srcset="assets/github-snake.svg?v=50992221714" />
  <img alt="Snake eating my GitHub contributions" src="assets/github-snake.svg?v=50992221714" />
</picture>
