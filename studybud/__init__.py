import os
from flask import Flask, render_template, redirect, url_for, session
from studybud.auth.routes import auth_bp
from studybud.dashboard.routes import dashboard_bp
from studybud.upload.routes import upload_bp


def create_app():
    app = Flask(__name__, template_folder="templates", static_folder="static")
    app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "dev-secret-key")
    app.config["UPLOAD_FOLDER"] = os.path.join(os.path.dirname(__file__), "uploads")
    app.config["MAX_CONTENT_LENGTH"] = 16 * 1024 * 1024
    app.config["ALLOWED_EXTENSIONS"] = {"pdf", "pptx", "docx", "txt"}
    os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(upload_bp)

    @app.before_request
    def protect_routes():
        allowed = {
            "auth.login",
            "auth.signup",
            "auth.logout",
            "static",
            "index",
        }
        if request.endpoint in allowed or request.endpoint is None:
            return None
        if "user" not in session:
            return redirect(url_for("auth.login"))

    @app.route("/")
    def index():
        if "user" in session:
            return redirect(url_for("dashboard.home"))
        return redirect(url_for("auth.login"))

    return app


from flask import request
