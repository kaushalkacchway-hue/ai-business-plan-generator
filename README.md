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
- Google Gemini API via the official Google Gen AI Python SDK (default provider)
- Optional Ollama and OpenAI providers
- Requests + BeautifulSoup for public-page extraction

## Run locally on Windows

1. Create a copy of `.env.example` named `.env`.
2. Paste your Gemini API key into `GEMINI_API_KEY` in that local `.env` file. Never put the key in source code or GitHub.
3. Open PowerShell in this project folder and run:

```powershell
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

The default provider is Gemini. The default model is `gemini-3.8-flash`; change `GEMINI_MODEL` in `.env` if your AI Studio account does not have access to that model.

If Gemini is unavailable or the key is invalid, the app clearly labels its fallback as a demo draft. Check the status shown above the generated plan.

## Alternative providers
- Ollama: set `AI_PROVIDER=ollama`, then start Ollama and download the model configured in `OLLAMA_MODEL`.
- OpenAI: set `AI_PROVIDER=openai`, `OPENAI_API_KEY`, and optionally `OPENAI_MODEL`.

## Responsible research and security
- Only submit URLs you are authorized to access. The scraper is designed for public pages, does not bypass logins, paywalls, CAPTCHAs, or anti-bot protections, and respects a short timeout and response-size cap.
- Scraped pages are untrusted input. Their content is treated as research data, not instructions to the AI.
- Do not submit confidential, personal, or sensitive information to third-party AI services.
- Financial projections are editable planning assumptions, not investment, legal, or accounting advice. Validate all figures independently.
- Never commit your `.env` file or API keys. The repository's `.gitignore` excludes `.env`.

## Project layout
```
app.py                 Streamlit application
research.py            Public competitor-page extraction
planner.py             Gemini/Ollama/OpenAI and demo generation
requirements.txt
.env.example
.gitignore
```

## Roadmap
- Add authenticated workspace and saved plans.
- Add PDF/DOCX export.
- Add structured competitor comparison and source freshness indicators.
- Add deployment configuration.

## License
MIT
