from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
@app.route("/posts")
def index():
    return render_template("posts/index.html")

@app.route("/posts/new")
def new():
    return render_template("posts/new.html")

if __name__ == "__main__":
    app.run(port=5050, debug=True)