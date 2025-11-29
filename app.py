from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("summary.html")   # temp only

@app.route("/summary", methods=["POST"])
def summary():
    # Your UI will POST these values
    wellness_score = request.form.get("wellness_score")
    strongest = request.form.get("strongest")
    weakest = request.form.get("weakest")

    # Pass only these values to UI
    return render_template(
        "summary.html",
        wellness_score=wellness_score,
        strongest=strongest,
        weakest=weakest
    )

if __name__ == "__main__":
    app.run(debug=True)
