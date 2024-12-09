from flask import Flask, render_template, redirect, url_for, request
from flask_sqlalchemy import SQLAlchemy
import os

app = Flask(__name__)

@app.route("/")
@app.route("/posts")
def index():
    return render_template("posts/index.html")

@app.route("/posts/new")
def new():
    return render_template("posts/new.html")

@app.route("/posts/create", methods=["POST"])
def create():
    title = request.form.get("title")
    content = request.form.get("content")
    
    print(title, content)

    # 寫入資料庫
    return redirect(url_for("index"))

ROOT_PATH = os.path.dirname(os.path.abspath(__file__))
app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{ROOT_PATH}/db/blog.sqlite"

db = SQLAlchemy()
db.init_app(app)

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(port=5050, debug=True)