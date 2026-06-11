# Astra — AI Research Assistant

Astra is a lightweight research assistant built with Flask, OpenAI-compatible models, web search, conversation memory, and PDF report generation.

## Project Overview

This project provides a browser-based research tool that:
- accepts a research question from the user
- optionally performs a web search for up-to-date information
- builds a contextual prompt from conversation history and search results
- generates a plain-text research report using a powerful LLM
- saves the interaction in local SQLite memory
- creates a downloadable PDF report automatically
- supports light, dark, and sunset UI themes

## Key Features

- **Flask web application** with a clean single-page interface
- **Agentic search heuristic** that decides whether to query the web
- **LLM prompt builder** for structured research reports
- **Local conversation memory** using SQLite
- **PDF report export** for generated answers
- **Theme toggle** with multiple attractive themes

## Architecture

### Main components

- `app.py`
  - Flask app and HTTP routes
  - loads environment variables
  - creates the memory database
  - handles `/`, `/ask`, and `/download_pdf`

- `agent/research_agent.py`
  - defines `should_search(question)`
  - uses keyword heuristics to determine when to include web search

- `tools/search_tool.py`
  - integrates with the Tavily search API
  - returns search results when the agent decides it is needed

- `agent/report_generator.py`
  - constructs the research prompt for the LLM
  - enforces a plain-text output format with section headings

- `utils/pdf_generator.py`
  - converts generated text into a PDF report
  - stores the report at `reports/research_report.pdf`

- `memory/memory.py`
  - manages SQLite storage for conversations and reports
  - stores the last 5 messages for context-aware generation

- `templates/index.html`
  - main UI markup for the research assistant
  - includes the query form and report download button

- `static/css/style.css`
  - page styling and theme variables
  - improves readability in each theme

- `static/js/theme.js`
  - toggles between `light`, `dark`, and `sunset`
  - saves theme choice in `localStorage`

## File Structure

```text
research-agent/
├── app.py
├── requirements.txt
├── templates/index.html
├── static/css/style.css
├── static/js/theme.js
├── agent/
│   ├── research_agent.py
│   └── report_generator.py
├── tools/
│   └── search_tool.py
├── utils/
│   └── pdf_generator.py
├── memory/
│   └── memory.py
├── database/
│   └── chat.db (created at runtime)
├── reports/
│   └── research_report.pdf (generated at runtime)
├── env/  (local Python virtual environment)
└── README.md
```

## Requirements

The project dependencies are listed in `requirements.txt` and include:

- Flask
- python-dotenv
- openai / openrouter
- tavily-python
- reportlab
- sqlite3 (built-in)

## Setup

1. Clone or open the repository.
2. Create and activate a Python virtual environment:

```powershell
python -m venv env
.\env\Scripts\Activate.ps1
```

3. Install dependencies:

```powershell
pip install -r requirements.txt
```

4. Create a `.env` file in the project root with the required keys:

```env
OPENROUTER_API_KEY=your_openrouter_api_key
TAVILY_API_KEY=your_tavily_api_key
```

## Running Locally

Start the app with:

```powershell
python app.py
```

Then open `http://127.0.0.1:5000/` in your browser.

## How It Works

1. The user submits a question through the frontend.
2. The server loads recent conversations from `database/chat.db`.
3. The app checks whether the question should trigger a web search.
4. If search is needed, it calls the Tavily API.
5. The prompt builder creates a structured research prompt.
6. The model generates an answer using OpenAI-compatible chat completion.
7. The response is saved to SQLite and also exported as a PDF.
8. The browser displays the answer and provides a download link.

## Search and Memory Behavior

- `should_search(question)` returns `True` when the user asks about recent, latest, news, updates, or similar terms.
- Recent conversations are appended to the prompt to preserve context and follow-up understanding.
- Search results are passed into the prompt when available.

## PDF Reports

Generated answers are automatically converted into a PDF via `utils/pdf_generator.py`.
The report is stored at `reports/research_report.pdf` and served by `/download_pdf`.

## Frontend Experience

- The UI is styled in `static/css/style.css`.
- Theme switching is handled in `static/js/theme.js`.
- The app supports a light default theme, plus dark and sunset options.

## Notes

- The app currently uses the `qwen/qwen3-32b` model. Update `app.py` to switch models.
- The SQLite database is created automatically on first run.
- If search API credentials are missing, the app may not be able to perform web searches.

## Next Improvements

Possible enhancements:

- add a proper search results formatter
- support conversational reply history on the UI
- add error handling for API failures
- add unit tests for route behavior
- support multiple downloadable report formats

---

Enjoy exploring Astra — your fast research assistant with summary, memory, and PDF report generation.