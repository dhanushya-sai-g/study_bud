from flask import Blueprint, render_template, session, redirect, url_for


dashboard_bp = Blueprint("dashboard", __name__, template_folder="templates")


@dashboard_bp.route("/dashboard")
def home():
    if "user" not in session:
        return redirect(url_for("auth.login"))
    user = session["user"]
    return render_template(
        "dashboard/index.html",
        user=user,
        uploaded_documents=0,
        generated_resources=0,
    )
