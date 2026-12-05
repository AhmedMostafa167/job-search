# Mid-Level AI Engineer (Computer Vision & NLP), project contract — AL Master Technology

- **Location:** Cairo (on-site) · fixed-term, project-based contract (two projects)
- **Source:** LinkedIn (listed as "Computer Vision Engineer"), screenshots from Ahmed, 4 Dec 2026 · **Easy Apply**
- **CV:** `Ahmed_Dorra_CV_AL_Master.pdf` (variant `cv/variants/al_master.py`)
- **Tracker id:** `2026-12-04-al-master-ai-engineer-cv-nlp`

## Verdict
**Backup (stretch).** Half of it fits you well: self-hosted models only, ONNX inference optimisation, FastAPI/Docker model APIs, evaluation and documentation, English and Arabic, and Arabic NLP as a preferred skill. But **computer vision is the main work**: object detection, OCR and YOLO, plus 2–4 years. You can't claim any of those, so the CV leads with your local Arabic NLP model and its ONNX optimisation. Apply for the practice; expect CV questions in the technical discussion.

## Company check
AL Master Technology: Egyptian agency (websites, apps, AI and SEO for Egypt, Saudi Arabia and the Gulf). LinkedIn post with clear scope and a technical screening step. No fees asked.

## How to apply
LinkedIn **Easy Apply** → upload `Ahmed_Dorra_CV_AL_Master.pdf` → add GitHub and portfolio links → paste the paragraph below where they ask their question (or in the cover-letter field).

## Answer to their question (paste)
```
My Arabic banking-intent classifier is a fine-tuned AraBERT model (77 intents, macro-F1 0.919) that runs fully locally, with no external AI API. The constraint was CPU-only serving in a small container: with PyTorch, the image was 2.26 GB and median latency 670 ms. I exported the model to ONNX in fp16 and served it with ONNX Runtime behind FastAPI, removing PyTorch from the runtime image. The image shrank to 0.95 GB (58% smaller) and median latency fell to 530 ms (21% faster), measured with Locust load tests, with Prometheus/Grafana monitoring and a drift alert. In my shopping-assistant RAG system, an HNSW index cut median vector-search latency from 35 ms to 3.1 ms, and a revised agent prompt cut paid reranking calls by 29%.

Code: github.com/AhmedMostafa167/arabic_banking_intent · github.com/AhmedMostafa167 · Portfolio: ahmedmostafa167.github.io
```

## Interview prep
- **Be honest:** no production computer vision, OCR or YOLO yet. Bring your ONNX workflow, evaluation discipline and Arabic NLP instead.
- **Inference optimisation:** fp16 vs int8 quantization (dynamic/static), ONNX Runtime execution providers, batching, why removing PyTorch shrinks the image; TensorRT/OpenVINO as next steps.
- **Local LLMs:** how you'd self-host a small model (vLLM, llama.cpp/GGUF quantization) for the NLP part.
- **Quick win before the interview:** export a pretrained YOLO or PaddleOCR model to ONNX and benchmark it on CPU. It's a one-evening project that gives you real CV numbers to talk about.

## Original post (summary of the screenshots)
> Mid-Level AI Engineer (Computer Vision & NLP), project-based contract. AL Master Technology delivers websites, mobile apps, custom systems, AI solutions and SEO across Egypt, Saudi Arabia and the Gulf. Own the end-to-end AI lifecycle for two projects: architecture, training, local inference optimisation and API handoff. Computer vision (image/video analysis, object detection, OCR) is the primary foundation, with NLP integrated into multi-modal pipelines; self-hosted local models, no third-party cloud AI APIs. Work with the Software Project Manager and the Backend team.
> Responsibilities: train/fine-tune/validate custom CV models (object detection, image/video, OCR); integrate NLP; design for local/on-premise execution; expose models as FastAPI/REST/gRPC APIs; optimise latency, memory and hardware use (quantization, pruning, ONNX, TensorRT, OpenVINO); evaluation benchmarks, edge-case tests, reproducible docs; collaborate on integration.
> Required: 2–4 years building and deploying production AI/ML with strong CV (YOLO, OpenCV, PyTorch/TensorFlow, OCR engines); solid NLP (text extraction, classification, embeddings, lightweight local LMs) and CV+NLP workflows; proven local/self-hosted deployment and inference optimisation (ONNX, TensorRT, quantization, GPU/CPU); strong Python, containerised production APIs (FastAPI, Flask, Docker); documentation and milestone discipline; good English and Arabic. Preferred: Arabic OCR or Arabic NLP pipelines; optimising vision and language models for constrained environments; prior contract/agency AI projects.
> How to apply: send CV and GitHub/portfolio links with a short paragraph: describe a local CV or NLP model you built and optimised for production, the hardware constraints, how you reduced latency or compute cost, and the exact performance gains. Shortlisted candidates get a technical discussion before contract finalisation.
> Requirements added by the poster: 2+ years CV, 1+ year NLP, 2+ years AI.
