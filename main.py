from flask import Flask, render_template, request
import re

app = Flask(__name__)

def analyze_text(text: str) -> dict:
    words = re.findall(r"\b[\w’'-]+\b", text, flags=re.UNICODE)
    sentences = re.findall(r"[.!?]+(?:\s|$)", text)
    paragraphs = [p for p in re.split(r"\n\s*\n", text.strip()) if p.strip()] if text.strip() else []

    return {
        "words": len(words),
        "characters": len(text),
        "characters_no_spaces": len(re.sub(r"\s", "", text)),
        "sentences": len(sentences),
        "paragraphs": len(paragraphs),
        "reading_time": max(1, round(len(words) / 200)) if words else 0,
    }

@app.route("/", methods=["GET", "POST"])
def index():
    text = request.form.get("text", "") if request.method == "POST" else ""
    stats = analyze_text(text)
    return render_template("index.html", text=text, stats=stats)

@app.route("/health")
def health():
    return {"status": "ok"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
