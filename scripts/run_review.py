from src.agent.reviewer import review_diff

SAMPLE_DIFF = """diff --git a/app/config.py b/app/config.py
--- a/app/config.py
+++ b/app/config.py
+API_KEY = "AIzaSyFakeHardcodedKeyForTesting"
+PUBLIC_ENDPOINT = "/api/v1/admin/users"
"""

if __name__ == "__main__":
    result = review_diff(SAMPLE_DIFF, spec_text="Admin endpoints must require auth.")
    print(result.model_dump_json(indent=2))
