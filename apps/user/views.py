from flask import Blueprint, render_template, request, flash, redirect, url_for
from models import User

user_bp = Blueprint("user", __name__)

@user_bp.route("/sign_up")
def new():
    return render_template("users/new.html")

@user_bp.route("/create", methods=["POST"])
def create():
    username = request.form.get("username")
    password = request.form.get("password")
    password_confirm = request.form.get("password_cnfirm")

    if not username or not password:
        flash("請填寫帳號及密碼")
        return redirect(url_for("user.new"))
    
    if password != password_confirm:
        flash("密碼確認有誤")
        return redirect(url_for("user.new"))

    user_exists = User.query.filter_by(username=username).exists()

    if user_exists:
        flash("該帳號已註冊")
        return redirect(url_for("user.new"))

    


