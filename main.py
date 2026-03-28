from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/space-3d")
def space():
    return render_template("space-3d.html")

if __name__ == "__main__":
    app.run(debug=True)