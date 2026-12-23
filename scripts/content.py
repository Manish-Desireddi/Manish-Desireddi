"""Copy for the rendered assets. Condensed from the portfolio's src/data/portfolioData.js (v0.6.0)."""

CHAPTERS = [
    ("about", "01", "IDENTITY", "Agents, inference engines and the products around them"),
    ("experience", "02", "WHERE I'VE SHIPPED", "Eleven months of production automation at Nokia"),
    ("projects", "03", "ENGINEERED TO SCALE", "Six systems, from bare metal to storefront"),
    ("open-source", "04", "UPSTREAM", "Merged pull requests in public repositories"),
    ("architecture", "05", "CORE CAPABILITIES", "Six domains, each with something shipped behind it"),
    ("leadership", "06", "COMMAND & OPERATIONS", "Student leadership, teaching and live production"),
    ("certifications", "07", "CREDENTIALS", "Ten certifications, each one verifiable"),
    ("telemetry", "08", "LIVE ACTIVITY", "Pulled from the GitHub API every hour"),
    ("contact", "09", "GET IN TOUCH", "Open to AI and software engineering roles"),
]

STATS = [("11 Mos", "EXPERIENCE", "Nokia"), ("6", "PROJECTS", "Showcased"),
         ("2", "UPSTREAM", "Merged PRs"), ("10", "CREDENTIALS", "Certifications")]

FILE_ROWS = [
    ("DOMAIN", "AI / Software Engineering"),
    ("DEGREE", "B.Tech AI & Data Science"),
    ("SCHOOL", "KL University, CGPA 8.65"),
    ("FIELD OPS", "Nokia · 11 months"),
    ("BASE", "Hyderabad, IN"),
    ("STACK", "Python, C++, CUDA, LangGraph, React"),
]

EXPERIENCE_POINTS = [
    "Built ML components for a UI self-healing proof of concept and a predictive load model that simulates high-stress network conditions.",
    "Automated ~80 repetitive UI workflows with Python and Selenium inside a strict 4 GB memory limit, plus sanity suites for cell-building modules.",
    "Built Airflow ETL pipelines that turn raw performance logs into JSON via Druid SQL over SSH, and flag missing KPI records at 15-minute, hourly and daily intervals.",
    "Replaced static XML with dynamic, RAML-compliant base-station configuration and automatic master-node discovery.",
    "Wrote module_analyser to consolidate DAG execution logs into CSV and Excel reports, wired into Jenkins and Robot Framework.",
    "Built Grafana dashboards for AI metrics, execution times and database health on live Elasticsearch telemetry.",
]

PROJECTS = [
    dict(id="subq", status="OPEN SOURCE", title="Sub-Quadratic Audio Transformer",
         desc="A lock-free O(N) linear attention engine for infinite audio streams, written in C++ with custom CUDA/HIP macros and exact PyTorch integration.",
         metrics=[("O(1)", "Memory"), (">200k tok/s", "Throughput"), ("<256 MB", "VRAM")],
         tags="C++ / CUDA / PyTorch / PyBind11 / CMake"),
    dict(id="eta", status="LIVE", title="Cascade-ETA Delay Engine",
         desc="Multi-stage freight ETA and delay propagation with chained LightGBM quantile models, a calibrated SLA breach classifier and a what-if simulator.",
         metrics=[("-32.4%", "Stage-1 MAE"), ("0.984", "ROC-AUC"), ("0.086", "Brier")],
         tags="LightGBM / TreeSHAP / DuckDB / Polars / FastAPI"),
    dict(id="3d", status="IN TRAINING", title="Text to 3D Generative AI",
         desc="Text-conditioned 3D asset generation: LoRA adapters on tight VRAM budgets, GAN geometry on ShapeNet and a local FAISS retrieval pipeline.",
         metrics=[("7B", "Parameters"), ("ShapeNet", "Dataset"), ("LoRA + GAN", "Method")],
         tags="Deep Learning / LoRA / GANs / FAISS / RAG"),
    dict(id="commerce", status="LIVE", title="Agentic Commerce Platform",
         desc="Negotiator, Critic and Resolution Planner agents on LangGraph handle dynamic pricing, semantic search and returns over JSON-RPC.",
         metrics=[("15", "Active agents"), ("JSON-RPC", "Protocol"), ("FAISS + PG", "Dual RAG")],
         tags="LangGraph / FAISS / Redis / Celery / Next.js"),
    dict(id="healing", status="COMMERCIAL", title="Self-Healing UI Automation",
         desc="Catches failed Selenium lookups, matches them against a DOM baseline with ONNX embeddings and rewrites the broken script on disk.",
         metrics=[("7", "Scoring factors"), ("ONNX", "Backend"), ("BM25", "Fallback")],
         tags="Python / Selenium / ONNX / FAISS / XPath"),
    dict(id="aura", status="WINDOWS v1.0.0", title="Aura Agentic OS",
         desc="A native Windows 11 assistant with LangGraph agents, hybrid RAG memory, vision Q&A behind human approval and a voice-reactive 3D globe.",
         metrics=[("Hybrid RAG", "Memory"), ("React 19", "Interface"), ("Edge Neural", "Voice")],
         tags="LangGraph / FastAPI / ChromaDB / PyWebView"),
]

PULL_REQUESTS = [
    dict(id="moler", repo="nokia-steward/moler", num="#626", title="final_bandwidth and total_transfer helpers for Iperf2",
         desc="Two accessors return iperf's final bandwidth and transfer in any requested unit. Review moved conversion into a shared helper and added iperf3.",
         add=345, rem=0, files=6, commits=3, opened="10 Dec", merged="15 Dec 2026", days=5),
    dict(id="pysnc", repo="ServiceNow/PySNC", num="#148", title="LIKE instead of CONTAINS in get_link_list",
         desc="List links used an operator the ServiceNow list UI rejects. Operator aliasing now lives on the query conditions, with offline tests.",
         add=58, rem=19, files=5, commits=2, opened="8 Dec", merged="12 Dec 2026", days=4),
]

CAPABILITIES = [
    dict(id="agentic", cat="AUTONOMOUS ARCHITECTURE", title="Agentic AI & Orchestration",
         desc="LangGraph state graphs and ReAct planning loops with tool routers, hybrid retrieval and auditable policy checks.",
         proof="5-agent LangGraph council running Aura; hybrid retrieval over 10,000+ SKUs in Agentic Commerce"),
    dict(id="inference", cat="NEURAL INFERENCE", title="High-Performance AI Systems",
         desc="Sub-quadratic attention and bare-metal C++ kernels, cross-compiled to NVIDIA and AMD hardware.",
         proof="O(1)-memory causal attention at >200k tok/s under a 256 MB VRAM limit"),
    dict(id="predictive", cat="APPLIED MACHINE LEARNING", title="Predictive Modelling",
         desc="Chained gradient boosting, calibrated risk classifiers and SHAP attribution in operational terms.",
         proof="32.4% lower Stage-1 MAE and a 0.984 ROC-AUC breach classifier in CascadeETA"),
    dict(id="testing", cat="QUALITY ENGINEERING", title="Self-Healing Test Automation",
         desc="UI automation that repairs its own broken locators, integrated with Jenkins and Robot Framework.",
         proof="~80 network UI scenarios automated at Nokia within a 4 GB memory limit"),
    dict(id="data", cat="DATA INFRASTRUCTURE", title="Pipelines & Observability",
         desc="Airflow ETL from raw performance logs to structured telemetry, with Elasticsearch and Grafana.",
         proof="KPI gaps tracked at 15-minute, hourly and daily intervals for Nokia performance runs"),
    dict(id="fullstack", cat="FULL-STACK SYSTEMS", title="Web & Desktop Products",
         desc="React front ends, FastAPI back ends, real-time audio streaming and native PyWebView shells.",
         proof="Aura desktop OS: first paint under 100 ms, first voice token under 1.5 s"),
]

TAPE = [["Python", "C++", "CUDA", "ROCm", "PyTorch", "LangGraph", "LangChain", "HuggingFace", "LoRA", "RAG", "LightGBM", "ONNX", "OpenCV"],
        ["React", "Next.js", "FastAPI", "TypeScript", "PostgreSQL", "Redis", "Celery", "Docker", "Kubernetes", "Apache Airflow", "Elasticsearch", "Grafana", "Jenkins", "Selenium"]]

CREDITS = [
    ("DIRECTED & ENGINEERED BY", "Manish Desireddi"),
    ("ON SCREEN", "Artwork from the portfolio"),
    ("LIVE DATA", "GitHub GraphQL API"),
    ("TYPOGRAPHY", "Archivo Black · Oswald · Inter"),
    ("UPSTREAM WITH", "moler · PySNC"),
    ("FILMED ON LOCATION IN", "your browser"),
]

BUTTONS = [("portfolio", "PORTFOLIO"), ("resume", "RESUME"), ("email", "EMAIL"), ("linkedin", "LINKEDIN"), ("huggingface", "HUGGING FACE")]
