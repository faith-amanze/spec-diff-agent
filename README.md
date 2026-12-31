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
