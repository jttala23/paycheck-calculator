from flask import Flask, render_template, request

app = Flask(__name__)

# AI-generated calculation function
def calculate_pay(hours, rate):
    if hours <= 40:
        return hours * rate
    overtime = hours - 40
    return (40 * rate) + (overtime * rate * 1.5)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/calculate", methods=["GET", "POST"])
def calculate():
    pay = None
    if request.method == "POST":
        hours = float(request.form["hours"])
        rate = float(request.form["rate"])
        pay = calculate_pay(hours, rate)
    return render_template("calculate.html", pay=pay)

@app.route("/about")
def about():
    return render_template("about.html")

if __name__ == "__main__":
    app.run(debug=True)