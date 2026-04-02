from flask import Flask, render_template, request
import joblib

from detector import split_sentences, detect_ambiguity
from suggestion_engine import get_suggestions

app = Flask(__name__)

# Load model
model = joblib.load("model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

@app.route("/", methods=["GET"])
def home():
    return render_template("index.html", result=None)

@app.route("/analyze", methods=["POST"])
def analyze():
    text = request.form["text"]

    sentences = split_sentences(text)
    results = []

    for s in sentences:
        words = detect_ambiguity(s)
        suggestions = get_suggestions(words)

        vec = vectorizer.transform([s])
        pred = model.predict(vec)[0]

        label = "Ambiguous" if pred == 1 else "Clear"

        results.append({
            "sentence": s,
            "words": words,
            "label": label,
            "suggestions": suggestions
        })

    return render_template("index.html", result=results)

if __name__ == "__main__":
    app.run(debug=True)