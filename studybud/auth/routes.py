from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from studybud.auth.services import FirebaseAuthService


auth_bp = Blueprint("auth", __name__, template_folder="templates")
auth_service = FirebaseAuthService()


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")
        try:
            user = auth_service.login(email, password)
            session["user"] = user
            flash("Signed in successfully.", "success")
            return redirect(url_for("dashboard.home"))
        except ValueError as exc:
            flash(str(exc), "error")
    return render_template("auth/auth.html", mode="login")


@auth_bp.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        full_name = request.form.get("full_name", "").strip()
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")
        try:
            user = auth_service.signup(full_name, email, password)
            session["user"] = user
            flash("Account created successfully.", "success")
            return redirect(url_for("dashboard.home"))
        except ValueError as exc:
            flash(str(exc), "error")
    return render_template("auth/auth.html", mode="signup")


@auth_bp.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.", "success")
    return redirect(url_for("auth.login"))
