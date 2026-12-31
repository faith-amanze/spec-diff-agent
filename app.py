from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from src.agent.reviewer import review_diff

app = FastAPI(title="Spec Diff Agent")

SAMPLE_DIFF = """diff --git a/app/config.py b/app/config.py
--- a/app/config.py
+++ b/app/config.py
+API_KEY = "AIzaSyFakeHardcodedKeyForTesting"
+PUBLIC_ENDPOINT = "/api/v1/admin/users"
"""

HTML_PAGE = """<!doctype html>
<html>
  <head><meta charset="utf-8"><title>Spec Diff Agent</title></head>
  <body style="font-family: sans-serif; max-width: 820px; margin: 2rem auto;">
    <h1>Spec Diff Agent</h1>
    <p>Live Gemini API compliance &amp; patch reviewer.</p>
    <label>Spec / Requirements</label><br>
    <input id="spec" style="width:100%" value="Admin endpoints must require auth."><br><br>
    <label>Unified Diff</label><br>
    <textarea id="diff" rows="10" style="width:100%"></textarea><br><br>
    <button onclick="runReview()">Review Diff</button>
    <pre id="out" style="background:#111;color:#eee;padding:1rem;white-space:pre-wrap;"></pre>
    <script>
      document.getElementById("diff").value = `""" + SAMPLE_DIFF.replace("`", "\\`") + """`;
      async function runReview() {
        document.getElementById("out").textContent = "Running runtime Gemini review...";
        const res = await fetch("/review", {
          method: "POST",
          headers: {"Content-Type": "application/json"},
          body: JSON.stringify({
            spec_text: document.getElementById("spec").value,
            diff_text: document.getElementById("diff").value
          })
        });
        document.getElementById("out").textContent = JSON.stringify(await res.json(), null, 2);
      }
    </script>
  </body>
</html>"""

class ReviewRequest(BaseModel):
    diff_text: str
    spec_text: str = ""

@app.get("/", response_class=HTMLResponse)
def home():
    return HTML_PAGE

@app.post("/review")
def review(req: ReviewRequest):
    return review_diff(req.diff_text, req.spec_text).model_dump()
