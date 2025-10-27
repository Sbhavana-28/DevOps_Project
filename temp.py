from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    if request.method == "POST":
        temp = float(request.form["temperature"])
        scale = request.form["scale"]
        if scale == "CtoF":
            result = (temp * 9/5) + 32
        else:
            result = (temp - 32) * 5/9
    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)
