# Spec Diff Agent

A hackathon project for **Build the future with the Gemini API** (focus area: *The future of work*). It reviews code/config diffs against compliance rules and spec requirements using real runtime Gemini API calls, returning structured findings and a suggested unified diff patch.

## Quickstart (Local)
1. Create and activate a virtual environment, then install dependencies:
   `python -m venv .venv` -> `.\.venv\Scripts\Activate.ps1` -> `pip install -r requirements.txt`
2. Add your API key to a local `.env` file (never commit `.env`):
   `GEMINI_API_KEY=your_key_here`
3. Run the smoke test or sample review:
   `python .\scripts\smoke_test.py`
   `python -m scripts.run_review`
4. Start the web app:
   `uvicorn app:app --reload`

## Runtime & Attribution
- Runtime Gemini API: Every review calls the Gemini API at runtime via `google-genai` with structured JSON output (`pydantic`); responses are not mocked or pre-baked.
- Original vs. Starter Work: Built solo during the hackathon window (`spec-diff-agent`), using standard open-source libraries (`google-genai`, `python-dotenv`, `pydantic`, `fastapi`, `uvicorn`) with no prior project code reused.

## Live Demo
- **Public Web App (no login or paywall):** `https://YOUR-SERVICE-NAME.onrender.com`
- *Note on Free tier:* The first request after a period of inactivity can take ~30–60 seconds to wake up.

## How a Non-Technical Reviewer Can Test It
Think of **Spec Diff Agent** as a spellchecker for code changes and company rules. No coding or API key is required to try the hosted version:

1. Open the **Live Demo** link above in a browser (an incognito/private window works best).
2. If the page takes a moment to load, wait up to a minute for the service to wake up.
3. Keep the sample code change and compliance rules—or paste your own—and click **Review Diff**.
4. Read the result:
   - **Status & Summary:** Whether the change looks safe or `needs_changes`.
   - **Findings:** Which rule was broken, how severe it is, and where.
   - **Suggested Patch:** A draft fix you can inspect.
5. *(Optional)* Try both a risky change (like a hardcoded API key or open admin route) and a clean change to compare outputs.

## Live Demo
- **Public Web App (no login or paywall):** https://spec-diff-agent.onrender.com/
- *Note on Free tier:* The first request after a period of inactivity can take ~30–60 seconds to wake up.

## How a Non-Technical Reviewer Can Test It
Think of **Spec Diff Agent** as a spellchecker for code changes and company rules. No coding or API key is required to try the hosted version:

1. Open the **Live Demo** link above in a browser (an incognito/private window works best).
2. If the page takes a moment to load, wait up to a minute for the service to wake up.
3. Keep the sample code change and compliance rules—or paste your own—and click **Review Diff**.
4. Read the result:
   - **Status & Summary:** Whether the change looks safe or `needs_changes`.
   - **Findings:** Which rule was broken, how severe it is, and where.
   - **Suggested Patch:** A draft fix you can inspect.
5. *(Optional)* Try both a risky change (like a hardcoded API key or open admin route) and a clean change to compare outputs.
