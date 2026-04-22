from flask import Flask, render_template, request, send_from_directory
from model import run_pipeline
from latex_generator import generate_latex, compile_latex
import os

app = Flask(__name__)

os.makedirs("outputs", exist_ok=True)


@app.route("/", methods=["GET", "POST"])
def index():
    results = None
    pdf_file = None

    if request.method == "POST":
        symbol = request.form["symbol"].upper()
        results = run_pipeline(symbol)
        
        if results and "error" not in results:
            tex_path = generate_latex(symbol, results)
            pdf_path = compile_latex(tex_path)
            if pdf_path:
                pdf_file = os.path.basename(pdf_path)

    return render_template("index.html", results=results, pdf_file=pdf_file)


@app.route("/outputs/<path:filename>")
def outputs(filename):
    return send_from_directory("outputs", filename)


if __name__ == "__main__":
    app.run(debug=True)