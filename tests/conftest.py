"""Make backend modules importable both as `backend.x` and as `x`.

The backend uses flat imports (e.g. `from prompts import ...`) because it
is started from inside the backend folder (`cd backend && python main.py`).
"""
import os
import sys

# Tests must never reach OpenAI or use a real key. The app falls back to its
# built-in plan and scores when a call fails.
os.environ["OPENAI_API_KEY"] = "test-key"
os.environ["OPENAI_BASE_URL"] = "http://127.0.0.1:9"

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for path in (ROOT, os.path.join(ROOT, "backend")):
    if path not in sys.path:
        sys.path.insert(0, path)
