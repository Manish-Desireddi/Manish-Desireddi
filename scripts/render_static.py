#!/usr/bin/env python3
"""Renders the static GTA VI themed SVG assets. Content mirrors the portfolio data file."""
import pathlib
import random
import textwrap

from svgkit import (BG, CHAR_W, DISPLAY, EMERALD, MONO, MUTED, ORANGE, PINK, SURFACE, TEXT, W, at, esc, odometer,
                    palm, section_header, sky_defs, skyline, svg)

ROOT = pathlib.Path(__file__).resolve().parent
OUT = ROOT.parent / "assets"

HEADERS = [
    ("headers/01-identity", "01", "IDENTITY", "> SYSTEM SPECIFICATIONS // BIOGRAPHY"),
    ("headers/02-experience", "02", "WHERE I'VE SHIPPED.", "> EXECUTING PRODUCTION PROTOCOLS AT SCALE..."),
    ("headers/03-projects", "03", "ENGINEERED TO SCALE", "> High-performance AI pipelines & autonomous systems."),
    ("headers/04-capabilities", "04", "CORE CAPABILITIES", "> ENGINEERING DOMAINS & ARCHITECTURES"),
    ("headers/05-leadership", "05", "COMMAND & OPERATIONS", "> ORGANIZATIONAL GOVERNANCE & SCHOLASTIC MERIT"),
    ("headers/06-credentials", "06", "CREDENTIALS & HONORS", "> VERIFIED CLEARANCES & ACADEMIC MERIT"),
    ("headers/07-telemetry", "07", "LIVE TELEMETRY", "> GITHUB ACTIVITY // REFRESHED DAILY"),
    ("headers/08-terminal", "08", "INTERACTIVE CLI", "> DIRECT NEURAL TERMINAL ACCESS"),
    ("headers/09-contact", "09", "INITIATE CONTACT", "> TRANSMIT SECURE TELEMETRY"),
]

PROJECTS = [
    dict(tag="PROJECT 01", status=("OPEN SOURCE", EMERALD, False), title="Sub-Quadratic Audio Transformer",
         desc="Lock-free O(N) linear attention engine for infinite audio streams. Custom CUDA/HIP macros, zero-copy PyBind11 bindings and an analytical reverse-adjoint backward pass.",
         metrics=[("MEMORY", "O(1)"), ("THROUGHPUT", ">200k tok/s"), ("VRAM", "<256 MB")],
         tags=["C++", "CUDA", "PyTorch", "PyBind11", "CMake"], name="project-subq"),
    dict(tag="PROJECT 02", status=("LIVE DEMO", PINK, True), title="Cascade-ETA Delay Engine",
         desc="Multi-stage freight ETA and delay propagation: chained LightGBM P10/P50/P90 regressors, Platt-calibrated SLA breach classifier, TreeSHAP explainability and a What-If simulator.",
         metrics=[("MAE", "-32.4% vs base"), ("ROC-AUC", "0.984"), ("BRIER", "0.086")],
         tags=["Python", "LightGBM", "TreeSHAP", "DuckDB", "Polars", "FastAPI", "Next.js"], name="project-eta"),
    dict(tag="PROJECT 03", status=("IN TRAINING", ORANGE, False), title="Text to 3D Generative AI",
         desc="Text-conditioned 3D asset generation with LoRA/QLoRA adapters on tight VRAM budgets, GAN geometry on ShapeNet and a local FAISS RAG pipeline. Latents in active training.",
         metrics=[("PARAMS", "7B"), ("DATASET", "ShapeNet"), ("METHOD", "LoRA + GAN")],
         tags=["Deep Learning", "LoRA", "GANs", "ShapeNet", "FAISS", "RAG"], name="project-3d"),
    dict(tag="PROJECT 04", status=("LIVE", PINK, True), title="Agentic Commerce Platform",
         desc="Autonomous commerce on LangGraph StateGraphs: Negotiator, Critic and Resolution Planner agents, Dual-RAG FAISS search and A2A negotiation over JSON-RPC with Celery and Redis.",
         metrics=[("AGENTS", "15 active"), ("STORE", "FAISS+Postgres"), ("PROTOCOL", "JSON-RPC")],
         tags=["Python", "LangGraph", "FAISS", "Redis", "Celery", "Next.js"], name="project-commerce"),
    dict(tag="PROJECT 05", status=("COMMERCIAL", ORANGE, False), title="Self-Healing UI Engine",
         desc="Embedding-based Selenium locator that heals broken selectors in real time. 7-factor scoring ensemble with BM25 and tree edit distance, rewriting automation scripts on disk.",
         metrics=[("FACTORS", "7-weight"), ("BACKEND", "ONNX"), ("FALLBACK", "BM25")],
         tags=["Python", "Selenium", "ONNX", "FAISS", "DOM Analysis", "XPath"], name="project-healing"),
    dict(tag="PROJECT 06", status=("DOWNLOAD v1.0.0", EMERALD, False), title="Aura Agentic OS",
         desc="Native Windows 11 AI assistant on PyWebView and FastAPI with a React 19 UI. LangGraph ReAct agents, hybrid RAG with cross-encoder reranking and a 3D audio-reactive globe.",
         metrics=[("MEMORY", "SQLite+Chroma"), ("UI", "React 19"), ("TTS", "Edge Neural")],
         tags=["Python", "LangGraph", "React 19", "FastAPI", "ChromaDB", "PyWebView"], name="project-aura"),
]

CAPABILITIES = [
    dict(tag="DOMAIN 01 // AUTONOMOUS ARCHITECTURE", title="Agentic AI & Orchestration",
         desc="Multi-agent frameworks on LangGraph StateGraphs, hierarchical ReAct planning loops, semantic tool-calling routers and deterministic state transitions.",
         tags=["LangGraph", "ReAct", "Multi-Agent", "StateGraphs", "Tool Calling"], name="cap-agentic"),
    dict(tag="DOMAIN 02 // NEURAL INFERENCE", title="High-Performance AI Systems",
         desc="Sub-quadratic causal attention, bare-metal C++ kernels, custom CUDA/HIP macros, zero-copy PyBind11 bindings and LoRA/QLoRA pipelines.",
         tags=["C++", "CUDA", "ROCm", "PyTorch", "LoRA", "ONNX Runtime"], name="cap-inference"),
    dict(tag="DOMAIN 03 // FULL-STACK SYSTEMS", title="Modern Web & Desktop Apps",
         desc="Distributed web platforms and native desktop utilities with React 19, Next.js, Vite, Tailwind, PyWebView, FastAPI and WebSocket streams.",
         tags=["React 19", "Next.js", "FastAPI", "PyWebView", "Tailwind", "GSAP"], name="cap-fullstack"),
    dict(tag="DOMAIN 04 // DISTRIBUTED INFRASTRUCTURE", title="Data Pipelines & Automation",
         desc="High-volume ETL telemetry, Apache Airflow DAGs, Celery task distribution, Redis brokering, Elasticsearch aggregation and self-healing test automation.",
         tags=["Apache Airflow", "Elasticsearch", "Redis", "Celery", "Docker", "Selenium"], name="cap-pipelines"),
]

EXPERIENCE_POINTS = [
    "ML components for a UI Self-Healing PoC and a predictive Load Model that simulates high-stress network conditions.",
    "Python Selenium automation on Chromium running ~80 UI workflows under a strict <4 GB memory ceiling, plus sanity suites for cell-building modules.",
    "Airflow ETL pipelines: Druid SQL over SSH turns raw performance logs and VUser timestamps into JSON, quantifying missing KPI records at 15-minute, hourly and daily intervals for Elasticsearch.",
    "Dynamic RAML-compliant parameter generation replacing static XML, with PetInitStability integration for Network Element master-node discovery.",
    "module_analyser tool consolidating DAG execution logs into CSV/Excel reports, wired into Jenkins and Robot Framework.",
    "Grafana dashboards for AI metrics, execution times, ESDB pushes and distributed database health on live Elasticsearch telemetry.",
]

TECH = ["Python", "C++", "C#", "TypeScript", "JavaScript", "SQL", "Generative AI", "Agentic AI", "LLMs", "RAG",
        "PyTorch", "TensorFlow", "LangChain", "LangGraph", "HuggingFace", "LoRA", "QLoRA", "ONNX", "CUDA", "ROCm",
        "FastAPI", "Flask", "Django", "Spring Boot", "React", "Next.js", "Tailwind CSS", "Electron", "Tauri",
        "PostgreSQL", "MongoDB", "Redis", "RabbitMQ", "Celery", "Docker", "Kubernetes", "AWS", "Azure",
        "Apache Airflow", "Jenkins", "GitHub Actions", "Selenium", "Robot Framework", "Grafana", "Elasticsearch",
        "Unity", "Unreal Engine", "Three.js", "WebGL"]

BUTTONS = [
    ("email", "EMAIL", PINK), ("linkedin", "LINKEDIN", ORANGE), ("github", "GITHUB", PINK),
    ("huggingface", "HUGGINGFACE", ORANGE), ("portfolio", "PORTFOLIO", PINK), ("resume", "RESUME", ORANGE),
]

PROFILE_DETAILS = [
    ("LOC", "Hyderabad, Telangana, India"),
    ("EDU", "B.Tech AI & DS, KL University · CGPA 8.65"),
    ("FOCUS", "Generative & Agentic AI"),
    ("PREV", "Student Intern @ Nokia, Aug 2025 - Jun 2026"),
    ("WEB", "manish-desireddi.vercel.app"),
    ("MAIL", "manishdesireddi@gmail.com"),
]
PROFILE_TECH = ["Python", "C++", "PyTorch", "LangGraph", "Generative AI", "Agentic AI", "FastAPI", "React", "Docker",
                "Kubernetes", "PostgreSQL", "Airflow", "CUDA", "AWS"]

# Lights switching off for a moment is the only motion in the skyline: it reads as a city, not a effect.
WIN_CSS = ".win{animation:win 10s ease-in-out infinite}@keyframes win{0%,40%,60%,100%{opacity:.95}50%{opacity:.08}}"
STAR_CSS = ".tw{animation:tw 6s ease-in-out infinite}@keyframes tw{50%{opacity:.25}}"
TITLE_CSS = (".tr{animation:tr 1.3s cubic-bezier(.22,.8,.3,1) both}"
             "@keyframes tr{from{clip-path:inset(0 50% 0 50%);transform:translateY(10px)}}")
RISE_CSS = ".rise{animation:rise 3s cubic-bezier(.2,.7,.2,1) both}@keyframes rise{from{transform:translateY(52px)}}"


def write(rel, content):
    path = OUT / f"{rel}.svg"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def stars(rng, count, max_y):
    return "".join(
        f'<circle class="tw" style="animation-delay:{rng.uniform(0, 6):.1f}s" cx="{rng.randint(10, W - 10)}" '
        f'cy="{rng.randint(8, max_y)}" r="{rng.choice([.7, .9, 1.3])}" fill="#fff" opacity=".9"/>'
        for _ in range(count)
    )


def tiled(rng, base_y, fill, h_min, h_max, windows, dur):
    """Skyline strip with period W, panned left forever; two copies make the loop seamless."""
    strip = skyline(rng, base_y, W + 24, fill, h_min, h_max, windows)
    return f'<g class="pan" style="animation-duration:{dur}s"><g>{strip}</g><g transform="translate({W},0)">{strip}</g></g>'


def car():
    """Side-view convertible facing right: one body path, two spinning wheels, headlight beam."""
    body = "M2,30 L6,22 Q14,17 40,16 L66,14 L84,5 Q88,3 92,6 L96,14 Q122,15 140,24 L148,30 Q150,32 148,34 L4,34 Q0,34 2,30 Z"

    def wheel(cx):
        return (f'<g transform="translate({cx},34)"><circle r="13" fill="#07030d"/><g class="spin">'
                f'<circle r="9" fill="#0c0618" stroke="{PINK}" stroke-opacity=".9" stroke-width="1.4"/>'
                f'<path d="M0,-9V9M-9,0H9M-6.4,-6.4L6.4,6.4M-6.4,6.4L6.4,-6.4" stroke="{ORANGE}" stroke-opacity=".7" stroke-width="1"/></g></g>')

    return (
        '<g class="bob">'
        f'<ellipse cx="76" cy="46" rx="86" ry="5" fill="{PINK}" opacity=".35"/>'
        '<polygon points="148,28 300,6 300,50" fill="url(#gBeam)"/>'
        f'<path d="{body}" fill="#07030d" stroke="{PINK}" stroke-opacity=".55" stroke-width="1"/>'
        '<circle cx="70" cy="6" r="5.5" fill="#07030d"/>'
        '<rect x="1" y="25" width="5" height="3" fill="#ff3b5c"/><rect x="144" y="26" width="5" height="3" fill="#ffe9b0"/>'
        f'{wheel(32)}{wheel(118)}</g>'
    )


def banner():
    """Side-scrolling drive at sunset. Layers pan at speeds that match their distance from the camera."""
    height, hor = 400, 268
    rng = random.Random(6)
    ocean_y = hor + 28
    # lamp posts stand on the ground plane, so they pan at road speed (880px / 7.04s = 125px/s)
    posts = "".join(
        f'<g transform="translate({60 + k * 220},0)"><rect x="-1.5" y="238" width="3" height="68" fill="#06030d"/>'
        '<path d="M0,240 Q18,232 30,238" fill="none" stroke="#06030d" stroke-width="3"/>'
        '<circle cx="30" cy="240" r="16" fill="url(#gLamp)"/><circle cx="30" cy="240" r="2.4" fill="#ffd1e8"/></g>'
        for k in range(4)
    )
    dashes = "".join(f'<rect x="{k * 80}" y="340" width="44" height="4" fill="#f9a8d4" opacity=".75"/>' for k in range(13))
    reflect = "".join(
        f'<rect class="ripple" style="animation-delay:{i * .5:.1f}s" x="{W / 2 - w / 2}" y="{hor + 3 + i * 5}" width="{w}" height="2.2" fill="#fde68a" opacity=".75"/>'
        for i, w in enumerate((120, 96, 74, 52, 30))
    )
    clouds = "".join(
        f'<g class="cloud" style="animation-duration:{dur}s;animation-delay:-{off}s"><ellipse cx="0" cy="{y}" rx="{rx}" ry="{ry}" fill="#f9a8d4" opacity=".16"/>'
        f'<ellipse cx="{rx * .5}" cy="{y + 3}" rx="{rx * .6}" ry="{ry * .8}" fill="#fb923c" opacity=".12"/></g>'
        for y, rx, ry, dur, off in ((70, 120, 6, 150, 40), (205, 90, 4, 190, 120), (108, 150, 5, 230, 10))
    )
    pts = "12,0 15,8 24,8 17,13 19.5,22 12,17 4.5,22 7,13 0,8 9,8"
    wanted = "".join(
        f'<g transform="translate({28 + i * 28},40)"><polygon points="{pts}" fill="#3b2a52"/>'
        f'<polygon {at(2.6 + i * .22, "f")} points="{pts}" fill="#fcd34d"/></g>'
        for i in range(5)
    )
    defs = (
        sky_defs(hor)
        + '<linearGradient id="gTitle" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe4f1"/>'
        f'<stop offset=".5" stop-color="#ff6fb0"/><stop offset="1" stop-color="{ORANGE}"/></linearGradient>'
        f'<linearGradient id="gGround" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#241036"/><stop offset="1" stop-color="{BG}"/></linearGradient>'
        '<linearGradient id="gOcean" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6b1d6e"/><stop offset="1" stop-color="#1a0a33"/></linearGradient>'
        '<linearGradient id="gBeam" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ffd9a0" stop-opacity=".5"/><stop offset="1" stop-color="#ffd9a0" stop-opacity="0"/></linearGradient>'
        f'<radialGradient id="gLamp"><stop offset="0" stop-color="{PINK}" stop-opacity=".6"/><stop offset="1" stop-color="{PINK}" stop-opacity="0"/></radialGradient>'
        f'<clipPath id="skyClip"><rect width="{W}" height="{hor}"/></clipPath>'
        '<filter id="titleShadow" x="-10%" y="-30%" width="120%" height="180%"><feDropShadow dx="0" dy="3" stdDeviation="3" flood-color="#000" flood-opacity=".55"/></filter>'
    )
    body = (
        '<g class="push">'
        f'<rect width="{W}" height="{hor}" fill="url(#gSky)"/>{stars(rng, 34, 150)}{clouds}'
        f'<circle cx="{W / 2}" cy="{hor - 4}" r="130" fill="url(#gHalo)" clip-path="url(#skyClip)"/>'
        f'<g clip-path="url(#skyClip)"><g class="rise"><circle cx="{W / 2}" cy="{hor - 4}" r="60" fill="url(#gSun)"/></g></g>'
        f'<rect y="{hor}" width="{W}" height="{ocean_y - hor + 2}" fill="url(#gOcean)"/>{reflect}'
        f'{tiled(rng, hor, "#2b0f4e", 12, 34, 0, 150)}'
        f'{tiled(rng, hor + 1, "#14072e", 16, 46, 22, 80)}'
        f'<rect y="{ocean_y}" width="{W}" height="{height - ocean_y}" fill="url(#gGround)"/>'
        f'<rect y="{ocean_y + 14}" width="{W}" height="2" fill="{PINK}" opacity=".7"/>'
        f'<rect y="{ocean_y + 16}" width="{W}" height="{height - ocean_y - 16}" fill="#120a22"/>'
        f'<g class="pan" style="animation-duration:7.04s">{posts}<g transform="translate({W},0)">{posts}</g></g>'
        f'<g class="dash">{dashes}</g>'
        f'<g transform="translate(300,327)">{car()}</g>'
        + palm(44, 306, 165, 20, 1.0, 7.0)
        + palm(108, 306, 100, 9, .72, 5.5)
        + palm(W - 48, 306, 160, -18, .95, 6.2)
        + palm(W - 110, 306, 96, -8, .7, 5.0)
        + '</g>'
        f'<text {at(1.1, "tr")} x="{W / 2}" y="124" text-anchor="middle" font-family="{DISPLAY}" font-size="64" letter-spacing="3" '
        'fill="url(#gTitle)" filter="url(#titleShadow)">MANISH DESIREDDI</text>'
        f'<text {at(1.8, "f")} x="{W / 2}" y="154" text-anchor="middle" font-family="{MONO}" font-size="13" font-weight="700" letter-spacing="6" fill="#fff">AI SYSTEMS ARCHITECT  //  FULL-STACK ENGINEER</text>'
        f'<text class="tg" style="animation-delay:2.3s" x="{W / 2}" y="190" text-anchor="middle" font-family="{MONO}" font-size="15" letter-spacing="5" fill="#ffd1e8">ENGINEERING INTELLIGENCE.</text>'
        f'<text class="tg tg2" style="animation-delay:6.3s" x="{W / 2}" y="190" text-anchor="middle" font-family="{MONO}" font-size="15" letter-spacing="5" fill="#ffd1e8">SCALING THOUGHT INTO SYSTEMS.</text>'
        f'<text {at(2.4, "f")} x="28" y="30" font-family="{MONO}" font-size="10" letter-spacing="3" fill="#fff" opacity=".8">HIRE LEVEL</text>{wanted}'
        f'<g {at(2.2, "f")} transform="translate({W - 228},18)"><rect width="208" height="26" fill="{BG}" fill-opacity=".72" stroke="{EMERALD}" stroke-opacity=".7"/>'
        f'<circle class="live" cx="16" cy="13" r="4" fill="{EMERALD}"/>'
        f'<text x="30" y="17.5" font-family="{MONO}" font-size="11" font-weight="700" letter-spacing="1.5" fill="{EMERALD}">AVAILABLE FOR HIRE</text></g>'
        f'<text {at(2.0, "f")} x="{W / 2}" y="386" text-anchor="middle" font-family="{MONO}" font-size="10" letter-spacing="4" fill="{MUTED}">HYDERABAD // IN  ·  KL UNIVERSITY 2026  ·  EX-NOKIA</text>'
        f'<rect class="fade" width="{W}" height="{height}" fill="#000"/>'
    )
    css = (
        WIN_CSS + STAR_CSS + TITLE_CSS + RISE_CSS +
        ".pan{animation:pan linear infinite}@keyframes pan{to{transform:translateX(-880px)}}"
        ".dash{animation:dash .64s linear infinite}@keyframes dash{to{transform:translateX(-80px)}}"
        ".cloud{animation:cloud linear infinite}@keyframes cloud{from{transform:translateX(-260px)}to{transform:translateX(1140px)}}"
        ".push{transform-origin:440px 268px;animation:push 6s cubic-bezier(.2,.6,.2,1) both}@keyframes push{from{transform:scale(1.07)}}"
        ".fade{opacity:0;animation:fade 1.6s ease-out both}@keyframes fade{from{opacity:1}}"
        ".ripple{transform-box:fill-box;transform-origin:center;animation:ripple 3.6s ease-in-out infinite alternate}@keyframes ripple{to{transform:scaleX(.86)}}"
        ".bob{animation:bob .9s ease-in-out infinite alternate}@keyframes bob{to{transform:translateY(1.2px)}}"
        ".spin{animation:spin .6s linear infinite}@keyframes spin{to{transform:rotate(360deg)}}"
        ".tg{animation:tg 8s ease-in-out infinite both}@keyframes tg{0%{opacity:0;transform:translateY(6px)}8%,42%{opacity:1;transform:none}50%,100%{opacity:0;transform:translateY(-6px)}}"
        "@media (prefers-reduced-motion:reduce){.tg2{display:none}}"
    )
    return svg(W, height, body, defs, css, "Manish Desireddi, AI Systems Architect and Full-Stack Engineer")


def footer():
    """Forward drive toward the sunset. Roadside objects scale away from the vanishing point, which is real forward motion."""
    height, hor = 260, 150
    rng = random.Random(11)
    vp = W / 2
    dashes = "".join(
        f'<rect class="fly" style="animation-delay:-{i * .4:.1f}s" x="{vp - .15}" y="{hor + 3}" width=".3" height="2" fill="#fbcfe8"/>'
        for i in range(6)
    )
    side = ""
    for i in range(4):
        for sign in (-1, 1):
            off = i * 1.2 + (0.6 if sign > 0 else 0)
            side += (f'<g class="fly slow" style="animation-delay:-{off:.1f}s">'
                     + palm(vp + sign * 14, hor + 3, 5.2, -sign * 0.6, .055, sway=False) + "</g>")
    road = (f'<polygon points="{vp - 8},{hor} {vp + 8},{hor} {vp + 560},{height} {vp - 560},{height}" fill="#150a26"/>'
            f'<line x1="{vp - 8}" y1="{hor}" x2="{vp - 560}" y2="{height}" stroke="{PINK}" stroke-width="2" opacity=".8"/>'
            f'<line x1="{vp + 8}" y1="{hor}" x2="{vp + 560}" y2="{height}" stroke="{PINK}" stroke-width="2" opacity=".8"/>')
    defs = (
        sky_defs(hor, night=True)
        + f'<clipPath id="skyClip"><rect width="{W}" height="{hor}"/></clipPath>'
        + f'<linearGradient id="gGround" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a0b3f"/><stop offset="1" stop-color="{BG}"/></linearGradient>'
        + f'<linearGradient id="gTitle" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe4f1"/><stop offset=".55" stop-color="#ff6fb0"/><stop offset="1" stop-color="{ORANGE}"/></linearGradient>'
        + '<radialGradient id="gTail"><stop offset="0" stop-color="#ff3b5c" stop-opacity=".8"/><stop offset="1" stop-color="#ff3b5c" stop-opacity="0"/></radialGradient>'
    )
    body = (
        f'<rect width="{W}" height="{hor}" fill="url(#gSky)"/>{stars(rng, 40, 95)}'
        f'<circle cx="{vp}" cy="{hor + 2}" r="110" fill="url(#gHalo)" clip-path="url(#skyClip)"/>'
        f'<g clip-path="url(#skyClip)"><g class="rise"><circle cx="{vp}" cy="{hor + 2}" r="52" fill="url(#gSun)"/></g></g>'
        + skyline(rng, hor, W, "#2b0f4e", 12, 36)
        + skyline(rng, hor, W, "#14072e", 16, 50, windows=26)
        + f'<rect y="{hor}" width="{W}" height="{height - hor}" fill="url(#gGround)"/>{road}{dashes}{side}'
        f'<g class="lead"><circle cx="{vp - 5}" cy="{hor + 14}" r="7" fill="url(#gTail)"/><circle cx="{vp + 5}" cy="{hor + 14}" r="7" fill="url(#gTail)"/>'
        f'<rect x="{vp - 8}" y="{hor + 12.5}" width="5" height="2.4" fill="#ff5470"/><rect x="{vp + 3}" y="{hor + 12.5}" width="5" height="2.4" fill="#ff5470"/></g>'
        f'<text {at(.9, "tr")} x="{vp}" y="82" text-anchor="middle" font-family="{DISPLAY}" font-size="23" letter-spacing="3" fill="url(#gTitle)">KEEP BUILDING. KEEP TRAINING. KEEP SHIPPING.</text>'
        f'<text {at(1.7, "f")} x="{vp}" y="30" text-anchor="middle" font-family="{MONO}" font-size="10" letter-spacing="4" fill="#fff" opacity=".75">// END OF FILE  ·  © 2026 MANISH DESIREDDI</text>'
    )
    css = (
        WIN_CSS + STAR_CSS + TITLE_CSS + RISE_CSS +
        f".fly{{transform-origin:{vp}px {hor}px;animation:fly 2.4s cubic-bezier(.6,0,1,.5) infinite,f .6s ease-out}}"
        ".fly.slow{animation-duration:4.8s,.6s}"
        "@keyframes fly{from{transform:scale(1)}to{transform:scale(40)}}"
        f".lead{{transform-origin:{vp}px {hor + 14}px;animation:lead 9s ease-in-out infinite alternate}}"
        "@keyframes lead{from{transform:translateX(-7px) scale(1)}to{transform:translateX(7px) scale(1.18)}}"
    )
    return svg(W, height, body, defs, css, "Closing banner: keep building, keep training, keep shipping")


def stat_tiles():
    tiles = [("PROJECTS", "5+", "COMPLETED"), ("ACCREDITATIONS", "10", "CLEARANCES"), ("EXPERIENCE", "11 Mos", "NOKIA"), ("CGPA", "8.65", "KL UNIVERSITY")]
    gap, tw, th = 16, (W - 48) / 4, 108
    body = ""
    for i, (label, value, sub) in enumerate(tiles):
        x, d = i * (tw + gap), .1 + i * .12
        body += (
            f'<g transform="translate({x:.1f},0)"><g {at(d)}>'
            f'<rect width="{tw:.1f}" height="{th}" fill="{SURFACE}" stroke="{PINK}" stroke-opacity=".3"/>'
            f'<rect width="3" height="{th}" fill="url(#gBrandV)"/>'
            f'<text x="{tw / 2:.1f}" y="28" text-anchor="middle" font-family="{MONO}" font-size="10.5" letter-spacing="2.5" fill="{MUTED}">{label}</text>'
            f'{odometer(value, tw / 2, 71, 34, d + .35, "#fff")}'
            f'<text x="{tw / 2:.1f}" y="94" text-anchor="middle" font-family="{MONO}" font-size="10" letter-spacing="2" fill="{ORANGE}">{sub}</text></g></g>'
        )
    return svg(W, th, body, title="Portfolio stats: 5+ projects, 10 accreditations, 11 months at Nokia, 8.65 CGPA")


def experience():
    """The timeline line draws downward; each bullet appears as the line reaches it."""
    x0, size, draw = 70, 12, 2.0
    cap = int((W - x0 - 20) / (size * CHAR_W))
    y, entries = 150, []
    for point in EXPERIENCE_POINTS:
        lines = textwrap.wrap(point, cap)
        entries.append((y, lines))
        y += len(lines) * 17 + 12
    height = y + 6
    line_top, line_h = 24, height - 14 - 24
    items = ""
    for ey, lines in entries:
        reach = .5 + draw * (ey - line_top) / line_h
        items += f'<g {at(reach)}><rect x="{x0 - 23}" y="{ey - 9}" width="8" height="8" fill="{PINK}"/>'
        for j, line in enumerate(lines):
            items += f'<text x="{x0}" y="{ey + j * 17}" font-family="{MONO}" font-size="{size}" fill="{TEXT}">{esc(line)}</text>'
        items += "</g>"
    body = (
        f'<rect width="{W}" height="{height}" fill="{SURFACE}" stroke="{PINK}" stroke-opacity=".25"/>'
        f'<rect class="growy" style="--d:{draw}s;animation-delay:.5s" x="{x0 - 20}" y="{line_top}" width="2" height="{line_h}" fill="url(#gBrandV)"/>'
        f'<circle class="live" cx="{x0 - 19}" cy="30" r="5" fill="{EMERALD}"/>'
        f'<text {at(.1)} x="{x0}" y="36" font-family="{DISPLAY}" font-size="20" fill="#fff">STUDENT INTERN</text>'
        f'<text {at(.2)} x="{x0}" y="62" font-family="{DISPLAY}" font-size="14" fill="{PINK}">NOKIA SOLUTIONS AND NETWORKS</text>'
        f'<text {at(.3, "f")} x="{x0}" y="84" font-family="{MONO}" font-size="12" letter-spacing="1.5" fill="{ORANGE}">BENGALURU, IN  //  AUG 2025 - JUN 2026</text>'
        f'<text {at(.4, "f")} x="{x0}" y="106" font-family="{MONO}" font-size="11" fill="{MUTED}">ROLE PROTOCOL // AI Automation for Performance, Verification and Validation Team</text>'
        f'<rect class="grow" style="animation-delay:.45s" x="{x0}" y="118" width="{W - x0 - 20}" height="1" fill="{PINK}" opacity=".35"/>{items}'
    )
    return svg(W, height, body, "", "", "Experience: Student Intern at Nokia Solutions and Networks, Aug 2025 to Jun 2026")


def chip_flow(tags, x0, y0, max_w, base, size=10.5):
    out, x, row = "", x0, 0
    for i, tag in enumerate(tags):
        w = len(tag) * size * CHAR_W + 16
        if x + w > x0 + max_w:
            x, row = x0, row + 1
        y = y0 + row * 25
        out += (f'<g {at(base + i * .05, "f")}><rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="19" fill="{PINK}" fill-opacity=".1" stroke="{PINK}" stroke-opacity=".35"/>'
                f'<text x="{x + w / 2:.1f}" y="{y + 13}" text-anchor="middle" font-family="{MONO}" font-size="{size}" fill="#f9a8d4">{esc(tag)}</text></g>')
        x += w + 6
    return out


def card(item, width, height, idx, base):
    """Reveal order inside a card: frame, heading, description, metrics, tags. Cards stagger in reading order."""
    d = base + idx * .14
    desc_lines = textwrap.wrap(item["desc"], int((width - 40) / (11.5 * CHAR_W)))
    assert len(desc_lines) <= 4, item["title"]
    body = (
        f'<g {at(d, "f")}><rect width="{width}" height="{height}" fill="{SURFACE}"/>'
        f'<rect x=".5" y=".5" width="{width - 1}" height="{height - 1}" fill="none" stroke="{PINK}" stroke-opacity=".28"/>'
        '<polygon points="0,0 30,0 0,30" fill="url(#gBrand)"/></g>'
        f'<text {at(d + .1, "f")} x="42" y="25" font-family="{MONO}" font-size="10.5" letter-spacing="1.5" fill="{PINK}">{esc(item["tag"])}</text>'
    )
    if "status" in item:
        label, color, live = item["status"]
        cw = len(label) * 6.6 + 20
        dot_cls = ' class="live"' if live else ""
        body += (f'<g {at(d + .15, "f")}><rect x="{width - cw - 14:.1f}" y="11" width="{cw:.1f}" height="20" fill="{color}" fill-opacity=".12" stroke="{color}" stroke-opacity=".8"/>'
                 f'<circle{dot_cls} cx="{width - cw - 2:.1f}" cy="21" r="2.6" fill="{color}"/>'
                 f'<text x="{width - cw / 2 - 11:.1f}" y="25" text-anchor="middle" font-family="{MONO}" font-size="10" font-weight="700" fill="{color}">{esc(label)}</text></g>')
    body += f'<text {at(d + .15)} x="20" y="64" font-family="{DISPLAY}" font-size="16" fill="#fff">{esc(item["title"])}</text>'
    for i, line in enumerate(desc_lines):
        body += f'<text {at(d + .3 + i * .06, "f")} x="20" y="{90 + i * 17}" font-family="{MONO}" font-size="11.5" fill="{TEXT}">{esc(line)}</text>'
    y = 166
    if "metrics" in item:
        col = (width - 40) / 3
        for i, (label, value) in enumerate(item["metrics"]):
            x = 20 + i * col
            body += (f'<g {at(d + .55 + i * .08)}><text x="{x:.1f}" y="{y + 6}" font-family="{MONO}" font-size="9.5" letter-spacing="1.2" fill="{MUTED}">{label}</text>'
                     f'<text x="{x:.1f}" y="{y + 25}" font-family="{MONO}" font-size="12" font-weight="700" fill="{ORANGE}">{esc(value)}</text></g>')
        body += f'<rect class="grow" style="animation-delay:{d + .5:.2f}s" x="20" y="{y + 40}" width="{width - 40}" height="1" fill="{PINK}" opacity=".3"/>'
        y += 54
    body += chip_flow(item["tags"], 20, y, width - 40, d + .85)
    return svg(width, height, body, "", "", item["title"])


def terminal():
    """Typed session. It loops because a terminal demo is replayable, with a long hold on the result."""
    total = 22.0
    script = [
        ("cmd", "whoami"),
        ("out", "Manish Desireddi — AI & Full-Stack Engineer."),
        ("out", "B.Tech AI & Data Science (KL University, CGPA 8.65). Ex-Nokia Intern."),
        ("cmd", "python agent.py"),
        ("out", "[AGENT] Initializing neural orchestrator..."),
        ("out", "[AGENT] Querying knowledge base & hybrid RAG..."),
        ("out", "[AGENT] Generating sub-tasks & dispatching parallel workers..."),
        ("ok", "[AGENT] Task executed successfully with 0 errors."),
    ]
    prompt = "guest@manish-os ~ $ "
    size, adv = 13, 13 * CHAR_W
    y, t, css, lines = 64, 0.8, "", ""
    for i, (kind, text) in enumerate(script):
        n = len(text)
        per = 0.07 if kind == "cmd" else 0.018
        start, end = t, t + per * n
        s_pct, e_pct = 100 * start / total, 100 * end / total
        css += (f".l{i}{{animation:k{i} {total}s infinite;animation-timing-function:steps({n},end)}}"
                f"@keyframes k{i}{{0%,{s_pct:.2f}%{{clip-path:inset(0 100% 0 0)}}{e_pct:.2f}%,94%{{clip-path:inset(0 0 0 0)}}100%{{clip-path:inset(0 100% 0 0)}}}}")
        if kind == "cmd":
            lines += (f'<text x="20" y="{y}" font-family="{MONO}" font-size="{size}" xml:space="preserve">'
                      f'<tspan fill="{PINK}">guest@manish-os</tspan><tspan fill="{MUTED}"> ~ </tspan><tspan fill="{ORANGE}">$ </tspan>'
                      f'<tspan class="l{i}" fill="#fff">{esc(text)}</tspan></text>')
        else:
            color = EMERALD if kind == "ok" else TEXT
            lines += f'<text class="l{i}" x="20" y="{y}" font-family="{MONO}" font-size="{size}" fill="{color}">{esc(text)}</text>'
        t = end + (0.5 if kind == "cmd" else 0.12)
        y += 24
    lines += (f'<text x="20" y="{y}" font-family="{MONO}" font-size="{size}"><tspan fill="{PINK}">guest@manish-os</tspan>'
              f'<tspan fill="{MUTED}"> ~ </tspan><tspan fill="{ORANGE}">$ </tspan></text>'
              f'<rect class="caret" x="{20 + len(prompt) * adv:.1f}" y="{y - 12}" width="8" height="15" fill="{PINK}"/>')
    height = y + 26
    chrome = (f'<rect width="{W}" height="{height}" fill="#0a0612" stroke="{PINK}" stroke-opacity=".3"/>'
              f'<rect width="{W}" height="30" fill="{SURFACE}"/><rect y="30" width="{W}" height="1" fill="{PINK}" opacity=".3"/>'
              f'<circle cx="18" cy="15" r="5" fill="{PINK}"/><circle cx="36" cy="15" r="5" fill="{ORANGE}"/><circle cx="54" cy="15" r="5" fill="{EMERALD}"/>'
              f'<text x="{W / 2}" y="19" text-anchor="middle" font-family="{MONO}" font-size="11" letter-spacing="2" fill="{MUTED}">MANISH-OS v0.3.3 // TERMINAL</text>')
    return svg(W, height + 16, chrome + f'<g transform="translate(0,16)">{lines}</g>', "", css, "Animated terminal session")


def ticker():
    size, pad = 11.5, 22
    rows = [TECH[:len(TECH) // 2], TECH[len(TECH) // 2:]]
    body, defs = "", f'<clipPath id="tk"><rect width="{W}" height="72"/></clipPath>'
    for r, items in enumerate(rows):
        x, chips = 0.0, ""
        for name in items:
            w = len(name) * size * CHAR_W + pad
            chips += (f'<rect x="{x:.1f}" y="0" width="{w:.1f}" height="28" fill="{SURFACE}" stroke="{PINK if r == 0 else ORANGE}" stroke-opacity=".45"/>'
                      f'<text x="{x + w / 2:.1f}" y="18" text-anchor="middle" font-family="{MONO}" font-size="{size}" fill="{TEXT}">{esc(name)}</text>')
            x += w + 10
        loop = x
        frm, to = (0, -loop) if r == 0 else (-loop, 0)
        body += (f'<g transform="translate(0,{r * 38 + 4})"><g><animateTransform attributeName="transform" type="translate" '
                 f'from="{frm:.1f} 0" to="{to:.1f} 0" dur="{loop / 30:.0f}s" repeatCount="indefinite"/>{chips}'
                 f'<g transform="translate({loop:.1f},0)">{chips}</g></g></g>')
    fade = (f'<linearGradient id="fadeL" x1="0" x2="1"><stop offset="0" stop-color="{BG}"/><stop offset="1" stop-color="{BG}" stop-opacity="0"/></linearGradient>'
            f'<linearGradient id="fadeR" x1="1" x2="0"><stop offset="0" stop-color="{BG}"/><stop offset="1" stop-color="{BG}" stop-opacity="0"/></linearGradient>')
    body = (f'<rect width="{W}" height="72" fill="{BG}"/><g clip-path="url(#tk)">{body}</g>'
            f'<rect width="90" height="72" fill="url(#fadeL)"/><rect x="{W - 90}" width="90" height="72" fill="url(#fadeR)"/>')
    return svg(W, 72, body, defs + fade, "", "Scrolling technology stack")


def button(label, color, idx):
    w, h = 138, 44
    body = (
        f'<g {at(idx * .08)}><rect width="{w}" height="{h}" fill="{SURFACE}"/>'
        f'<rect x=".75" y=".75" width="{w - 1.5}" height="{h - 1.5}" fill="none" stroke="{color}" stroke-width="1.5"/>'
        f'<rect width="5" height="{h}" fill="{color}"/>'
        f'<text x="{w / 2 + 3}" y="{h / 2 + 4.5}" text-anchor="middle" font-family="{MONO}" font-size="12" font-weight="700" letter-spacing="1.5" fill="#fff">{label}</text></g>'
    )
    return svg(w, h, body, "", "", label)


def profile_card():
    """ASCII portrait that develops top to bottom beside a typed terminal profile."""
    rows = (ROOT / "portrait.txt").read_text(encoding="utf-8").splitlines()
    cols, lh, cw = len(rows[0]), 3.46, 2.08
    panel_w, panel_h, gap = 380, 480, 20
    px, py = (panel_w - cols * cw) / 2, 18
    dense, mid = set("@%#"), set("*+=-:")

    def tier(ch):
        return "#fdba74" if ch in dense else PINK if ch in mid else "#7a3b86"

    art = ""
    for ri, row in enumerate(rows):
        runs, cur, color = [], "", None
        for ch in row:
            c = tier(ch)
            if cur and c != color:
                runs.append((color, cur))
                cur = ""
            color, cur = c, cur + ch
        runs.append((color, cur))
        spans = "".join(f'<tspan fill="{c}">{esc(t)}</tspan>' for c, t in runs)
        art += (f'<text x="{px:.1f}" y="{py + (ri + 1) * lh:.1f}" textLength="{cols * cw:.1f}" lengthAdjust="spacing" '
                f'font-family="{MONO}" font-size="{lh:.2f}" xml:space="preserve">{spans}</text>')
    reveal = 3.4
    rx = panel_w + gap
    rw = W - rx
    role = "> AI Systems Architect | Full-Stack Engineer"
    n = len(role)
    body = (
        f'<rect width="{panel_w}" height="{panel_h}" fill="url(#gPanel)" stroke="{PINK}" stroke-opacity=".3"/>'
        f'<g class="develop">{art}</g>'
        f'<rect class="scanbar" width="{panel_w}" height="2" fill="{ORANGE}"/>'
        f'<g transform="translate({rx},0)">'
        f'<rect width="{rw}" height="{panel_h}" fill="{SURFACE}" stroke="{PINK}" stroke-opacity=".3"/>'
        f'<circle cx="20" cy="20" r="5" fill="{PINK}"/><circle cx="38" cy="20" r="5" fill="{ORANGE}"/><circle cx="56" cy="20" r="5" fill="{EMERALD}"/>'
        f'<text x="{rw / 2}" y="24" text-anchor="middle" font-family="{MONO}" font-size="11" letter-spacing="1.5" fill="{MUTED}">Manish-Desireddi@github:~</text>'
        f'<rect y="40" width="{rw}" height="1" fill="{PINK}" opacity=".3"/>'
        f'<text {at(.3)} x="32" y="92" font-family="{DISPLAY}" font-size="29" fill="#fff">Hi, I\'m Manish Desireddi</text>'
        f'<text class="typed" x="32" y="126" font-family="{MONO}" font-size="15" fill="{ORANGE}" style="animation-timing-function:steps({n},end)">{esc(role)}</text>'
        f'<g {at(2.5, "f")}><rect class="caret" x="{32 + n * 15 * CHAR_W + 3:.1f}" y="114" width="9" height="15" fill="{PINK}"/></g>'
    )
    y = 168
    for i, (key, val) in enumerate(PROFILE_DETAILS):
        body += (f'<g {at(2.0 + i * .14)}><rect x="32" y="{y - 11}" width="52" height="16" fill="{PINK}" fill-opacity=".12" stroke="{PINK}" stroke-opacity=".4"/>'
                 f'<text x="58" y="{y + 1}" text-anchor="middle" font-family="{MONO}" font-size="9.5" font-weight="700" letter-spacing="1" fill="{PINK}">{key}</text>'
                 f'<text x="96" y="{y + 1}" font-family="{MONO}" font-size="12" fill="{TEXT}">{esc(val)}</text></g>')
        y += 30
    body += f'<text {at(3.0, "f")} x="32" y="{y + 16}" font-family="{MONO}" font-size="11" font-weight="700" letter-spacing="3" fill="{MUTED}">TECHNOLOGIES</text>'
    body += chip_flow(PROFILE_TECH, 32, y + 30, rw - 64, 3.2)
    body += "</g>"
    defs = ('<linearGradient id="gPanel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#26104a"/>'
            '<stop offset=".6" stop-color="#14072e"/><stop offset="1" stop-color="#3a1038"/></linearGradient>')
    css = (
        f".develop{{animation:develop {reveal}s cubic-bezier(.45,0,.3,1) .3s both}}@keyframes develop{{from{{clip-path:inset(0 0 100% 0)}}}}"
        f".scanbar{{opacity:0;animation:scanbar {reveal}s cubic-bezier(.45,0,.3,1) .3s both}}"
        f"@keyframes scanbar{{0%{{opacity:1;transform:translateY(0)}}92%{{opacity:1}}100%{{opacity:0;transform:translateY({panel_h - 2}px)}}}}"
        ".typed{animation:typed 1.6s .9s both}@keyframes typed{from{clip-path:inset(0 100% 0 0)}}"
    )
    return svg(W, panel_h, body, defs, css, "Profile card: Manish Desireddi, AI Systems Architect, with ASCII portrait")


def main():
    for name, idx, title, sub in HEADERS:
        write(name, section_header(idx, title, sub))
    write("banner", banner())
    write("footer", footer())
    write("stat-tiles", stat_tiles())
    write("experience", experience())
    write("terminal", terminal())
    write("ticker", ticker())
    write("profile-card", profile_card())
    for i, p in enumerate(PROJECTS):
        write(f"cards/{p['name']}", card(p, 436, 276, i, .5))
    for i, c in enumerate(CAPABILITIES):
        write(f"cards/{c['name']}", card(c, 436, 232, i, .5))
    for i, (key, label, color) in enumerate(BUTTONS):
        write(f"buttons/{key}", button(label, color, i))
    print("static assets written to", OUT)


if __name__ == "__main__":
    main()
