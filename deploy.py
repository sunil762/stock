import os
from pathlib import Path

from fastapi.staticfiles import StaticFiles

secret = os.environ.get("APP_SECRET", "")
if len(secret) < 32:
    raise RuntimeError("Set a strong APP_SECRET before starting.")

from app import app

@app.get("/health")
def health():
    return {"status": "ok", "mode": "demo"}

web = Path(__file__).parent / "web"
index = web / "index.html"
html = index.read_text(encoding="utf-8")
notice = '<div style="padding:12px;background:#fff3cd;color:#322600;text-align:center">DEMO ONLY: Predictions are random, not trading signals. Do not upload private data.</div>'
index.write_text(html.replace('<body>', '<body>' + notice, 1), encoding="utf-8")
app.mount("/", StaticFiles(directory=web, html=True), name="frontend")
