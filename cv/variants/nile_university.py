"""Nile University, Center for Informatics Science (CIS): Research Assistant in Agentic AI (code CIS-AI-MER-01),
full-time 2 years + fully funded MSc. LinkedIn post, 1 Dec 2026. Apply: CV + cover letter to melmikaty@nu.edu.eg,
subject "CIS-AI-MER-01", deadline 15 Dec 2026.
Asks: AI research on multi-agent systems; LLM, RAG and GraphRAG components; build, test and deploy AI solutions;
academic research and publications.
Not claimed: GraphRAG / knowledge graphs (says he will learn it; hybrid retrieval is the closest work).
"""
from variants.general_llm import *  # noqa: F401,F403

FILE_STEM = "Ahmed_Dorra_CV_Nile_University"
TITLE = "AI Engineer & Researcher — Agentic AI, Multi-Agent LLM Systems & RAG (2 publications)"

COVER_LETTER = {
    "date": "1 December 2026",
    "to": ["Center for Informatics Science (CIS), Nile University",
           "Research Assistant in Agentic AI — CIS-AI-MER-01"],
    "greeting": "Dear Hiring Committee,",
    "paragraphs": [
        "I'm applying for the Research Assistant position in Agentic AI at the Center for Informatics Science. "
        "A funded project building LLM and multi-agent systems for use across the university, combined with an "
        "MSc, is exactly the path I want: research that ends in systems people actually use.",
        "Most of my recent work is in this area. I built a Shopping Assistant: a tool-calling LangGraph agent "
        "over a 12,730-product catalogue, with hybrid retrieval (PostgreSQL full-text plus pgvector, then "
        "reranking), long-term memory stored as typed facts in PostgreSQL, and a FastAPI service with Docker, "
        "104 automated tests and Prometheus and Grafana monitoring. I also designed a Research Assistant agent "
        "that answers questions over arXiv and the web with a self-correcting LangGraph workflow: it rewrites "
        "the query, grades the retrieved evidence and reflects on its draft before answering.",
        "I treat these systems as research problems, measured rather than demoed. On 127 labelled queries with "
        "95% confidence intervals, hybrid search found the right product in the top 10 for 72% of queries, "
        "against 41% for vector search alone. A code-graded agent evaluation, 12 tasks run 3 times each, showed "
        "a revised prompt passing 12 of 12 tasks instead of 7 with 29% fewer paid API calls. I haven't built "
        "GraphRAG yet; my retrieval work so far is hybrid search, and graph-based retrieval over structured "
        "university knowledge is the part of this project I'm most eager to learn.",
        "I have published two papers: fine-tuning Stable Diffusion with LoRA to generate 2D floor plans "
        "(Machine Graphics & Vision, 2025, with a colleague) and quantum denoising for brain-computer interfaces "
        "(Neurogenomics 2024). I also fine-tuned AraBERT to classify 77 Arabic banking intents (macro-F1 0.919) "
        "and served it as an ONNX model behind a monitored API, which is useful for an Arabic-speaking "
        "university. Since March 2026 I've been a teaching assistant, teaching Operating Systems to 700+ "
        "students and a starter MLOps course to about 500, and I mentor learners in the MLOps MENA community, "
        "so I'm used to academic work, writing clearly and supporting other researchers.",
        "I live in Giza, close to the campus, and I'm available to start immediately. Thank you for considering "
        "my application; I'd welcome the chance to discuss how I can contribute to the project.",
    ],
    "closing": "Sincerely,",
}
