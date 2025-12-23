# Brand Content Copilot

A feedback-aware Generative AI application that produces brand content using Google Gemini and logs structured evaluation data for quality and performance analysis.

This project focuses not just on content generation, but on how **real-world GenAI systems are evaluated, monitored, and improved using human feedback**.

---

## Features

- Gemini-powered brand content generation
- End-to-end latency tracking for every request
- Structured evaluation logging (JSON-based)
- Human feedback loop (👍 / 👎) per response
- Update-in-place evaluation records (no duplication)
- Clean, production-style project structure

---

## Why This Project Matters

Most Generative AI demos stop at *prompt → response*.

This project goes further by introducing:
- **Observability** (latency + metadata)
- **Evaluation contracts** (consistent schemas)
- **Human-in-the-loop feedback**
- **Future-ready design for analytics and LLMOps**

This mirrors how real GenAI products are built and monitored in production.

---

## 🗂️ Project Structure

```text
brand-content-copilot/
├── app/
│   ├── llm/
│   │   └── generator.py        # LLM interaction (Gemini)
│   ├── evaluation/
│   │   ├── record.py           # Evaluation schema
│   │   └── logger.py           # Logging & persistence
│   ├── ui/
│   └── main.py                 # Streamlit UI
├── data/
│   └── logs/                   # Runtime evaluation logs (ignored in git)
├── .env                        # API keys (ignored)
├── README.md
├── requirements.txt
└── pyproject.toml
```

---

## How It Works

- User submits a prompt through the UI

- Gemini generates brand content

- Latency and metadata are captured

- A structured evaluation record is saved

- User feedback (👍 / 👎) updates the same record

- Logs are stored for future analysis and monitoring

---

## Evaluation & Feedback

Each interaction generates a single evaluation record containing:

- Prompt and generated output

- Model name and latency

- Input/output length (cost proxy)

- Human feedback rating

This design enables future extensions such as:

- Analytics dashboards

- Prompt A/B testing

- Quality monitoring

- Cost optimization

---

## Environment Setup

Create a `.env` file in the project root:
```env
GEMINI_API_KEY=your_api_key_here
```
## Run the App

```bash
pip install -r requirements.txt
streamlit run app/main.py
```
## Notes

- Runtime logs are intentionally excluded from GitHub

- Token usage and cost are left optional for future expansion

- The architecture is designed to scale beyond a demo

---

## Created By

**Raghuramreddy Thirumlareddy**

Linkedin : https://www.linkedin.com/in/raghuram-genai/
