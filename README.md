# AI Knowledge Assistant

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square) ![NLP](https://img.shields.io/badge/NLP-5965A8?style=flat-square) [![CI](https://github.com/nanarii1/ai-knowledge-assistant/actions/workflows/test.yml/badge.svg)](https://github.com/nanarii1/ai-knowledge-assistant/actions/workflows/test.yml)

![Retrieval evaluation of 10 fictional questions](media/evaluation.jpg)

A retrieval-first question answering prototype for internal knowledge bases: find relevant passages, provide source references, and optionally generate a natural-language answer using a local language model.

**Python · NLP · TF-IDF · cosine similarity · retrieval-augmented generation (optional)**

## How it works

```mermaid
flowchart LR
  Docs[Markdown documents] --> Index[TF-IDF index]
  Question --> Retrieve[Cosine similarity]
  Index --> Retrieve
  Retrieve --> Extract[Answer + source citations]
  Extract --> LocalLLM[Optional local generation]
```

The default mode is fully offline and extractive. The index tokenizes paragraphs, computes inverse document frequency, normalizes vectors, and ranks passages by cosine similarity. Low-relevance questions return an explicit no-answer result. Scores are similarity values, not probabilities.


### Retrieval evaluation

Run `python evaluate.py` to evaluate the labeled fictional dataset. The current 10-case baseline returned top-1 accuracy 100%, recall@3 for known answers 100%, and abstention for unknown questions 100%. This deliberately small, hand-written test is not evidence of general accuracy; real evaluation should use a broader, held-out corpus and difficult synonym cases. [Results](evaluation.json).

## Quick start

Python 3.10+; no third-party package required.

```bash
python assistant.py "How do I activate my health plan?"
python assistant.py "What is required for multi-factor authentication?"
python assistant.py "astronomy planets"
python -m unittest discover -s tests -v
```

Sample output references `benefits.md#p2` and includes the 30-day activation policy. The included policies describe a fictional organization.

Optional: install and start Ollama locally and supply the name of an already installed model:

```bash
python assistant.py "What do I do on my first day?" --ollama-model llama3.2
```

## Trade-offs

Unlike a trained semantic embedding model, lexical TF-IDF may miss synonyms. Optional model responses may hallucinate, even when citation IDs are valid. The fallback is extractive when generation is unavailable or lacks valid references. No remote service is contacted in default mode; do not ingest confidential files. This is a small demonstration, not an enterprise access-controlled assistant.

**Portfolio note:** independent learning project for Mariana Bernardes, initially developed with AI assistance for review and practice. No employer data or code is used.

**PT-BR:** assistente de conhecimento com busca textual, referências das fontes e geração local opcional.
