<div align="center">

  <!-- Custom Dark/Light Adaptive Editorial SVG Hero Banner -->
  <a href="https://github.com/khoidesu">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg" />
      <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg" />
      <img alt="Anh Khôi (@khoidesu) - Deep Learning Research, Multimodal AI &amp; Systems Builder" src="./assets/hero-dark.svg" width="100%" />
    </picture>
  </a>

  <br />

  <!-- High-Signal Identity & Academic Links -->
  <p>
    <a href="https://khoidesu.github.io"><img src="https://img.shields.io/badge/Homepage-khoidesu.github.io-0f172a?style=flat-square&logo=githubpages&logoColor=38bdf8" alt="Personal Website" /></a>
    <a href="https://en.uit.edu.vn"><img src="https://img.shields.io/badge/University-UIT_·_VNU--HCM-0f172a?style=flat-square&logo=academia&logoColor=818cf8" alt="UIT - VNU-HCM" /></a>
    <a href="https://github.com/khoidesu?tab=repositories"><img src="https://img.shields.io/badge/GitHub-@khoidesu-0f172a?style=flat-square&logo=github&logoColor=f0f6fc" alt="GitHub Repositories" /></a>
    <a href="mailto:anhkhoi11077@gmail.com"><img src="https://img.shields.io/badge/Email-anhkhoi11077%40gmail.com-0f172a?style=flat-square&logo=minutemailer&logoColor=34d399" alt="Email" /></a>
  </p>

  <!-- Editorial Monospace Navigation -->
  <p>
    <samp>
      <a href="#-about">01. About</a>
      &nbsp;·&nbsp;
      <a href="#-featured-research--systems">02. Featured Projects</a>
      &nbsp;·&nbsp;
      <a href="#-research-lab--study-vault">03. Learning Lab</a>
      &nbsp;·&nbsp;
      <a href="#-polymath-technical-matrix">04. Tech Matrix</a>
      &nbsp;·&nbsp;
      <a href="#-github-telemetry">05. Telemetry</a>
    </samp>
  </p>

</div>

---

## 🧭 About

Hi guys, My name's **Anh Khôi** (`@khoidesu`), a Computer Science undergraduate at **UIT - VNU-HCM** (*University of Information Technology*) focused primarily on **Deep Learning, Computer Vision, and Multimodal AI Systems**. Coming from a high-school **Vietnam Olympiad in Informatics (`VOI`)** background in `C++`, I love bridging mathematical foundations and real-world software - from writing CNN backpropagation in raw `NumPy` without autograd and benchmarking multi-seed vision architectures for in-browser `ONNX` inference, to engineering sandboxed execution servers and multi-actor full-stack platforms.

```python
from dataclasses import dataclass

@dataclass(frozen=True)
class AnhKhoi:
    education: str = "B.S. in Computer Science · UIT – VNU-HCM"
    primary_gravity: tuple[str, ...] = (
        "Deep Learning & Computer Vision (CNN Ablations, White-Box Backprop, Edge ONNX)",
        "Multimodal OCR & LLM-Assisted Pipelines (Vision Transformers, Gemini, Applied ML)",
    )
    engineering_breadth: tuple[str, ...] = (
        "Event-Driven & Multi-Actor Web Systems (FastAPI, React/TS, PostgreSQL 16, Docker)",
        "Database Isolation & Code Sandboxing (MS SQL Server 2022, Judge0, Node.js)",
        "Competitive Programming & Stress-Testing Tooling (C++ · VOI Training)",
    )
    principle: str = "Implement the gradients from scratch. Benchmark across seeds. Ship usable systems."
```

<table>
  <tr>
    <td width="33%" valign="top">
      <samp><b>01 / WHITE-BOX DEEP LEARNING</b></samp><br /><br />
      <sub>Verify mechanics from the ground up - code forward &amp; backward passes in pure NumPy tested against PyTorch, and run multi-seed controlled ablations (e.g., <code>ResNet-18</code> vs. skip-free <code>Plain-18</code>).</sub>
    </td>
    <td width="33%" valign="top">
      <samp><b>02 / MODEL-TO-INTERFACE LOOP</b></samp><br /><br />
      <sub>Models shouldn't stay trapped in notebooks. Export checkpoints to <code>ONNX Runtime Web</code> for zero-server browser inference, or chain <code>TrOCR</code> + <code>Gemini</code> into live sandboxed IDEs.</sub>
    </td>
    <td width="33%" valign="top">
      <samp><b>03 / SYSTEMS &amp; ALGO RIGOR</b></samp><br /><br />
      <sub>Shaped by Olympiad <code>C++</code> training - build multi-user platforms with per-tenant database sandboxing, transactional PostgreSQL outbox workers, and deterministic auto-grading.</sub>
    </td>
  </tr>
</table>

---

## ✦ Featured Research & Systems

<table>
  <tr>
    <td colspan="2" valign="top">
      <samp><sub>◈ 01 · DEEP LEARNING ABLATION STUDY &amp; ZERO-SERVER EDGE INFERENCE</sub></samp>
      <h3><a href="https://github.com/khoidesu/ImgDictGPT">ImgDictGPT</a> - Multi-Architecture CNN Benchmark &amp; Browser ONNX Playground</h3>
      <p>Trained <b>5 CNN architectures from scratch</b> on CIFAR-10 across 3 random seeds (<code>SGD + Nesterov + OneCycleLR</code> on Tesla T4) to study residual gradient flow vs. parameter efficiency - led by <b>ResNet-18 (<code>93.37% ± 0.08</code> acc, <code>0.9337</code> Macro-F1)</b> alongside a skip-free <b>Plain-18</b> vanishing-gradient baseline, <b>EfficientNet-B0</b>, <b>MobileNetV1</b>, and a <b>0.15M-param Custom CNN</b>. Exported all checkpoints to <b>ONNX Runtime Web</b> inside a ChatGPT-style interface featuring 100% client-side inference, prediction entropy, top-1/top-2 margins, and 5-model consensus F1 heatmaps.</p>
      <p>
        <a href="https://github.com/khoidesu/ImgDictGPT"><img src="https://img.shields.io/github/stars/khoidesu/ImgDictGPT?style=flat-square&logo=github&color=161b22" alt="stars" /></a>
        <img src="https://img.shields.io/badge/Inference-ONNX_Runtime_Web_(Zero--Server)-0284c7?style=flat-square" alt="ONNX Runtime Web" />
        <img src="https://img.shields.io/badge/ResNet--18-93.37%25_CIFAR--10-059669?style=flat-square" alt="Accuracy" />
      </p>
      <p><kbd>PyTorch</kbd> <kbd>ONNX Runtime Web</kbd> <kbd>ResNet / EfficientNet / MobileNet</kbd> <kbd>JavaScript</kbd> <kbd>Jupyter</kbd></p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <samp><sub>◇ 02 · MULTIMODAL OCR, LLM REPAIR &amp; SANDBOX</sub></samp>
      <h3><a href="https://github.com/khoidesu/Handwritten-IDE">Handwritten-IDE</a></h3>
      <p>Real-time handwritten Python code editor: segments freehand canvas strokes with <b>OpenCV</b>, runs line-level recognition via <b>PyTorch &amp; Microsoft TrOCR</b>, repairs OCR syntax mistakes with <b>Google Gemini</b>, and executes code inside an isolated Dockerized <b>Judge0</b> cluster.</p>
      <p>
        <a href="https://github.com/khoidesu/Handwritten-IDE"><img src="https://img.shields.io/github/stars/khoidesu/Handwritten-IDE?style=flat-square&logo=github&color=161b22" alt="stars" /></a>
        <img src="https://img.shields.io/badge/Pipeline-TrOCR_+_Gemini_+_Judge0-4f46e5?style=flat-square" alt="Pipeline" />
      </p>
      <p><kbd>PyTorch</kbd> <kbd>Hugging Face TrOCR</kbd> <kbd>OpenCV</kbd> <kbd>Gemini API</kbd> <kbd>Flask</kbd> <kbd>Docker</kbd></p>
    </td>
    <td width="50%" valign="top">
      <samp><sub>⚡ 03 · APPLIED AI &amp; MULTI-ACTOR CONTROL TOWER</sub></samp>
      <h3><a href="https://github.com/khoidesu/PIVOT">PIVOT (LOGECTION)</a></h3>
      <p>3-party logistics decision &amp; Control Tower prototype built for <i>AI for Business Innovation</i>. Combines <b>scikit-learn / NumPy</b> ETA modeling, hard-gate slot reservation, <b>FastAPI + PostgreSQL 16</b> transactional outbox workers, and a resizable multi-window workspace simulating up to 8 concurrent actors.</p>
      <p>
        <a href="https://github.com/khoidesu/PIVOT"><img src="https://img.shields.io/github/stars/khoidesu/PIVOT?style=flat-square&logo=github&color=161b22" alt="stars" /></a>
        <img src="https://img.shields.io/badge/Competition-AI_for_Business_Innovation-059669?style=flat-square" alt="Competition" />
      </p>
      <p><kbd>FastAPI</kbd> <kbd>React</kbd> <kbd>TypeScript</kbd> <kbd>PostgreSQL 16</kbd> <kbd>Scikit-Learn</kbd> <kbd>Leaflet</kbd></p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <samp><sub>🛡️ 04 · DATABASE ISOLATION &amp; AUTO-GRADING SERVER</sub></samp>
      <h3><a href="https://github.com/khoidesu/CS-query">CS-query</a></h3>
      <p>Concurrent SQL practical exam server across 6 exam codes. Dynamically provisions per-student isolated databases &amp; least-privilege logins on Dockerized <b>MS SQL Server 2022</b>, pairs <b>Node.js (<code>node:sqlite</code>)</b> proctoring with <b>Monaco Editor</b>, and auto-grades <code>DDL</code>, <code>CHECK</code>, <code>FK</code>, <code>TRIGGER</code> &amp; <code>SELECT</code>.</p>
      <p>
        <a href="https://github.com/khoidesu/CS-query"><img src="https://img.shields.io/github/stars/khoidesu/CS-query?style=flat-square&logo=github&color=161b22" alt="stars" /></a>
        <img src="https://img.shields.io/badge/Sandbox-Per--Student_MSSQL_2022-0284c7?style=flat-square" alt="MSSQL Sandbox" />
      </p>
      <p><kbd>Node.js</kbd> <kbd>MS SQL Server 2022</kbd> <kbd>T-SQL</kbd> <kbd>SQLite</kbd> <kbd>Monaco Editor</kbd> <kbd>Docker</kbd></p>
    </td>
    <td width="50%" valign="top">
      <samp><sub>▣ 05 · FULL-STACK CAMPUS MARKETPLACE &amp; RBAC</sub></samp>
      <h3><a href="https://github.com/khoidesu/UIT-Trade-Shop">UIT-Trade-Shop</a></h3>
      <p>Campus peer-to-peer storefront built for UIT students featuring a custom vanilla JavaScript SPA router, persistent cart store, <b>Flask</b> REST API, and <b>MongoDB</b> backend - enforced by an admin-approved <b>Student ID verification</b> &amp; role-based permission system.</p>
      <p>
        <a href="https://github.com/khoidesu/UIT-Trade-Shop"><img src="https://img.shields.io/github/stars/khoidesu/UIT-Trade-Shop?style=flat-square&logo=github&color=161b22" alt="stars" /></a>
        <img src="https://img.shields.io/badge/Campus-UIT_Student_Verified-334155?style=flat-square" alt="UIT Marketplace" />
      </p>
      <p><kbd>JavaScript (SPA)</kbd> <kbd>Python</kbd> <kbd>Flask</kbd> <kbd>MongoDB</kbd> <kbd>RBAC Auth</kbd></p>
    </td>
  </tr>
</table>

### More Research Explorations & Algorithmic Tooling

| Repository | Domain | What it builds & explores |
| :--- | :--- | :--- |
| [`CNN-visualizer`](https://github.com/khoidesu/CNN-visualizer) | <samp>Deep Learning · 3D</samp> | Step-by-step 3D MNIST CNN simulator (`React` + `Three.js` / `R3F` + `FastAPI`) backed by a **hand-written NumPy forward/backward engine (no autograd)** gradient-checked against PyTorch. |
| [`Machine-Learning`](https://github.com/khoidesu/Machine-Learning) | <samp>DL / ML Notebooks</samp> | Experimental Jupyter vault covering Deep Learning, CNN backprop derivations, classical ML algorithms, and dataset pipelines. |
| [`Pet-Detection-Engine`](https://github.com/khoidesu/Pet-Detection-Engine) | <samp>Computer Vision</samp> | 9-class animal recognition web service integrating `TensorFlow / Keras` (`keras_model.h5`), `NumPy`, `Pillow`, and `Flask`. |
| [`VOI-solve`](https://github.com/khoidesu/VOI-solve) & [`CrTEST`](https://github.com/khoidesu/CrTEST) | <samp>Algorithms · C++</samp> | Vietnam Olympiad in Informatics (`VOI`) solution archive & automated `C++` brute-force vs. optimal stress-testing generator for *Themis*. |

---

## 🧪 Research Lab & Study Vault

> *Instead of black-box API wrappers, I use coursework and side projects to dissect how neural networks, compilers/judges, and distributed workflows behave under the hood.*

<table>
  <tr>
    <td width="50%" valign="top">
      <h4>📖 Deep Learning From Scratch &amp; Empirical Labs</h4>
      <p><sub>White-box implementations, gradient verification, and deployment experiments.</sub></p>
      <ul>
        <li><b>Autograd-Free Backprop (<a href="https://github.com/khoidesu/CNN-visualizer">CNN-visualizer</a>):</b> Derived &amp; implemented <code>Conv2d</code>, <code>ReLU</code>, <code>MaxPool</code>, <code>Linear</code>, and <code>Softmax + Cross-Entropy</code> gradients in pure <code>NumPy</code>, verified against PyTorch and rendered as interactive 3D feature maps.</li>
        <li><b>Residual vs. Plain Nets (<a href="https://github.com/khoidesu/ImgDictGPT">ImgDictGPT</a>):</b> Quantified vanishing-gradient behavior, parameter/FLOPs trade-offs, and browser ONNX quantization/latency across 5 CNN families.</li>
        <li><b>Vision-to-Code Pipelines (<a href="https://github.com/khoidesu/Handwritten-IDE">Handwritten-IDE</a>):</b> Line-segmented OpenCV preprocessing feeding <code>TrOCR</code> vision-encoder-decoder transformers + LLM AST repair.</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h4>🏆 Competitive Programming &amp; Systems Craft</h4>
      <p><sub>Olympiad problem-solving discipline applied to multi-tenant system design.</sub></p>
      <ul>
        <li><b>VOI Algorithmic Foundation (<a href="https://github.com/khoidesu/VOI-solve">VOI-solve</a>):</b> Intensive high-school training in <code>C++</code> covering dynamic programming, graph theory, bitwise combinatorics, and data structures.</li>
        <li><b>Offline Judge &amp; Differential Testing (<a href="https://github.com/khoidesu/CrTEST">CrTEST</a> &amp; <a href="https://github.com/khoidesu/copytothemis">copytothemis</a>):</b> Built automated test generators benchmarking brute-force oracles against optimized solutions for <i>Themis</i> contests.</li>
        <li><b>Multi-Tenant Sandboxing (<a href="https://github.com/khoidesu/CS-query">CS-query</a>):</b> Pre-warmed, least-privilege SQL Server container environments &amp; automated constraint/trigger verification for live university practical exams.</li>
      </ul>
    </td>
  </tr>
</table>

---

## 🧬 Polymath Technical Matrix

<div align="center">
  <img alt="Technical Stack Icons" src="https://skillicons.dev/icons?i=py,pytorch,tensorflow,opencv,ts,js,react,threejs,fastapi,flask,nodejs,cpp,postgres,mongodb,docker,git&theme=dark&perline=8" />
</div>

| Layer | Core Languages & Ecosystem | What I Build With It |
| :--- | :--- | :--- |
| **◈ Deep Learning & CV** | `Python` `PyTorch` `ONNX Runtime Web` `Hugging Face (TrOCR)` `TensorFlow / Keras` `OpenCV` `NumPy` `Scikit-Learn` | Multi-seed CNN training & ablations, pure-NumPy backprop engines, OCR pipelines, client-side browser inference |
| **◇ Applied AI & LLM Loops** | `Google Gemini API` `Three.js / R3F` `Jupyter` `ETA & Feasibility Models` | LLM-assisted OCR code repair, interactive 3D tensor/feature-map visualizers, decision-support prototypes |
| **⚡ Backend, DBs & Sandboxes** | `FastAPI` `Flask` `Node.js` `PostgreSQL 16` `MS SQL Server 2022 (T-SQL)` `MongoDB` `SQLite` `Judge0` `Docker` | Per-candidate isolated SQL exam servers, transactional PostgreSQL outbox workers, sandboxed code runners |
| **▣ Frontend & Algorithms** | `TypeScript` `JavaScript` `React` `Vite` `Leaflet` `Monaco Editor` `TailwindCSS` `C++` | Multi-window split-pane Control Towers, browser IDEs, VOI competitive programming & stress-test generators |

---

## 🏆 Honors, Hackathons & Competitions

<table>
  <tr>
    <td width="50%" valign="top">
      <samp><sub>⚡ TRACK 01 · AI &amp; ENGINEERING HACKATHONS</sub></samp>
      <h4>Applied AI, Data &amp; Product Sprints</h4>
      <p><sub>Building end-to-end working prototypes under 24–72h constraints - from problem framing and ML modeling to live multi-actor web deployments.</sub></p>
      <p><kbd>Applied AI</kbd> <kbd>Rapid Prototyping</kbd> <kbd>System Design</kbd></p>
    </td>
    <td width="50%" valign="top">
      <samp><sub>∑ TRACK 02 · OLYMPIAD &amp; COMPETITIVE PROGRAMMING</sub></samp>
      <h4>Algorithmic Contests &amp; Academic Honors</h4>
      <p><sub>High-school Olympiad training and national-level selection (<b>VOI</b>), plus university algorithmic contests focusing on graph theory, dynamic programming, and complexity bounds.</sub></p>
      <p><kbd>C++</kbd> <kbd>VOI / Olympics</kbd> <kbd>Algorithms &amp; DS</kbd></p>
    </td>
  </tr>
</table>

<details open>
  <summary><samp><b>2026</b></samp> &nbsp;🏅&nbsp; <b>UIT Research Idea Challenge</b> - <i>Top 12 / 118</i></summary>
  <blockquote>
    <sub>Ranked <b>Top 12 out of 118</b> submitted ideas with <b>DriftSpike</b>, an applied-AI research proposal, at the UIT Research Idea Challenge 2026.</sub>
  </blockquote>
</details>

<details>
  <summary><samp><b>2026</b></samp> &nbsp;🏅&nbsp; <b>LIKELION HACKATHON</b> - <i>Top 8 Best Idea</i></summary>
  <blockquote>
    <sub>Placed in the <b>Top 8 Best Ideas</b> with <b>LOGECTION</b> (the ideation stage of the <a href="https://github.com/khoidesu/PIVOT"><b>PIVOT</b></a> logistics AI Control Tower) at LIKELION HACKATHON 2026.</sub>
  </blockquote>
</details>

<details>
  <summary><samp><b>2026</b></samp> &nbsp;🏅&nbsp; <b>Fessior DevCamp - Dev DemoDay</b> - <i>Top 8 Best Idea</i></summary>
  <blockquote>
    <sub>Selected into the <b>Top 8 Best Ideas</b> at the Dev DemoDay of Fessior DevCamp 2026.</sub>
  </blockquote>
</details>

<details>
  <summary><samp><b>2026</b></samp> &nbsp;🏅&nbsp; <b>AI for Business Innovation</b> - <i>Competing Prototype</i></summary>
  <blockquote>
    <sub>Built <a href="https://github.com/khoidesu/PIVOT"><b>PIVOT (LOGECTION)</b></a>: 3-party logistics AI Control Tower combining Scikit-Learn ETA estimation, FastAPI, PostgreSQL 16 outbox workers, and a multi-window React/TypeScript UI.</sub>
  </blockquote>
</details>

<details>
  <summary><samp><b>Independent Research</b></samp> &nbsp;📄&nbsp; <b>CNN Architecture Variants on CIFAR-10</b> - <i>Unpublished, Co-authored</i></summary>
  <blockquote>
    <sub>Trained and benchmarked <b>8 CNN architectures</b> (AlexNet, ZFNet, VGG16, GoogLeNet, SE-ResNet18, ResNet-18, MobileNetV1, EfficientNet-B0) under a unified training/evaluation protocol, with ablation studies on residual connections, channel attention, and transfer learning. Best model (<b>pretrained ResNet-18</b>) reached <b>94.04% test accuracy</b>.</sub>
  </blockquote>
</details>

<details>
  <summary><samp><b>2024</b></samp> &nbsp;🏆&nbsp; <b>Vietnam Olympiad in Informatics (VOI) Track</b> - <i>Competitive Programming</i></summary>
  <blockquote>
    <sub>Intensive <code>C++</code> algorithmic training (<a href="https://github.com/khoidesu/VOI-solve"><b>VOI-solve</b></a>) &amp; automated differential test generator (<a href="https://github.com/khoidesu/CrTEST"><b>CrTEST</b></a>).</sub>
  </blockquote>
</details>

<details>
  <summary><samp><b>2024 – 2025</b></samp> &nbsp;🏆&nbsp; <b>National Excellent Student Team - Informatics</b> - <i>2 Consecutive Years</i></summary>
  <blockquote>
    <sub>Selected to the provincial team competing in Vietnam's National Excellent Student Examination (HSG Quốc Gia) in Informatics for <b>two consecutive years (2024 and 2025)</b>.</sub>
  </blockquote>
</details>

---

## 📡 GitHub Telemetry

<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/generated/telemetry-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/generated/telemetry-light.svg" />
    <img src="./assets/generated/telemetry-dark.svg" alt="Engineering &amp; Research Telemetry" width="49%" />
  </picture>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/generated/languages-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/generated/languages-light.svg" />
    <img src="./assets/generated/languages-dark.svg" alt="Codebase Language Footprint" width="49%" />
  </picture>
</div>

---

## 🤝 Colophon & Connect

Always excited to connect over **deep learning & computer vision research, interactive model interpretability, applied AI systems, competitive programming, or engineering/research internships**. Feel free to open an issue or reach out at [`anhkhoi11077@gmail.com`](mailto:anhkhoi11077@gmail.com)!

<div align="center">
  <br />
  <samp><sub>Anh Khôi (@khoidesu) · UIT – VNU-HCM · Auto-updated via GitHub Actions</sub></samp>
</div>
