from flask import Flask, render_template, request
from googletrans import Translator
import threading

app = Flask(__name__)
translator = Translator()

@app.route("/", methods=["GET", "POST"])
def index():
    translated_text = ""
    error = ""

    if request.method == "POST":
        text = request.form["text"]
        src_lang = request.form["source"]
        dest_lang = request.form["target"]

        if src_lang == dest_lang:
            error = "Source and Target languages cannot be the same."
        else:
            try:
                result = translator.translate(text, src=src_lang, dest=dest_lang)
                translated_text = result.text
            except Exception:
                error = "Translation failed. Please check your internet connection."

    return render_template("lang.html", translated_text=translated_text, error=error)

if __name__ == "__main__":
    app.run(debug=True)
