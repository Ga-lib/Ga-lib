<a href="https://my-portfolio-wakib.vercel.app">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img alt="Wakib Jahan Galib — AI Engineer: machine learning, LLM systems and full-stack" src="assets/banner-light.svg" width="100%">
  </picture>
</a>

<p align="center">
  <a href="https://my-portfolio-wakib.vercel.app"><img src="https://img.shields.io/badge/Portfolio-0f172a?style=for-the-badge&logo=vercel&logoColor=white" alt="Portfolio"></a>
  <a href="https://www.linkedin.com/in/wakib-jahan-galib-2263721b0"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"></a>
  <a href="https://my-portfolio-wakib.vercel.app/WakibJahanGalib_CV.pdf"><img src="https://img.shields.io/badge/Résumé-0891b2?style=for-the-badge&logo=readdotcv&logoColor=white" alt="Résumé"></a>
  <a href="https://stackoverflow.com/users/16361323/wakib-jahan-galib"><img src="https://img.shields.io/badge/Stack_Overflow-F58025?style=for-the-badge&logo=stackoverflow&logoColor=white" alt="Stack Overflow"></a>
  <a href="https://x.com/GalibJahan"><img src="https://img.shields.io/badge/X-000000?style=for-the-badge&logo=x&logoColor=white" alt="X"></a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/status-open_to_AI%2FML%2C_Java_%26_full--stack_roles-22c55e?style=flat-square" alt="Open to AI/ML, Java and full-stack roles">
  <img src="https://komarev.com/ghpvc/?username=Ga-lib&style=flat-square&color=7c3aed&label=profile+views" alt="Profile views">
</p>

## About

I turn ML research into software people can use: LLM agents with real guard-rails, RAG pipelines that run on free infrastructure, and deep-learning models wrapped in web and mobile apps.

|  |  |
|---|---|
| 🎓 **Education** | B.Sc. Computer Science, **North South University** ('26). Thesis: XLM-RoBERTa for Bengali hate-speech detection, **89.41% F1** |
| 💼 **Experience** | Freelance ML engineer & developer since 2023: ML models, data pipelines and full-stack apps for clients in Bangladesh and abroad |
| 🔭 **Building now** | Production RAG, long-horizon agents and self-hosted LLM serving, each measured on a labelled evaluation in CI |
| 🧠 **Interests** | LLM evaluation, RAG, time-series forecasting, computer vision, speech & audio ML |

## AI engineering portfolio: retrieval → agent → serving

Three connected systems on one domain, the Bangladesh Labour Act. The agent uses the RAG system as its search tool, and the serving project measures what it takes to host the model behind both. Every number below comes from evaluation runs committed in the repos.

<table>
<tr>
<td width="33%" valign="top">

### [⚖️ bd-labour-law-rag](https://github.com/Ga-lib/bd-labour-law-rag) · [▶ live demo](https://my-portfolio-wakib.vercel.app/demo/bd-labour-law-rag)
Cited answers from a 144-page Act: structure-aware chunking, hybrid BM25 + dense retrieval with RRF and reranking, citations validated in code.

**0.955** answer correctness · **0.977** faithfulness · MRR **0.76 → 0.92** from chunking · **6/6** out-of-scope questions refused

`Qdrant` `fastembed` `Groq` `FastAPI` `RAGAS-style eval`

</td>
<td width="33%" valign="top">

### [🕵️ labour-compliance-auditor](https://github.com/Ga-lib/labour-compliance-auditor)
Audits HR policies with a planner and parallel sub-agents. Grounded citations, prompt-injection and PII guardrails, SQLite checkpoints, OpenTelemetry tracing.

**27/27** verdicts · **14/14** violations, 0 false alarms · **0** PII reached the LLM · injection resisted

`Hand-written agent loop` `OpenTelemetry` `Pydantic` `pytest`

</td>
<td width="33%" valign="top">

### [🚀 open-llm-serving](https://github.com/Ga-lib/open-llm-serving)
Serving an open-weight model with vLLM and measuring it: a load-testing harness for TTFT, inter-token latency, throughput and goodput, with Prometheus + Grafana.

Found the capacity knee at **4 users** · prefix caching: TTFT **2.7× faster**, p99 ITL **2.1 s → 0.16 s** · on 2× T4: AWQ **2.2×** faster decoding, tensor parallel **1.9×** peak throughput

`vLLM` `Prometheus` `Grafana` `Docker Compose`

</td>
</tr>
</table>

## Backend & systems: Java and C++

<table>
<tr>
<td width="50%" valign="top">

### [📡 FleetPulse](https://github.com/Ga-lib/fleetpulse)
Multi-tenant device health and incident platform. Heartbeats and fault codes open incidents that escalate up an on-call ladder; each company sees only its own data.

`Java 17` `Quarkus` `PostgreSQL` `Flyway` `JUnit 5` · [**Live demo →**](https://my-portfolio-wakib.vercel.app/demo/fleetpulse)

</td>
<td width="50%" valign="top">

### [🛡️ RiskLens](https://github.com/Ga-lib/risklens)
Real-time transaction risk scoring: business rules plus an ML model return APPROVE / REVIEW / BLOCK with reasons in about 1 ms, with an analyst queue and append-only audit log.

`Java 17` `Quarkus` `PostgreSQL` `Idempotency` `JUnit 5` · [**Live demo →**](https://my-portfolio-wakib.vercel.app/demo/risklens)

</td>
</tr>
<tr>
<td width="50%" valign="top">

### [🎓 EnrollHub](https://github.com/Ga-lib/enrollhub)
Course enrollment REST API and web app: seat limits, waitlists, prerequisites and timetable clashes, secured with Spring Security and JWT.

`Spring Boot 3` `Spring Security` `JPA` `PostgreSQL` · [**Live demo →**](https://my-portfolio-wakib.vercel.app/demo/enrollhub)

</td>
<td width="50%" valign="top">

### [🗄️ ShardKV-CPP](https://github.com/Ga-lib/ShardKV-CPP)
Distributed key-value store in C++20: write-ahead log, Raft replication, sharding, mTLS, and a benchmark with p50/p95/p99 latency.

`C++20` `Raft` `CMake` `Prometheus metrics`

</td>
</tr>
</table>

Also: [**ArenaDesk**](https://github.com/Ga-lib/arenadesk), a Java Swing + MySQL desktop app for sports-venue bookings with 31 JUnit tests ([download](https://github.com/Ga-lib/arenadesk/releases/latest)).

## Flagship projects

<table>
<tr>
<td colspan="2" valign="top">

### [🧾 Invoice Check](https://github.com/Ga-lib/invoice-checker)
Compares a supplier bill with the purchase order and the delivery note, and sends doubtful bills to a person. The AI only reads the papers; fixed rules make every decision. On 100 made-up test bills: **55/55** planted mistakes caught, **0** clean bills stopped, measured in CI.

`Python` `FastAPI` `PostgreSQL` `React` `Gemini` `Docker` · [**Live demo →**](https://my-portfolio-wakib.vercel.app/demo/invoice-check)

</td>
</tr>
<tr>
<td colspan="2" valign="top">

### [🚦 Switchyard](https://github.com/Ga-lib/switchyard-llm-gateway)
One address for every LLM call. If a provider fails, the next one answers, and each team stays inside its rate limit and budget. With fake providers and **30%** of the first one's calls failing, success went from **68%** to **100%**.

`Python` `FastAPI` `Redis` `OpenTelemetry` `Grafana` · [**Break a provider →**](https://my-portfolio-wakib.vercel.app/demo/switchyard)

</td>
</tr>
<tr>
<td colspan="2" valign="top">

### [🔎 Footnote](https://github.com/Ga-lib/rag-rerank-eval)
RAG with hybrid search, reranking and a source for every sentence. Five ways of searching were measured on **42** questions. The usual cross-encoder made results worse; the chosen reranker puts the right passage first **71%** of the time, up from **45%** without reranking.

`TypeScript` `Embeddings` `Reranking` `Cloudflare Workers` `Workers AI` · [**Try the demo →**](https://footnote.xahangalib19.workers.dev)

</td>
</tr>
<tr>
<td colspan="2" valign="top">

### [⚖️ Quorum](https://github.com/Ga-lib/langgraph-agent-team)
A LangGraph agent team you can break: one plans, three research in parallel, one judges. Pick one of **8** failures, from a lost agent to a server crash, and watch it retry, switch model or continue from a checkpoint. If too much is lost, it stops instead of guessing.

`LangGraph` `TypeScript` `Durable Objects` `Workers AI` · [**Try the demo →**](https://quorum.xahangalib19.workers.dev)

</td>
</tr>
<tr>
<td colspan="2" valign="top">

### [🧭 Wayfinder](https://github.com/Ga-lib/goal-browser-agent)
A browser agent that works on real web pages until the goal is met. It must quote the page to finish, and a second model checks the result. **4/4** test goals met in 2 to 4 steps.

`TypeScript` `Puppeteer` `Browser Run` `Workers AI` · [**Try the demo →**](https://wayfinder.xahangalib19.workers.dev)

</td>
</tr>
<tr>
<td colspan="2" valign="top">

### [🗣️ Afterword](https://github.com/Ga-lib/ai-meeting-workspace)
AI meeting workspace: turns a recording or transcript into decisions and owned tasks, each linked to the line where it was said, and answers questions with sources. Anything the transcript does not support is dropped. On 8 hand-labelled meetings: **14/15** tasks found, **0** invented, **9/9** questions answered with the right source, **5/5** unanswerable questions refused.

`TypeScript` `React` `Hono` `Cloudflare Workers` `D1` `Workers AI` `Playwright` · [**Try the demo →**](https://afterword.xahangalib19.workers.dev)

</td>
</tr>
<tr>
<td colspan="2" valign="top">

### [📮 Dakbox](https://github.com/Ga-lib/dakbox)
A complete SaaS product: an inbox for website forms, with teams, subscriptions, usage limits, invoices, phone notifications, a public API and an admin dashboard. Messages over the monthly limit are held, not lost. Tested on PostgreSQL and in a real browser in CI; payments run in test mode.

`Next.js` `TypeScript` `PostgreSQL` `Drizzle` `Playwright` · [**Try the demo →**](https://my-portfolio-wakib.vercel.app/demo/dakbox)

</td>
</tr>
<tr>
<td colspan="2" valign="top">

### [🪑 Boithok](https://github.com/Ga-lib/realtime-collab-workspace)
A real-time workspace, like a small Notion and Trello in one. People edit pages and move cards together, and offline edits merge when they reconnect. Comments, notifications and four roles enforced on the server. Tested with two real browsers in one workspace.

`TypeScript` `React` `Yjs` `WebSocket` `Cloudflare Workers` `Durable Objects` · [**Try the demo →**](https://boithok.xahangalib19.workers.dev)

</td>
</tr>
<tr>
<td width="50%" valign="top">

### [🤖 Multi-Agent AI Software Engineer](https://github.com/Ga-lib/ai-software-engineer)
Six specialised agents (planner, researcher, coder, reviewer, tester, documenter) turn one sentence into tested, documented code.

`LangGraph` `Python` `Groq` `Docker` · [**Live demo →**](https://my-portfolio-wakib.vercel.app/demo/ai-software-engineer)

</td>
<td width="50%" valign="top">

### [📝 Job Application Copilot](https://github.com/Ga-lib/job-application-copilot)
Scores a CV against a job, suggests fixes and writes a cover letter. Pydantic-validated output, honesty checks, an LLM-judge eval suite and CI.

`Python` `Pydantic` `Streamlit` `GitHub Actions` · [**Live demo →**](https://job-application-copilot-sf86ffmrusr7uusoctmbn2.streamlit.app/)

</td>
</tr>
<tr>
<td width="50%" valign="top">

### [📚 DocuMind RAG](https://github.com/Ga-lib/Documind-RAG)
Production-style document Q&A: chunking, embeddings, vector search and grounded answers, fully containerised on free tiers.

`FastAPI` `pgvector` `PostgreSQL` `FastEmbed` `Docker` · [**Live demo →**](https://my-portfolio-wakib.vercel.app/demo/documind-rag)

</td>
<td width="50%" valign="top">

### [📄 CVGenius](https://github.com/Ga-lib/CV_Checking_Platform)
AI résumé checker: parses CVs, scores them and finds the skills missing for a target role. Ranks many CVs at once for recruiters.

`React` `Express` `Groq` · [**Live demo →**](https://my-portfolio-wakib.vercel.app/demo/cv-genius)

</td>
</tr>
<tr>
<td width="50%" valign="top">

### [🛠️ CodePilot](https://github.com/Ga-lib/mini-code-agent)
Coding agent for GitHub repositories. It reads the code or a GitHub issue, proposes edits as a diff, and opens a pull request only after a person approves.

`Python` `FastAPI` `Gemini` `GitHub API` `Docker` · [**Try the demo →**](https://my-portfolio-wakib.vercel.app/demo/codepilot)

</td>
<td width="50%" valign="top">

### [🎙️ VoiceForge](https://github.com/Ga-lib/pipecat-voice-agent)
Voice assistant in the browser. It answers in real time, and you can interrupt it while it speaks.

`Python` `Pipecat` `Gemini Live` `WebSocket` `FastAPI` · [**Try the demo →**](https://my-portfolio-wakib.vercel.app/demo/voiceforge)

</td>
</tr>
<tr>
<td width="50%" valign="top">

### [🖼️ PhotoMind](https://github.com/Ga-lib/photo-semantic-search)
Private photo library you search by describing the picture. No tags or file names needed.

`JavaScript` `Cloudflare Workers` `Workers AI` `Vectorize` · [**Try the demo →**](https://photomind-api.xahangalib19.workers.dev)

</td>
<td width="50%" valign="top">

### [🔌 Tapwire](https://github.com/Ga-lib/tapwire)
Webhook inbox, API tester and uptime monitor for developers. Shows webhooks live, checks signatures, and replays or forwards them with retries.

`TypeScript` `Hono` `React` `Cloudflare Workers` `Durable Objects` · [**Try it →**](https://tapwire.pages.dev)

</td>
</tr>
</table>

<details>
<summary><b>More projects</b> — full-stack, mobile and tooling</summary>
<br>

| Project | What it is | Stack |
|---|---|---|
| [SeatLock](https://github.com/Ga-lib/seatlock) · [demo](https://my-portfolio-wakib.vercel.app/demo/seatlock) | Event booking with 5-minute seat holds and live updates: 100 users ask for one seat, exactly 1 gets it | React, Express, MongoDB, Socket.io |
| [NearNest](https://github.com/Ga-lib/nearnest) · [demo](https://my-portfolio-wakib.vercel.app/demo/nearnest) | Rental search on a map of Dhaka that hides the exact address | React, Leaflet, Express, MongoDB |
| [SQL MCP Server](https://github.com/Ga-lib/sql-mcp-server) | Lets an AI assistant read a SQLite or Postgres database without being able to change it | Python, MCP, PostgreSQL |
| [AI SEO Assistant](https://github.com/Ga-lib/ai-seo-assistant) · [demo](https://ai-seo-assistant.xahangalib19.workers.dev) | Page audit done by code, keywords and titles suggested by AI | TypeScript, Cloudflare Workers |
| [mini-gpt](https://github.com/Ga-lib/mini-gpt) · [demo](https://ga-lib.github.io/mini-gpt/) | Small GPT built from scratch that writes Bengali in the browser | PyTorch, JavaScript |
| [SupportPilot](https://github.com/Ga-lib/ai-customer-support-agent) · [demo](https://supportpilot-agent.cloud.run) | Customer support agent: cited answers, refunds that wait for human approval, handoff to a person | React, TypeScript, Node.js, WebSocket |
| [Adda](https://github.com/Ga-lib/adda-ai) · [demo](https://my-portfolio-wakib.vercel.app/demo/adda) | Bangla and English assistant that answers from your own files with page citations | FastAPI, React, TypeScript |
| [Dooms Spell](https://github.com/Ga-lib/dooms-spell) | Design skill for AI assistants: web, UI, posters, logos and branding | Agent skill |
| [UX QA Autopilot](https://github.com/Ga-lib/ux-qa-autopilot) | Autonomous usability, accessibility and bug-testing skill for Claude Code | Python, Playwright |
| [Smart Restaurant System](https://github.com/Ga-lib/restaurant-ordering-system) · [demo](https://my-portfolio-wakib.vercel.app/demo/restaurant-ordering) | Ordering platform with 5 roles, live order tracking and AI business reports | React, Django REST, Firebase, Gemini |
| Visa Portal · [demo](https://visa-portal-zeta.vercel.app) · *client project, private code* | Student visa applications: document checklist, PDF uploads, admin review with audit log, row-level security | Next.js, Supabase, PostgreSQL |
| [Oporajito](https://github.com/Ga-lib/oporajito) | Hyperlocal skill-sharing app for Bangladesh with OTP login and real-time chat | React, FastAPI, MongoDB, WebSockets |
| [The Unremembered](https://github.com/Ga-lib/the-unremembered) · [play](https://ga-lib.github.io/the-unremembered/) | Mystery game in pencil where you type what to do: 5 chapters, 6 endings, works offline | TypeScript, React, Vitest |
| [The Null Test](https://github.com/Ga-lib/the-null-test) · [play](https://ga-lib.github.io/the-null-test/) | Mystery game where the room changes when you stop watching: 5 chapters, branching endings | JavaScript, Phaser 3, Playwright |
| [KanaMind](https://github.com/Ga-lib/kana-mind) · [demo](https://kana-mind.vercel.app) | Learn Japanese kana and kanji with mnemonics, audio and spaced repetition | React, TypeScript, Vite |
| [Bengali Accent Classification](https://github.com/Ga-lib/CSE499-Senior-Design-Project) | Senior design: 39 district accents from speech, 85% accuracy; Flutter app front end (model not yet connected) | Python, Librosa, Flutter |
| [Multi-Cloud Storage Bot](https://github.com/Ga-lib/Storage-System-Telegram-Bot) | Pools Google Drive and Dropbox accounts behind a Telegram bot and CLI | Python, OAuth 2.0, async |
| [AI Data Analyst](https://github.com/Ga-lib/ai-data-analyst-platform) · [demo](https://my-portfolio-wakib.vercel.app/demo/ai-data-analyst) | Upload a CSV and six agents clean, chart and explain it, with a PDF report | FastAPI, LangGraph, React |
| [BizPilot AI](https://github.com/Ga-lib/BizPilot-AI) · [demo](https://my-portfolio-wakib.vercel.app/demo/bizpilot) | Business dashboard from CSV data with evidence-first AI answers | Next.js, FastAPI, PostgreSQL |
| [Hybrid Search RAG](https://github.com/Ga-lib/hybrid-search-rag-internal-docs) | BM25 + vector search with rank fusion over internal docs, offline demo mode | Python |
| [TravelNest](https://github.com/Ga-lib/TravelNest-flutter-app-travel-planner) | Flutter travel planner: accounts, search, saved places, settings, tested in CI | Flutter, Dart |
| [Windows Web Server](https://github.com/Ga-lib/Windows-Web-Server-Project) | Minimal HTTP server in C on the Winsock API | C |

</details>

## ML results

Numbers are taken from the saved outputs in each repo's notebook.

| Project | Approach | Result |
|---|---|---|
| [Bengali Hate Speech Detection](https://github.com/Ga-lib/Hate-Speech-Detection) · *thesis* | Fine-tuned XLM-RoBERTa, class-weighted loss | **89.33% acc · 89.41% F1** |
| [Network Intrusion Detection](https://github.com/Ga-lib/web-attack-detection-ml) | Multi-output Random Forest, 1.52M samples, 7 attack types | **99.28% acc** |
| [Deshi Food Classification](https://github.com/Ga-lib/Deshi-Food-Classification-CNN) | ConvNeXt-Tiny fine-tuned end to end with augmentation | **97.95% test acc** |
| [Seismic Magnitude Transformer](https://github.com/Ga-lib/Earthquake-Forecasting-Transformer) | Transformer built from scratch in PyTorch | **MAE 0.31 · RMSE 0.41** |
| [Seismic TCN Forecaster](https://github.com/Ga-lib/earthquake-magnitude-tcn-prediction) | Dilated causal temporal convolutions | MAE 0.85 · RMSE 0.94 *(training data)* |
| [Tesla Stock Forecasting](https://github.com/Ga-lib/tesla-stock-price-forecasting) | ARIMA vs LSTM, rolling one-step forecasts | **ARIMA won:** RMSE 7.14 vs 10.28 |

## Toolbox

| | |
|---|---|
| **Languages** | ![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white) ![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black) ![Dart](https://img.shields.io/badge/Dart-0175C2?style=flat-square&logo=dart&logoColor=white) ![C](https://img.shields.io/badge/C-A8B9CC?style=flat-square&logo=c&logoColor=black) ![SQL](https://img.shields.io/badge/SQL-4479A1?style=flat-square&logo=mysql&logoColor=white) |
| **LLMs & agents** | ![LangGraph](https://img.shields.io/badge/LangGraph-1C3C3C?style=flat-square&logo=langchain&logoColor=white) ![Groq](https://img.shields.io/badge/Groq-F55036?style=flat-square) ![Gemini](https://img.shields.io/badge/Gemini-8E75B2?style=flat-square&logo=googlegemini&logoColor=white) ![Pydantic](https://img.shields.io/badge/Pydantic-E92063?style=flat-square&logo=pydantic&logoColor=white) ![ChromaDB](https://img.shields.io/badge/ChromaDB-FF6446?style=flat-square) ![Qdrant](https://img.shields.io/badge/Qdrant-DC244C?style=flat-square) ![vLLM](https://img.shields.io/badge/vLLM-30A2FF?style=flat-square) ![Ollama](https://img.shields.io/badge/Ollama-000000?style=flat-square&logo=ollama&logoColor=white) |
| **ML & data** | ![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white) ![TensorFlow](https://img.shields.io/badge/TensorFlow-FF6F00?style=flat-square&logo=tensorflow&logoColor=white) ![Hugging Face](https://img.shields.io/badge/Hugging_Face-FFD21E?style=flat-square&logo=huggingface&logoColor=black) ![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white) ![XGBoost](https://img.shields.io/badge/XGBoost-189FDD?style=flat-square) ![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white) ![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=flat-square&logo=jupyter&logoColor=white) |
| **Backend** | ![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white) ![Django](https://img.shields.io/badge/Django-092E20?style=flat-square&logo=django&logoColor=white) ![Flask](https://img.shields.io/badge/Flask-000000?style=flat-square&logo=flask&logoColor=white) ![Node.js](https://img.shields.io/badge/Node.js-339933?style=flat-square&logo=nodedotjs&logoColor=white) ![MongoDB](https://img.shields.io/badge/MongoDB-47A248?style=flat-square&logo=mongodb&logoColor=white) ![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=flat-square&logo=mysql&logoColor=white) ![Firebase](https://img.shields.io/badge/Firebase-DD2C00?style=flat-square&logo=firebase&logoColor=white) |
| **Frontend & mobile** | ![React](https://img.shields.io/badge/React-20232A?style=flat-square&logo=react&logoColor=61DAFB) ![Next.js](https://img.shields.io/badge/Next.js-000000?style=flat-square&logo=nextdotjs&logoColor=white) ![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-06B6D4?style=flat-square&logo=tailwindcss&logoColor=white) ![Flutter](https://img.shields.io/badge/Flutter-02569B?style=flat-square&logo=flutter&logoColor=white) ![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white) |
| **Ship & operate** | ![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white) ![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white) ![OpenTelemetry](https://img.shields.io/badge/OpenTelemetry-000000?style=flat-square&logo=opentelemetry&logoColor=white) ![Prometheus](https://img.shields.io/badge/Prometheus-E6522C?style=flat-square&logo=prometheus&logoColor=white) ![Grafana](https://img.shields.io/badge/Grafana-F46800?style=flat-square&logo=grafana&logoColor=white) ![Playwright](https://img.shields.io/badge/Playwright-2EAD33?style=flat-square&logo=playwright&logoColor=white) ![Vercel](https://img.shields.io/badge/Vercel-000000?style=flat-square&logo=vercel&logoColor=white) ![Render](https://img.shields.io/badge/Render-46E3B7?style=flat-square&logo=render&logoColor=black) ![AWS](https://img.shields.io/badge/AWS-232F3E?style=flat-square&logo=amazonwebservices&logoColor=white) ![Google Cloud](https://img.shields.io/badge/Google_Cloud-4285F4?style=flat-square&logo=googlecloud&logoColor=white) |

## GitHub activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stats-dark.svg">
  <img alt="GitHub stats: contributions, streaks, repos and top languages" src="assets/stats-light.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Ga-lib/Ga-lib/output/snake-dark.svg">
  <img alt="Contribution graph being eaten by a snake" src="https://raw.githubusercontent.com/Ga-lib/Ga-lib/output/snake-light.svg" width="100%">
</picture>

<sub>Cards are generated daily by a GitHub Action in this repo ([`scripts/`](scripts)), so they never depend on a third-party stats server.</sub>

## Certifications

<p>
  <a href="https://www.coursera.org/account/accomplishments/verify/T29TE8HTXH9G"><img src="https://img.shields.io/badge/AWS-Building_Modern_Python_Apps_on_AWS-232F3E?style=flat-square&logo=amazonwebservices&logoColor=white" alt="Building Modern Python Applications on AWS"></a>
  <a href="https://www.credly.com/badges/d818c6f1-23ed-4df7-81aa-76ef6d5e554d"><img src="https://img.shields.io/badge/IBM-Python_for_Data_Science-054ADA?style=flat-square&logo=ibm&logoColor=white" alt="IBM Python for Data Science"></a>
  <a href="https://www.coursera.org/account/accomplishments/verify/U2N8AUNJNPP5"><img src="https://img.shields.io/badge/Coursera-Intro_to_Machine_Learning-0056D2?style=flat-square&logo=coursera&logoColor=white" alt="Introduction to Machine Learning"></a>
  <a href="https://www.credly.com/badges/4c82ae44-6aee-4487-9e49-0786b0ed4ed6"><img src="https://img.shields.io/badge/Cisco-Intro_to_Cybersecurity-1BA0D7?style=flat-square&logo=cisco&logoColor=white" alt="Cisco Introduction to Cybersecurity"></a>
</p>

---

<p align="center">
  Open to <b>AI/ML engineering</b> and <b>full-stack</b> roles and collaborations.<br>
  The fastest way to reach me is <a href="https://www.linkedin.com/in/wakib-jahan-galib-2263721b0">LinkedIn</a>.
</p>
