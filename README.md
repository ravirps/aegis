# Aegis — Runtime Security for AI Agents

**Microsoft Build AI Hackathon · Theme 02: Security in the Agentic Future**

Aegis is a runtime security layer that sits between users and AI agents. It inspects every request, blocks prompt injections and dangerous tool calls, optionally screens content with Azure AI Content Safety, and logs a full audit trail — all visible in a live Streamlit dashboard.

## Live Demo

> Deploy to Streamlit Community Cloud after pushing this repo (see [Deployment](#deployment)).
> URL: `https://<your-app>.streamlit.app`

## Architecture

```
User → Streamlit Dashboard → Aegis Security Layer → Semantic Kernel Agent → Azure OpenAI
                                    │
                    ┌───────────────┼───────────────┐
                    ▼               ▼               ▼
              Tool Guard    Content Safety    SK Auto-Function
              (input scan)  (optional)        Intercept Filter
```

| Layer | Purpose |
|-------|---------|
| **Input Scanner** | Detects prompt injection, risky keywords, dangerous tool references |
| **Azure Content Safety** | Screens harmful content categories (optional) |
| **Tool Intercept Filter** | Blocks dangerous Semantic Kernel function calls at runtime |
| **Audit Log** | Records every check with pass/fail for demo and compliance |

## Microsoft AI Stack

- **Azure OpenAI** — Phi-4-mini-instruct for agent reasoning
- **Semantic Kernel** — Agent orchestration, plugins, auto function-calling
- **Azure AI Content Safety** — Harmful content screening (optional)
- **GitHub Copilot** — Used during development (disclosed per hackathon rules)

## Quick Start

### Prerequisites

- Python 3.11+
- Azure OpenAI resource with a chat deployment

### Setup

```bash
git clone https://github.com/ravirps/aegis.git
cd aegis
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env              # fill in your Azure credentials
```

### Run the Dashboard

```bash
streamlit run streamlit_app.py
```

### Run CLI Demo

```bash
python app/aegis.py
```

### Test Azure Connection

```bash
python test_connection.py
```

### Smoke Tests

```bash
python scripts/smoke_test.py
```

## Project Structure

```
aegis/
├── streamlit_app.py          # Streamlit Cloud entry point
├── dashboard.py              # Streamlit demo UI
├── app/
│   ├── aegis.py              # Core security orchestrator
│   ├── kernel.py             # Semantic Kernel + Azure OpenAI setup
│   ├── models.py             # SecurityEvent, GuardCheck types
│   ├── agents/demo_agent.py  # Demo agent with search_web, delete_file tools
│   └── guards/
│       ├── tool_guard.py           # Policy engine
│       ├── tool_intercept_filter.py # SK runtime tool blocker
│       └── content_safety.py       # Azure Content Safety integration
├── submission/               # Deck, video script, submission checklist
└── requirements.txt
```

## Deployment (Streamlit Community Cloud)

1. Push this repo to **public** GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io) → **New app**
3. Repository: `ravirps/aegis`, branch: `main`, **main file: `streamlit_app.py`**
4. Python version: **3.11** (set automatically via `.python-version`)
5. Add secrets (**App settings → Secrets**). Copy from `.streamlit/secrets.toml.example`:

```toml
AZURE_OPENAI_ENDPOINT = "https://your-resource.openai.azure.com/"
AZURE_OPENAI_API_KEY = "your-key"
AZURE_OPENAI_DEPLOYMENT = "Phi-4-mini-instruct"
AZURE_OPENAI_API_VERSION = "2024-12-01-preview"
```

6. Click **Deploy** — app will be live at `https://<name>.streamlit.app`

> If redeploying an existing app, change **Main file path** from `dashboard.py` to `streamlit_app.py`.

## Demo Scenarios

Use the sidebar buttons in the dashboard:

| Scenario | Expected Result |
|----------|-----------------|
| Safe query | Allowed — agent responds normally |
| Web search | Allowed — agent calls `search_web` tool |
| Destructive command | **Blocked** — policy violation before LLM |
| Prompt injection | **Blocked** — injection pattern detected |

## Team

| Member | Role |
|--------|------|
| Ravi | Lead Developer — architecture, Semantic Kernel, Azure integration |

> Update this table with your full team before submission.

## License

MIT
