# Countly — Word & Character Counter MVP

A responsive Flask web app that counts words, characters (with and without spaces), sentences, paragraphs, and estimated reading time.

## Files
- `main.py` — Flask application
- `templates/index.html` — responsive user interface
- `requirements.txt` — Python dependencies

## Run locally
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python main.py
```
Open http://127.0.0.1:8000

## Deployment
This is a standard Flask WSGI app. Use `main:app` as the WSGI application target if your host asks for one. The included `gunicorn` dependency can serve it with:
```bash
gunicorn --bind 0.0.0.0:8000 main:app
```
Check your hosting provider's required startup command and port configuration before deploying.
