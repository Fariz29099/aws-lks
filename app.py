
from flask import Flask, render_template_string

app = Flask(__name__)

@app.route("/")
def home():
    with open("index.html", "r", encoding="utf-8") as file:
        html = file.read()

    return render_template_string(html)

@app.route("/health")
def health():
    return {"status": "healthy"}

if __name__ == "__main__":
    print("Flask server is starting...")
    app.run(host="0.0.0.0", port=5000, debug=False)