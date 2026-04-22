import os
import subprocess


def latex_escape(text):
    if text is None:
        return ""

    text = str(text)

    replacements = {
        "_": "\\_",
        "&": "\\&",
        "%": "\\%",
        "$": "\\$",
        "#": "\\#",
        "{": "\\{",
        "}": "\\}",
    }

    for k, v in replacements.items():
        text = text.replace(k, v)

    return text


def generate_latex(symbol, results):

    tex_path = f"outputs/{symbol}.tex"

    safe_symbol = latex_escape(symbol)

    latex = f"""
\\documentclass{{beamer}}

\\usetheme{{Madrid}}
\\usecolortheme{{default}}

\\title{{Weekly Stock Prediction Using Decision Trees\\newline ({safe_symbol})}}
\\author{{Group 3}}
\\date{{\\today}}

\\begin{{document}}

% ---------------- SLIDE 1 ----------------
\\begin{{frame}}{{Title \\& Motivation}}

\\textbf{{Problem Statement}}
\\begin{{itemize}}
\\item Predict whether stock price goes UP or DOWN next week
\\item Data source: Yahoo Finance (1-year historical data)
\\end{{itemize}}

\\textbf{{Target Variable}}
\\begin{{itemize}}
\\item 1 = Price goes UP next week
\\item 0 = Price goes DOWN next week
\\end{{itemize}}

\\textbf{{Technical Indicators}}
\\begin{{itemize}}
{''.join([f'\\item {latex_escape(f)}' for f in results["features"]])}
\\end{{itemize}}

\\end{{frame}}

% ---------------- SLIDE 2 ----------------
\\begin{{frame}}{{Methodology}}

\\textbf{{Feature Engineering}}
\\begin{{itemize}}
\\item RSI (Relative Strength Index)
\\item MACD (Moving Average Convergence Divergence)
\\item SMA (Simple Moving Averages)
\\item Volatility
\\end{{itemize}}

\\textbf{{Train/Test Split}}
\\begin{{itemize}}
\\item 70\\% Training Set
\\item 30\\% Holdout Set
\\end{{itemize}}

\\textbf{{Model}}
\\begin{{itemize}}
\\item Decision Tree Classifier (max depth: 4)
\\end{{itemize}}

\\end{{frame}}

% ---------------- SLIDE 3 ----------------
\\begin{{frame}}{{Results \\& Evaluation}}

\\textbf{{Next Week Prediction: {results["next_week_prediction"]}}}

\\vspace{{0.3cm}}

\\textbf{{Classification Performance}}

\\vspace{{0.3cm}}

\\begin{{tabular}}{{|l|c|c|}}
\\hline
Metric & Train & Holdout \\\\
\\hline
Accuracy & {results["train_acc"]:.2f} & {results["test_acc"]:.2f} \\\\
F1 Score & {results["train_f1"]:.2f} & {results["test_f1"]:.2f} \\\\
Precision & {results["precision_train"]:.2f} & {results["precision_test"]:.2f} \\\\
Recall & {results["recall_train"]:.2f} & {results["recall_test"]:.2f} \\\\
\\hline
\\end{{tabular}}

\\vspace{{0.5cm}}

\\textbf{{Key Insight}}
\\begin{{itemize}}
\\item Technical indicators contain predictive signal for short-term price movement
\\item Decision Tree captures nonlinear relationships in financial data
\\end{{itemize}}

\\end{{frame}}

\\end{{document}}
"""

    with open(tex_path, "w", encoding="utf-8") as f:
        f.write(latex)

    return tex_path


def compile_latex(tex_path):

    filename = os.path.basename(tex_path)

    try:
        subprocess.run(
            ["pdflatex", filename],
            cwd="outputs/",
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )

        pdf_path = os.path.join("outputs", filename.replace(".tex", ".pdf"))
        return pdf_path

    except Exception as e:
        print("[ERROR] LaTeX compilation failed:", e)
        return None