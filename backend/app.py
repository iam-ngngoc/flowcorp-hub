import os
from flask import Flask, jsonify, request, send_from_directory
from config import Config
from db import get_db_connection
from routes.auth_routes import auth_bp
from routes.doc_routes import doc_bp


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    @app.before_request
    def handle_options_preflight():
        if request.method == "OPTIONS":
            return "", 204

    @app.after_request
    def add_cors_headers(response):
        origin = request.headers.get("Origin")
        if origin:
            response.headers["Access-Control-Allow-Origin"] = origin
            response.headers["Access-Control-Allow-Credentials"] = "true"
            response.headers["Access-Control-Allow-Headers"] = "Content-Type"
            response.headers["Access-Control-Allow-Methods"] = "GET, POST, PUT, DELETE, OPTIONS"
        return response

    # Register Blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(doc_bp)

    # Serve Frontend files (HTML / JS)
    frontend_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "frontend"))

    @app.route("/ui")
    @app.route("/ui/")
    @app.route("/ui/login.html")
    def serve_login():
        return send_from_directory(frontend_dir, "login.html")

    @app.route("/ui/register.html")
    def serve_register():
        return send_from_directory(frontend_dir, "register.html")

    @app.route("/ui/dashboard.html")
    def serve_dashboard():
        return send_from_directory(frontend_dir, "dashboard.html")

    @app.route("/ui/js/<path:filename>")
    def serve_js(filename):
        return send_from_directory(os.path.join(frontend_dir, "js"), filename)

    # The route check state of server and test DB connection
    @app.route("/")
    def index():
        try:
            conn = get_db_connection()
            conn.close()
            db_status = "Connected to MySQL successfully!"
        except Exception as e:
            db_status = f"Database connection failed: {str(e)}"

        return jsonify({
            "status": "FlowCorp Hub Backend is running!",
            "database_status": db_status
        })

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(host="0.0.0.0", port=5000, debug=True)