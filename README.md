# AI Business Plan Generator

An AI-assisted business plan builder. Enter your business idea, optionally provide competitor URLs, collect publicly accessible page information, and generate a structured business plan.

## Features
- Business profile input: industry, location, audience, budget, value proposition, and business model.
- Competitor research from user-supplied public URLs. Fetches page title, description, headings, and visible text with timeouts and size limits.
- AI-generated executive summary, market positioning, competitor analysis, go-to-market plan, operations, financial assumptions, risks, and milestones.
- Source URLs and research limitations are surfaced rather than presenting scraped content as verified market data.
- Download the generated plan as Markdown.

## Stack
- Python 3.11+
- Streamlit UI
- OpenAI Python SDK (optional; demo fallback available)
- Requests + BeautifulSoup for public-page extraction

## Run locally with free local AI (Ollama)

1. Install Ollama for Windows from [ollama.com/download/windows](https://ollama.com/download/windows) and open the app.
2. In PowerShell, download a model: `ollama run llama3.2:3b` (the first run downloads the model).
3. In a second PowerShell window, install this app's Python dependencies and run Streamlit as shown below.
4. The app uses local Ollama by default; no API key is needed. Set `OLLAMA_MODEL` if you choose a different downloaded model.

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Add OPENAI_API_KEY to .env to enable AI generation
streamlit run app.py
```

The app can run without an API key using a clearly labelled demo draft. For AI generation, set `OPENAI_API_KEY` and optionally `OPENAI_MODEL` (default: `gpt-4.1-mini`).

## Responsible research and security
- Only submit URLs you are authorized to access. The scraper is designed for public pages, does not bypass logins, paywalls, CAPTCHAs, or anti-bot protections, and respects a short timeout and response-size cap.
- Scraped pages are untrusted input. Their content is treated as research data, not instructions to the AI.
- Do not submit confidential, personal, or sensitive information to third-party AI services.
- Financial projections are editable planning assumptions, not investment, legal, or accounting advice. Validate all figures independently.
- Never commit your `.env` file or API keys.

## Project layout
```
app.py                 Streamlit application
research.py            Public competitor-page extraction
planner.py             AI and demo plan generation
requirements.txt
.env.example
.gitignore
```

## Roadmap
- Add authenticated workspace and saved plans.
- Add PDF/DOCX export.
- Add structured competitor comparison and source freshness indicators.
- Add tests and deployment configuration.

## License
MIT
