import json
import os
import time
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import BaseModel, Field

load_dotenv()

DEFAULT_RULES_PATH = Path(__file__).resolve().parents[1] / "rules" / "default_rules.md"


class Finding(BaseModel):
    rule: str
    severity: str = Field(description="low, medium, or high")
    file_or_line: str
    explanation: str


class ReviewResult(BaseModel):
    status: str = Field(description="pass or needs_changes")
    summary: str
    findings: list[Finding]
    suggested_patch: str = Field(description="Unified diff patch or empty string if none needed")


def load_rules(rules_path: Path = DEFAULT_RULES_PATH) -> str:
    return rules_path.read_text(encoding="utf-8")


def review_diff(diff_text: str, spec_text: str = "", model: str = "gemini-3.5-flash-lite") -> ReviewResult:
    assert os.environ.get("GEMINI_API_KEY"), "Set GEMINI_API_KEY in .env first"
    client = genai.Client()
    rules_text = load_rules()

    prompt = f"""You are a strict code & compliance reviewer for a hackathon demo.
Evaluate the DIFF against the DEFAULT RULES and OPTIONAL SPEC.
Do not invent facts not in the diff.

DEFAULT RULES:
{rules_text}

OPTIONAL SPEC:
{spec_text or "(none provided)"}

DIFF:
{diff_text}
"""

    last_error: Exception | None = None
    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model=model,
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    response_schema=ReviewResult,
                    temperature=0.2,
                ),
            )
            return ReviewResult.model_validate(json.loads(response.text))
        except Exception as exc:
            last_error = exc
            if "429" in str(exc) and attempt < 2:
                time.sleep(2 ** attempt)
                continue
            raise

    raise RuntimeError(f"Gemini review failed: {last_error}")
