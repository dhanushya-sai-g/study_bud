import os
from flask import Blueprint, flash, redirect, render_template, request, session, url_for, current_app
from werkzeug.utils import secure_filename

upload_bp = Blueprint("upload", __name__, template_folder="templates")


def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in current_app.config["ALLOWED_EXTENSIONS"]


@upload_bp.route("/upload", methods=["GET", "POST"])
def upload_file():
    if "user" not in session:
        return redirect(url_for("auth.login"))

    if request.method == "POST":
        file = request.files.get("file")
        if not file or file.filename == "":
            flash("Please choose a file.", "error")
            return redirect(url_for("dashboard.home"))
        if not allowed_file(file.filename):
            flash("Unsupported file type.", "error")
            return redirect(url_for("dashboard.home"))

        filename = secure_filename(file.filename)
        save_path = os.path.join(current_app.config["UPLOAD_FOLDER"], filename)
        file.save(save_path)
        flash(f"Uploaded {filename} successfully.", "success")
        return redirect(url_for("dashboard.home"))

    return render_template("upload/upload.html")
