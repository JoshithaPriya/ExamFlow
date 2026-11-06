"""Handles student registration, login, logout and session authentication."""

from flask import Blueprint, request, jsonify, session
from werkzeug.security import generate_password_hash, check_password_hash
from database.connection import get_db_connection
from functools import wraps


auth_bp = Blueprint("auth", __name__, url_prefix="/api/auth")


@auth_bp.route("/register", methods=["POST"])
def register_student():
    """Registers a new student account."""

    data = request.get_json(silent=True) or {}

    full_name = data.get("full_name", "").strip()
    email = data.get("email", "").strip().lower()
    password = data.get("password", "")
    contact_number = data.get("contact_number", "").strip()

    if not full_name or not email or not password:
        return jsonify({"message": "Name, email and password are required."}), 400

    if len(password) < 8:
        return jsonify({"message": "Password must contain at least 8 characters."}), 400

    connection = get_db_connection()

    try:
        password_hash = generate_password_hash(password)

        connection.execute(
            """
            INSERT INTO users (full_name, email, password_hash, role, contact_number)
            VALUES (?, ?, ?, 'student', ?)
            """,
            (full_name, email, password_hash, contact_number),
        )
        connection.commit()

        return jsonify({"message": "Student registered successfully."}), 201

    except Exception as error:
        if "UNIQUE constraint failed" in str(error):
            return jsonify({"message": "Email is already registered."}), 409
        return jsonify({"message": "Registration failed."}), 500

    finally:
        connection.close()


@auth_bp.route("/login", methods=["POST"])
def login():
    """Authenticates an Admin, Examiner or Student and creates a session."""

    data = request.get_json(silent=True) or {}

    email = data.get("email", "").strip().lower()
    password = data.get("password", "")

    if not email or not password:
        return jsonify({"message": "Email and password are required."}), 400

    connection = get_db_connection()

    try:
        user = connection.execute(
            """
            SELECT user_id, full_name, email, password_hash, role, status
            FROM users WHERE email = ?
            """,
            (email,),
        ).fetchone()

        if (
            not user
            or user["status"] != "active"
            or not check_password_hash(user["password_hash"], password)
        ):
            return jsonify({"message": "Invalid email or password."}), 401

        session.clear()
        session["user_id"] = user["user_id"]
        session["role"] = user["role"]

        return (
            jsonify(
                {
                    "message": "Login successful.",
                    "user": {
                        "user_id": user["user_id"],
                        "full_name": user["full_name"],
                        "email": user["email"],
                        "role": user["role"],
                    },
                }
            ),
            200,
        )

    finally:
        connection.close()


@auth_bp.route("/logout", methods=["POST"])
def logout():
    """Logs out the current user and clears their session."""

    session.clear()
    return jsonify({"message": "Logout successful."}), 200


@auth_bp.route("/me", methods=["GET"])
def current_user():
    """Returns the currently authenticated user's details."""

    user_id = session.get("user_id")

    if not user_id:
        return jsonify({"message": "Authentication required."}), 401

    connection = get_db_connection()

    try:
        user = connection.execute(
            """
            SELECT user_id, full_name, email, role
            FROM users WHERE user_id = ? AND status = 'active'
            """,
            (user_id,),
        ).fetchone()

        if not user:
            session.clear()
            return jsonify({"message": "User not found."}), 401

        return jsonify({"user": dict(user)}), 200

    finally:
        connection.close()


def role_required(*allowed_roles):
    """Allows access only to authenticated users with an approved role."""

    def decorator(function):
        @wraps(function)
        def wrapper(*args, **kwargs):
            user_id = session.get("user_id")
            user_role = session.get("role")

            if not user_id:
                return jsonify({"message": "Authentication required."}), 401

            if user_role not in allowed_roles:
                return (
                    jsonify(
                        {
                            "message": "You do not have permission to access this resource."
                        }
                    ),
                    403,
                )

            return function(*args, **kwargs)

        return wrapper

    return decorator
