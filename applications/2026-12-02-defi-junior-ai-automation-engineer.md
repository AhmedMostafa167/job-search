# Junior AI Automation Engineer — DEFI (Technology team)

- **Location:** Egypt (not stated in the post)
- **Level:** Junior / fresh graduates
- **Source:** LinkedIn post by Mohanad Sayed, Senior Talent Acquisition Partner (2 Dec 2026, in Arabic; screenshot from Ahmed)
- **CV:** `Ahmed_Dorra_CV_DEFI.pdf` (variant `cv/variants/defi.py`)
- **Tracker id:** `2026-12-02-defi-junior-ai-automation-engineer` (priority #1)

## Verdict
**Apply: strong fit.** It's a junior role, and every requirement is something you've built: Python, REST APIs, JSON and databases (FastAPI + PostgreSQL), LLMs and prompt engineering, AI agents and workflow automation (LangGraph), plus LangChain and the OpenAI API as a bonus. Only gap: **n8n** (listed as a nice-to-have; don't claim it).

## Company check
DEFI, defi.com.eg (Egyptian `.eg` domain; the site sits behind a bot check, so it couldn't be read automatically). The post comes from their talent-acquisition partner, and the email is on the company domain. No fees asked. Look the company up on LinkedIn before the interview.

## How to apply
Email **careers@defi.com.eg** from **ahmed.dorra.ml@gmail.com**
- **Subject:** `Junior AI Automation Engineer — Ahmed Dorra` (the post doesn't specify one)
- **Attach:** `Ahmed_Dorra_CV_DEFI.pdf`

## Email
```
Dear DEFI Hiring Team,

I'm applying for the Junior AI Automation Engineer position in your Technology team (shared by Mohanad Sayed on LinkedIn). My CV is attached.

I build AI agents and automated workflows in Python. My main project is a LangGraph agent served through a FastAPI REST API on PostgreSQL: it calls tools, searches a 12,730-product catalogue, remembers each customer's preferences, and is covered by 104 automated tests. I measure what I build: a code-graded evaluation showed a revised prompt passing 12 of 12 tasks instead of 7 with 29% fewer paid API calls. I've worked with LangChain, LangGraph and the OpenAI, Anthropic, Groq and Cohere APIs, and I teach Computer Science to 700+ students as a teaching assistant.

I'm based in Giza and available to start immediately.

Code: github.com/AhmedMostafa167
Portfolio: ahmedmostafa167.github.io

Best regards,
Ahmed Dorra
+20 100 614 8440
ahmed.dorra.ml@gmail.com
```

## Interview prep
- **REST + JSON:** explain one FastAPI endpoint in your project end to end (request model, validation with Pydantic, DB query, JSON response, error codes).
- **Agents vs. workflows:** when a fixed workflow is better than an autonomous agent (reliability, cost); your v3 fix (price limits moved into the search tool) is a good story.
- **Prompt engineering:** prompt versions v1→v3 measured with the 12×3 evaluation; structured output with Pydantic.
- **n8n:** say you haven't used it, but you've built the same flows in code (triggers → API calls → LLM step → database), and you'd pick it up quickly.
- **Databases:** PostgreSQL schema for typed memory facts, the HNSW index (35 ms → 3.1 ms).

## Original post (translated from Arabic)
> Opportunity for fresh graduates in AI. We need a Junior AI Automation Engineer in our Technology team, working on AI solutions that actually work, not just experiments. If you're early in your career and passionate about AI agents and workflow automation, this is your place.
>
> Requirements:
> - Good knowledge of Python
> - Basic understanding of REST APIs, JSON and databases
> - Familiarity with AI, LLMs and prompt engineering
> - Passion for AI agents and workflow automation
> - Experience with LangChain, n8n or OpenAI APIs is a plus (not required)
>
> Level: Junior
> Send your CV to: careers@defi.com.eg
