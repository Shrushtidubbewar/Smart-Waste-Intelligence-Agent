from flask import Flask, render_template, request
from waste_agent import analyze_waste

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():

    result = None

    if request.method == "POST":
        waste_item = request.form["waste_item"]

        result = analyze_waste(waste_item)

    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)