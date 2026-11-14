"""Creates and runs the main ExamFlow Flask application."""

from flask import Flask, jsonify
from config import Config
from database.connection import get_db_connection
from routes.auth import auth_bp
from routes.admin import admin_bp
from routes.examiner import examiner_bp
from routes.student import student_bp
from flask_cors import CORS

def create_app():
    """Creates and configures the Flask application."""

    app = Flask(__name__)
    CORS(
        app,
        resources={r"/api/*": {"origins": ["http://localhost:8080"]}},
        supports_credentials=True,
        allow_headers=["Content-Type"],
        methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
    )
    app.config.from_object(Config)

    app.register_blueprint(auth_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(examiner_bp)
    app.register_blueprint(student_bp)

    @app.route("/api/health", methods=["GET"])
    def health_check():
        """Checks whether the Flask API and SQLite database are running."""

        connection = None

        try:
            connection = get_db_connection()
            connection.execute("SELECT 1")

            return (
                jsonify(
                    {
                        "status": "success",
                        "message": "ExamFlow API is running.",
                        "database": "connected",
                    }
                ),
                200,
            )

        except Exception:
            return (
                jsonify({"status": "error", "message": "Database connection failed."}),
                500,
            )

        finally:
            if connection:
                connection.close()

    return app


if __name__ == "__main__":
    application = create_app()
    application.run(host="127.0.0.1", port=5000, debug=application.config["DEBUG"])
