# Nguyen Thanh Duy Tan

**AI Engineer** — *Hybrid RAG, Multi-Agent Systems, Computer Vision & MCP Tooling*

[![Portfolio](https://img.shields.io/badge/Portfolio-nguyentan234.vercel.app-0969DA?style=flat-square&logo=vercel&logoColor=white)](https://nguyentan234.vercel.app/)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-in%2Ftannguyen234-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/tannguyen234)
[![Email](https://img.shields.io/badge/Email-tanntd.2005%40gmail.com-EA4335?style=flat-square&logo=gmail&logoColor=white)](mailto:tanntd.2005@gmail.com)
[![Location](https://img.shields.io/badge/Ho_Chi_Minh_City-Vietnam-2EA043?style=flat-square)](#)

> [!NOTE]
> **Open to Opportunities:** Seeking **AI Engineer (Intern / Fresher)** roles in Ho Chi Minh City or Remote, and open to open-source collaborations on retrieval, evaluation, and MCP agent tooling.

---

## Featured Systems (6 Pinned Flagships)

### AI & Machine Learning Systems

<table width="100%">
  <tr>
    <td width="50%" valign="top">
      <h4><a href="https://github.com/TanNguyen234/VietLex-Tech-Spec">VietLex — Vietnamese Legal Hybrid RAG (V4)</a></h4>
      <p><sub>Evidence-grounded legal research and Q&amp;A engine built for Vietnamese statutory retrieval with strict citation verification and guardrails.</sub></p>
      <ul>
        <li><b>Hybrid Retrieval:</b> Dense <code>gemini-embedding-2</code> (1024d) + Sparse IDF on <code>Qdrant</code> V3 (<code>RRF + DBSF</code>) synced with <code>Supabase</code> RLS read-only.</li>
        <li><b>Web RAG &amp; Guardrails:</b> 2-tier <code>Tavily</code> retrieval prioritizing <code>.gov.vn</code>, <code>NeMo Guardrails</code> (enforce), <code>citation_clause_guard</code>, 6-provider NDJSON streaming, and <code>.docx</code> redlining.</li>
      </ul>
      <p><sub><i>Scope: V4 passes local suite, Golden-50, and 31 real queries; research support tool, not legal advice.</i></sub></p>
      <p><kbd>Python</kbd> <kbd>FastAPI</kbd> <kbd>Qdrant</kbd> <kbd>Supabase</kbd> <kbd>NeMo Guardrails</kbd></p>
    </td>
    <td width="50%" valign="top">
      <h4><a href="https://github.com/TanNguyen234/vaipe-medguard">VAIPE-MedGuard — Medication Safety Verification</a></h4>
      <p><sub>Deep metric learning computer-vision pipeline preventing wrong-drug intake and unauthorized substitution without LLM reliance.</sub></p>
      <ul>
        <li><b>Architecture:</b> <code>DINOv2 ViT-Base</code> (518&times;518) with <code>SubCenter ArcFace</code> and <code>Multi-Exemplar k-NN</code> gallery banks.</li>
        <li><b>Zero-Leakage &amp; Open-Set:</b> Group-aware split by Patient ID (<code>VAIPE_P_*</code>) and foreign pill interception across VAIPE Pill Crops (19,288 images), Prescriptions (1,173 docs), and ePillID.</li>
      </ul>
      <p><sub><i>Scope: Research verification engine; not clinical validation or medical advice.</i></sub></p>
      <p><kbd>PyTorch</kbd> <kbd>DINOv2</kbd> <kbd>ArcFace</kbd> <kbd>Metric Learning</kbd> <kbd>Computer Vision</kbd></p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h4><a href="https://github.com/TanNguyen234/meterread-vn">MeterRead-VN — Edge Water Meter OCR &amp; Field Ops</a></h4>
      <p><sub>End-to-end two-stage vision pipeline &amp; offline-first field app catching decimal-shift billing errors and meter anomalies before closing the pit.</sub></p>
      <ul>
        <li><b>Two-Stage Edge Vision:</b> Letterboxed <code>ResNet18-UNet</code> + 12-class decimal-aware <code>DualOrientCRNN</code> compressed to <b>19.7 MB Static QDQ INT8 ONNX</b> (<code>155 ms</code> median CPU, 1.73&times; faster than FP32).</li>
        <li><b>Ablation &amp; Closed Loop:</b> Orientation head boosted Dryad val Exact-Match <code>91.68% &rarr; 95.21%</code>; wrapped in <code>FastAPI</code> + Web Audit Console + <code>Flutter</code> offline queue with active-learning export (<code>17 pytest</code>, <code>6 flutter test</code>).</li>
      </ul>
      <p><kbd>PyTorch</kbd> <kbd>ONNX INT8</kbd> <kbd>FastAPI</kbd> <kbd>Flutter</kbd> <kbd>Computer Vision</kbd></p>
    </td>
    <td width="50%" valign="top">
      <h4><a href="https://github.com/TanNguyen234/CV-Review-System">CV-Review-System — Multi-Agent CV Evaluation</a></h4>
      <p><sub>Full-stack resume evaluation pipeline streaming real-time agent reasoning and structured rubric scores via Server-Sent Events (SSE).</sub></p>
      <ul>
        <li><b>Parallel LangGraph:</b> Orchestrates <code>pdf_processor</code>, <code>profiler</code>, <code>enrichment</code>, concurrent 3-phase assessors, <code>validator</code>, and <code>meta_evaluator</code>.</li>
        <li><b>Production Controls:</b> Hybrid <code>Gemini</code>/<code>Qwen</code> LLM factory, rate-limit + AI spam gate, <code>MongoDB</code> Base64 storage, and Dockerized Web UI.</li>
      </ul>
      <p><kbd>LangGraph</kbd> <kbd>FastAPI</kbd> <kbd>SSE</kbd> <kbd>MongoDB</kbd> <kbd>Docker</kbd></p>
    </td>
  </tr>
</table>

### MCP & Agent Automation Tooling

<table width="100%">
  <tr>
    <td width="50%" valign="top">
      <h4><a href="https://github.com/TanNguyen234/antigravity-browser-use">antigravity-browser-use — Real-Chrome CDP MCP</a></h4>
      <p><sub>Token-compacting MCP wrapper &amp; Antigravity plugin attaching directly to logged-in Google Chrome over CDP (<code>--grant existing-profile</code>).</sub></p>
      <ul>
        <li><b>Token &amp; Tool Compaction:</b> Filters <code>63 &rarr; 21</code> browser tools and compacts <code>semantic_v2</code> DOM snapshots to minimize agent context overhead.</li>
        <li><b>Guardrails &amp; Border:</b> Tab-scoped Win32 glass border on active tabs and 3-tier URL/domain <code>PreToolUse</code> safety gate.</li>
      </ul>
      <p><kbd>MCP</kbd> <kbd>Chrome CDP</kbd> <kbd>Node.js</kbd> <kbd>Cua Driver</kbd> <kbd>Win32 C#</kbd></p>
    </td>
    <td width="50%" valign="top">
      <h4><a href="https://github.com/TanNguyen234/antigravity-computer-use">antigravity-computer-use — Windows Desktop MCP</a></h4>
      <p><sub>Hardened Windows GUI automation plugin over <code>cua-driver</code> with background UIA control, QuickJS batching, and zero <code>.exe</code> binaries in Git.</sub></p>
      <ul>
        <li><b>3-Tier Safety Gate:</b> Recursively blocks sensitive apps and dangerous shortcuts (<code>Win+R</code>, <code>Alt+F4</code>) including inside QuickJS <code>run_script</code>.</li>
        <li><b>Auditable Overlay &amp; IME:</b> Auto-compiles C# Win32 border via <code>csc.exe</code>; built-in UWP, Electron, and UniKey IME input playbooks.</li>
      </ul>
      <p><kbd>MCP</kbd> <kbd>Windows UIA</kbd> <kbd>Node.js</kbd> <kbd>QuickJS</kbd> <kbd>C#</kbd></p>
    </td>
  </tr>
</table>

---

## Selected Additional Engineering Work

| Project | Domain | Engineering Summary | Stack |
| :--- | :--- | :--- | :--- |
| [**finevent-nlp-finance**](https://github.com/TanNguyen234/finevent-nlp-finance) | Financial NLP | SEC EDGAR Form 8-K event extraction &amp; guidance revision engine with exact character-span evidence &amp; SHA-256 provenance | `FastAPI`, `React 18`, `NLP` |
| [**End-to-End-Fraud-Detection-Pipeline**](https://github.com/TanNguyen234/End-to-End-Fraud-Detection-Pipeline) | Tabular ML / API | FastAPI single &amp; batch (`<=100`) fraud scoring service powered by XGBoost on the ULB dataset (284,807 transactions) | `XGBoost`, `FastAPI`, `Docker` |
| [**NEU-Surface-Defect-Detection**](https://github.com/TanNguyen234/NEU-Surface-Defect-Detection) | Industrial CV | CLI-first YOLOv11 steel surface defect pipeline on NEU-DET (VOC-to-YOLO conversion, EDA, training, inference) | `YOLOv11`, `OpenCV`, `Python` |
| [**LLMGateway**](https://github.com/TanNguyen234/LLMGateway) | LLM Infra | OMNIGATE multi-provider LLM proxy router with observability, tracing, and container orchestration | `LiteLLM`, `Langfuse`, `Prometheus` |
| [**VoxPersona**](https://github.com/TanNguyen234/VoxPersona) | Voice AI | Voice-first anime persona conversational pipeline with real-time speech synthesis and audio tooling | `Python`, `Speech`, `TTS` |
| [**smart-pill-box**](https://github.com/TanNguyen234/smart-pill-box) | IoT / Healthcare | Smart medication adherence ecosystem: FastAPI backend, Flutter mobile app, and interactive 3D web simulator | `FastAPI`, `Flutter`, `Dart` |

---

## Core Technical Stack

| Category | Technologies &amp; Frameworks |
| :--- | :--- |
| **AI / Deep Learning &amp; CV** | `PyTorch` · `DINOv2` · `ONNX Runtime` · `Ultralytics YOLOv11` · `XGBoost` · `Scikit-learn` · `OpenCV` |
| **LLM, RAG &amp; Multi-Agent** | `LangGraph` · `Qdrant` · `Gemini Embedding 2` · `BAAI/bge-m3` · `NeMo Guardrails` · `Tavily` · `LiteLLM` |
| **MCP &amp; Automation Tooling** | `Model Context Protocol (MCP)` · `Chrome DevTools Protocol` · `Windows UIA` · `Node.js` · `QuickJS` · `C# Win32` |
| **Backend, Data &amp; MLOps** | `Python` · `FastAPI` · `Docker` · `Supabase / PostgreSQL` · `MongoDB` · `SQLite FTS5` · `Langfuse` · `Prometheus` |

---

<details>
<summary><b>Architecture Snapshots: VietLex V4 Legal Hybrid RAG &amp; CV Multi-Agent Flow</b></summary>
<br/>

```mermaid
flowchart LR
    Q["User Query"] --> IG["NeMo Input Guardrail (enforce)"]
    IG --> GC{"GuardedAnswerCache"}
    GC -- "Hit" --> OUT["Verified Answer + Citations"]
    GC -- "Miss" --> V3["Gemini Embedding 2 + Qdrant V3 (RRF + DBSF) + Supabase RLS"]
    V3 --> WEB["2-Tier Tavily Web RAG (.gov.vn priority)"]
    WEB --> CG["Legal Effect Registry + Citation Clause Guard"]
    CG --> OUT
```

```mermaid
flowchart LR
    PDF["CV PDF"] --> P["pdf_processor -> profiler -> enrichment"]
    P --> E1["phase2_eval (Foundational)"]
    P --> E2["phase3_eval (Professional)"]
    P --> E3["phase4_eval (Project)"]
    E1 & E2 & E3 --> V["validator -> meta_evaluator -> SSE Stream"]
```

</details>

<details>
<summary><b>Academic Background</b></summary>
<br/>

* **B.S. in Information Technology &amp; Computer Science** — *Ho Chi Minh City University of Natural Resources and Environment (HCMUNRE)*
* **Academic Merit Scholarship Recipient** (*Học bổng Khuyến học*)
* **Selected Applied Work:** Headless academic document &amp; citation auditor, spatial flood-risk GIS modeling (`GDAL`, `Rasterio`, `PostGIS`), and Mathematics &amp; AI Academic Olympiad participation.

</details>

---

## GitHub Activity

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://github-stats-extended.vercel.app/api?username=TanNguyen234&show_icons=true&theme=tokyonight&hide_border=true&bg_color=0D1117&title_color=58A6FF&icon_color=58A6FF&text_color=C9D1D9" />
  <source media="(prefers-color-scheme: light)" srcset="https://github-stats-extended.vercel.app/api?username=TanNguyen234&show_icons=true&theme=default&hide_border=true&title_color=0969DA&icon_color=0969DA" />
  <img height="165" alt="GitHub Stats" src="https://github-stats-extended.vercel.app/api?username=TanNguyen234&show_icons=true&theme=tokyonight&hide_border=true&bg_color=0D1117&title_color=58A6FF&icon_color=58A6FF&text_color=C9D1D9" />
</picture>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://streak-stats.demolab.com?user=TanNguyen234&theme=tokyonight&hide_border=true&background=0D1117&ring=58A6FF&fire=58A6FF&currStreakLabel=58A6FF" />
  <source media="(prefers-color-scheme: light)" srcset="https://streak-stats.demolab.com?user=TanNguyen234&theme=default&hide_border=true" />
  <img height="165" alt="GitHub Streak" src="https://streak-stats.demolab.com?user=TanNguyen234&theme=tokyonight&hide_border=true&background=0D1117" />
</picture>

</div>
