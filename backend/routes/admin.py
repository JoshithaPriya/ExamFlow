"""Provides Admin dashboard, examiner and course management APIs."""

from functools import wraps
from flask import Blueprint, request, jsonify, session
from werkzeug.security import generate_password_hash
from database.connection import get_db_connection
from cache.redis_client import get_cached_data, set_cached_data, delete_cached_data

from datetime import date
from tasks.reminder_tasks import send_daily_reminders
from tasks.report_tasks import generate_monthly_report

admin_bp = Blueprint("admin", __name__, url_prefix="/api/admin")


def admin_required(function):
    """Restricts an API endpoint to authenticated Admin users."""

    @wraps(function)
    def wrapper(*args, **kwargs):
        if not session.get("user_id") or session.get("role") != "admin":
            return jsonify({"message": "Admin access required."}), 403
        return function(*args, **kwargs)

    return wrapper


@admin_bp.route("/dashboard", methods=["GET"])
@admin_required
def dashboard():
    """Returns the total counts of ExamFlow records for the Admin dashboard."""

    connection = get_db_connection()

    try:
        counts = {
            "courses": "SELECT COUNT(*) FROM courses",
            "examinations": "SELECT COUNT(*) FROM examinations",
            "students": "SELECT COUNT(*) FROM users WHERE role = 'student'",
            "examiners": "SELECT COUNT(*) FROM users WHERE role = 'examiner'",
            "slots": "SELECT COUNT(*) FROM examination_slots",
            "bookings": "SELECT COUNT(*) FROM bookings",
        }

        result = {}

        for key, query in counts.items():
            result[key] = connection.execute(query).fetchone()[0]

        return jsonify(result), 200

    finally:
        connection.close()


@admin_bp.route("/examiners", methods=["POST"])
@admin_required
def create_examiner():
    """Creates an Examiner account and its department profile."""

    data = request.get_json(silent=True) or {}

    full_name = data.get("full_name", "").strip()
    email = data.get("email", "").strip().lower()
    password = data.get("password", "")
    department = data.get("department", "").strip()
    contact_number = data.get("contact_number", "").strip()

    if not all([full_name, email, password, department]):
        return (
            jsonify({"message": "Name, email, password and department are required."}),
            400,
        )

    if len(password) < 8:
        return jsonify({"message": "Password must contain at least 8 characters."}), 400

    connection = get_db_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            """
            INSERT INTO users (full_name, email, password_hash, role, contact_number)
            VALUES (?, ?, ?, 'examiner', ?)
            """,
            (full_name, email, generate_password_hash(password), contact_number),
        )

        examiner_id = cursor.lastrowid

        cursor.execute(
            """
            INSERT INTO examiner_profiles (examiner_id, department)
            VALUES (?, ?)
            """,
            (examiner_id, department),
        )

        connection.commit()

        return (
            jsonify(
                {
                    "message": "Examiner created successfully.",
                    "examiner_id": examiner_id,
                }
            ),
            201,
        )

    except Exception as error:
        connection.rollback()

        if "UNIQUE constraint failed" in str(error):
            return jsonify({"message": "Email already exists."}), 409

        return jsonify({"message": "Examiner creation failed."}), 500

    finally:
        connection.close()


@admin_bp.route("/examiners", methods=["GET"])
@admin_required
def get_examiners():
    """Returns all Examiner accounts and their department details."""

    connection = get_db_connection()

    try:
        examiners = connection.execute("""
            SELECT u.user_id, u.full_name, u.email, u.contact_number,
                   u.status, ep.department
            FROM users u
            LEFT JOIN examiner_profiles ep ON u.user_id = ep.examiner_id
            WHERE u.role = 'examiner'
            ORDER BY u.full_name
            """).fetchall()

        return jsonify([dict(examiner) for examiner in examiners]), 200

    finally:
        connection.close()


@admin_bp.route("/courses", methods=["POST"])
@admin_required
def create_course():
    """Creates a new course."""

    data = request.get_json(silent=True) or {}

    course_code = data.get("course_code", "").strip().upper()
    course_name = data.get("course_name", "").strip()
    description = data.get("description", "").strip()

    if not course_code or not course_name:
        return jsonify({"message": "Course code and name are required."}), 400

    connection = get_db_connection()

    try:
        cursor = connection.execute(
            """
            INSERT INTO courses (course_code, course_name, description)
            VALUES (?, ?, ?)
            """,
            (course_code, course_name, description),
        )

        connection.commit()

        return (
            jsonify(
                {
                    "message": "Course created successfully.",
                    "course_id": cursor.lastrowid,
                }
            ),
            201,
        )

    except Exception as error:
        connection.rollback()

        if "UNIQUE constraint failed" in str(error):
            return jsonify({"message": "Course code already exists."}), 409

        return jsonify({"message": "Course creation failed."}), 500

    finally:
        connection.close()


@admin_bp.route("/courses", methods=["GET"])
@admin_required
def get_courses():
    """Returns all courses."""

    connection = get_db_connection()

    try:
        courses = connection.execute(
            "SELECT * FROM courses ORDER BY course_name"
        ).fetchall()

        return jsonify([dict(course) for course in courses]), 200

    finally:
        connection.close()


@admin_bp.route("/examinations", methods=["POST"])
@admin_required
def create_examination():
    """Creates an examination with its schedule and booking timelines."""

    data = request.get_json(silent=True) or {}

    required_fields = [
        "course_id",
        "exam_name",
        "exam_type",
        "duration",
        "maximum_marks",
        "slot_creation_start",
        "slot_creation_end",
        "slot_booking_start",
        "slot_booking_end",
    ]

    if any(data.get(field) in (None, "") for field in required_fields):
        return jsonify({"message": "All examination fields are required."}), 400

    if data["exam_type"] not in ["Viva", "Practical", "Project Demo", "Assessment"]:
        return jsonify({"message": "Invalid examination type."}), 400

    try:
        duration = int(data["duration"])
        maximum_marks = float(data["maximum_marks"])

        if duration <= 0 or maximum_marks <= 0:
            raise ValueError()
    except (ValueError, TypeError):
        return (
            jsonify(
                {"message": "Duration and maximum marks must be positive numbers."}
            ),
            400,
        )

    if data["slot_creation_start"] >= data["slot_creation_end"]:
        return jsonify({"message": "Invalid slot creation timeline."}), 400

    if data["slot_booking_start"] >= data["slot_booking_end"]:
        return jsonify({"message": "Invalid booking timeline."}), 400

    connection = get_db_connection()

    try:
        course = connection.execute(
            "SELECT course_id FROM courses WHERE course_id = ? AND status = 'active'",
            (data["course_id"],),
        ).fetchone()

        if not course:
            return jsonify({"message": "Active course not found."}), 404

        cursor = connection.execute(
            """
            INSERT INTO examinations (
                course_id, exam_name, exam_type, duration,
                maximum_marks, instructions,
                slot_creation_start, slot_creation_end,
                slot_booking_start, slot_booking_end
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                data["course_id"],
                data["exam_name"].strip(),
                data["exam_type"],
                duration,
                maximum_marks,
                data.get("instructions", ""),
                data["slot_creation_start"],
                data["slot_creation_end"],
                data["slot_booking_start"],
                data["slot_booking_end"],
            ),
        )

        connection.commit()
        delete_cached_data("all_examinations")
        return (
            jsonify(
                {
                    "message": "Examination created successfully.",
                    "exam_id": cursor.lastrowid,
                }
            ),
            201,
        )

    except Exception:
        connection.rollback()
        return jsonify({"message": "Examination creation failed."}), 500

    finally:
        connection.close()


@admin_bp.route("/examinations", methods=["GET"])
@admin_required
def get_examinations():
    """Returns all examinations along with their course names."""

    connection = get_db_connection()
    cached_exams = get_cached_data("all_examinations")

    if cached_exams is not None:
        connection.close()
        return jsonify(cached_exams), 200
    try:
        examinations = connection.execute("""
            SELECT e.*, c.course_code, c.course_name
            FROM examinations e
            JOIN courses c ON e.course_id = c.course_id
            ORDER BY e.exam_id DESC
            """).fetchall()
        result = [dict(exam) for exam in examinations]

        set_cached_data("all_examinations", result, 300)

        return jsonify(result), 200

    finally:
        connection.close()


@admin_bp.route("/examinations/<int:exam_id>/rubrics", methods=["POST"])
@admin_required
def create_rubric(exam_id):
    """Adds an evaluation criterion to an examination."""

    data = request.get_json(silent=True) or {}

    criterion_name = data.get("criterion_name", "").strip()
    description = data.get("description", "")

    try:
        maximum_marks = float(data.get("maximum_marks"))
        weightage = float(data.get("weightage"))

        if maximum_marks <= 0 or weightage <= 0:
            raise ValueError()
    except (ValueError, TypeError):
        return (
            jsonify({"message": "Valid positive marks and weightage are required."}),
            400,
        )

    if not criterion_name:
        return jsonify({"message": "Criterion name is required."}), 400

    connection = get_db_connection()

    try:
        exam = connection.execute(
            "SELECT exam_id FROM examinations WHERE exam_id = ?", (exam_id,)
        ).fetchone()

        if not exam:
            return jsonify({"message": "Examination not found."}), 404

        cursor = connection.execute(
            """
            INSERT INTO examination_rubrics (
                exam_id, criterion_name, maximum_marks, weightage, description
            )
            VALUES (?, ?, ?, ?, ?)
            """,
            (exam_id, criterion_name, maximum_marks, weightage, description),
        )

        connection.commit()
        delete_cached_data(f"exam_rubrics_{exam_id}")

        return (
            jsonify(
                {
                    "message": "Rubric created successfully.",
                    "rubric_id": cursor.lastrowid,
                }
            ),
            201,
        )

    except Exception:
        connection.rollback()
        return jsonify({"message": "Rubric creation failed."}), 500

    finally:
        connection.close()


@admin_bp.route("/examinations/<int:exam_id>/rubrics", methods=["GET"])
@admin_required
def get_rubrics(exam_id):
    """Returns all evaluation criteria for an examination."""

    connection = get_db_connection()
    cache_key = f"exam_rubrics_{exam_id}"
    cached_rubrics = get_cached_data(cache_key)

    if cached_rubrics is not None:
        connection.close()
        return jsonify(cached_rubrics), 200
    try:
        rubrics = connection.execute(
            """
            SELECT * FROM examination_rubrics
            WHERE exam_id = ?
            ORDER BY rubric_id
            """,
            (exam_id,),
        ).fetchall()

        result = [dict(rubric) for rubric in rubrics]
        set_cached_data(cache_key, result, 300)

        return jsonify(result), 200

    finally:
        connection.close()


@admin_bp.route("/examinations/<int:exam_id>/status", methods=["PATCH"])
@admin_required
def update_examination_status(exam_id):
    """Changes an examination's workflow status to control slot creation and booking."""

    data = request.get_json(silent=True) or {}
    new_status = data.get("status")

    allowed_statuses = ["Draft", "Slot Creation", "Booking Open", "Closed", "Completed"]

    if new_status not in allowed_statuses:
        return jsonify({"message": "Invalid examination status."}), 400

    connection = get_db_connection()

    try:
        exam = connection.execute(
            "SELECT exam_id FROM examinations WHERE exam_id = ?", (exam_id,)
        ).fetchone()

        if not exam:
            return jsonify({"message": "Examination not found."}), 404

        connection.execute(
            "UPDATE examinations SET status = ? WHERE exam_id = ?",
            (new_status, exam_id),
        )

        connection.commit()
        delete_cached_data("all_examinations")

        return (
            jsonify({"message": "Examination status updated.", "status": new_status}),
            200,
        )

    finally:
        connection.close()


@admin_bp.route("/examinations/<int:exam_id>/publish-results", methods=["PATCH"])
@admin_required
def publish_results(exam_id):
    """Publishes the results of an examination."""

    connection = get_db_connection()

    try:
        exam = connection.execute(
            "SELECT exam_id FROM examinations WHERE exam_id = ?", (exam_id,)
        ).fetchone()

        if not exam:
            return jsonify({"message": "Examination not found."}), 404

        connection.execute(
            "UPDATE examinations SET results_published = 1 WHERE exam_id = ?",
            (exam_id,),
        )

        connection.commit()
        delete_cached_data("all_examinations")


        return jsonify({"message": "Examination results published."}), 200

    finally:
        connection.close()


@admin_bp.route("/slots", methods=["GET"])
@admin_required
def get_all_slots():
    """Returns all examination slots with examiner and examination details."""

    connection = get_db_connection()

    try:
        slots = connection.execute("""
            SELECT s.*, e.exam_name, u.full_name AS examiner_name
            FROM examination_slots s
            JOIN examinations e ON s.exam_id = e.exam_id
            JOIN users u ON s.examiner_id = u.user_id
            ORDER BY s.exam_date, s.start_time
            """).fetchall()

        return jsonify([dict(slot) for slot in slots]), 200

    finally:
        connection.close()


@admin_bp.route("/bookings", methods=["GET"])
@admin_required
def get_all_bookings():
    """Returns all examination bookings with student and examiner details."""

    connection = get_db_connection()

    try:
        bookings = connection.execute("""
            SELECT b.*, u.full_name AS student_name,
                   e.exam_name, s.exam_date, s.start_time,
                   ex.full_name AS examiner_name
            FROM bookings b
            JOIN users u ON b.student_id = u.user_id
            JOIN examination_slots s ON b.slot_id = s.slot_id
            JOIN examinations e ON s.exam_id = e.exam_id
            JOIN users ex ON s.examiner_id = ex.user_id
            ORDER BY s.exam_date DESC
            """).fetchall()

        return jsonify([dict(booking) for booking in bookings]), 200

    finally:
        connection.close()


@admin_bp.route("/search", methods=["GET"])
@admin_required
def search_records():
    """Searches students and examiners by name or email."""

    keyword = request.args.get("q", "").strip()

    if not keyword:
        return jsonify({"message": "Provide a search keyword using q."}), 400

    connection = get_db_connection()

    try:
        users = connection.execute(
            """
            SELECT user_id, full_name, email, role, contact_number, status
            FROM users
            WHERE role IN ('student', 'examiner')
            AND (full_name LIKE ? OR email LIKE ?)
            ORDER BY full_name
            """,
            (f"%{keyword}%", f"%{keyword}%"),
        ).fetchall()

        return jsonify([dict(user) for user in users]), 200

    finally:
        connection.close()


@admin_bp.route("/bookings/<int:booking_id>/reschedule", methods=["PATCH"])
@admin_required
def reschedule_booking(booking_id):
    """Moves a student's active booking to another available slot of the same examination."""

    data = request.get_json(silent=True) or {}
    new_slot_id = data.get("new_slot_id")

    if not new_slot_id:
        return jsonify({"message": "New slot ID is required."}), 400

    connection = get_db_connection()

    try:
        connection.execute("BEGIN IMMEDIATE")

        booking = connection.execute(
            """
            SELECT b.*, old_slot.exam_id AS old_exam_id
            FROM bookings b
            JOIN examination_slots old_slot ON b.slot_id = old_slot.slot_id
            WHERE b.booking_id = ? AND b.status = 'Booked'
            """,
            (booking_id,),
        ).fetchone()

        if not booking:
            connection.rollback()
            return jsonify({"message": "Active booking not found."}), 404

        new_slot = connection.execute(
            """
            SELECT s.*, e.status AS exam_status,
                   e.slot_booking_start, e.slot_booking_end
            FROM examination_slots s
            JOIN examinations e ON s.exam_id = e.exam_id
            WHERE s.slot_id = ?
            """,
            (new_slot_id,),
        ).fetchone()

        if not new_slot or new_slot["exam_id"] != booking["old_exam_id"]:
            connection.rollback()
            return jsonify({"message": "Choose a slot from the same examination."}), 400

        if (
            new_slot["status"] != "Available"
            or new_slot["available_seats"] <= 0
            or new_slot["exam_status"] != "Booking Open"
        ):
            connection.rollback()
            return jsonify({"message": "New slot is unavailable."}), 400

        if connection.execute(
            """
            SELECT 1 WHERE datetime('now', 'localtime')
            NOT BETWEEN datetime(?) AND datetime(?)
            """,
            (new_slot["slot_booking_start"], new_slot["slot_booking_end"]),
        ).fetchone():
            connection.rollback()
            return jsonify({"message": "Booking window is closed."}), 400

        connection.execute(
            """
            UPDATE examination_slots
            SET available_seats = available_seats + 1,
                status = 'Available'
            WHERE slot_id = ?
            """,
            (booking["slot_id"],),
        )

        connection.execute(
            """
            UPDATE examination_slots
            SET available_seats = available_seats - 1,
                status = CASE
                    WHEN available_seats - 1 = 0 THEN 'Full'
                    ELSE 'Available'
                END
            WHERE slot_id = ?
            """,
            (new_slot_id,),
        )

        connection.execute(
            "UPDATE bookings SET slot_id = ? WHERE booking_id = ?",
            (new_slot_id, booking_id),
        )

        connection.commit()
        return jsonify({"message": "Booking rescheduled successfully."}), 200

    except Exception:
        connection.rollback()
        return jsonify({"message": "Rescheduling failed."}), 500

    finally:
        connection.close()


@admin_bp.route("/bookings/<int:booking_id>/reassign", methods=["PATCH"])
@admin_required
def reassign_examiner(booking_id):
    """Reassigns a student's booking to another Examiner's slot for the same examination."""

    data = request.get_json(silent=True) or {}
    new_examiner_id = data.get("examiner_id")

    if not new_examiner_id:
        return jsonify({"message": "Examiner ID is required."}), 400

    connection = get_db_connection()

    try:
        connection.execute("BEGIN IMMEDIATE")

        booking = connection.execute(
            """
            SELECT b.*, s.exam_id, s.slot_id AS old_slot_id
            FROM bookings b
            JOIN examination_slots s ON b.slot_id = s.slot_id
            WHERE b.booking_id = ? AND b.status = 'Booked'
            """,
            (booking_id,),
        ).fetchone()

        if not booking:
            connection.rollback()
            return jsonify({"message": "Active booking not found."}), 404

        new_slot = connection.execute(
            """
            SELECT s.*, e.status AS exam_status,
                   e.slot_booking_start, e.slot_booking_end
            FROM examination_slots s
            JOIN examinations e ON s.exam_id = e.exam_id
            JOIN users u ON s.examiner_id = u.user_id
            WHERE s.exam_id = ? AND s.examiner_id = ?
            AND u.role = 'examiner' AND u.status = 'active'
            AND s.status = 'Available' AND s.available_seats > 0
            ORDER BY s.exam_date, s.start_time
            LIMIT 1
            """,
            (booking["exam_id"], new_examiner_id),
        ).fetchone()

        if not new_slot or new_slot["exam_status"] != "Booking Open":
            connection.rollback()
            return jsonify({"message": "No available slot for this Examiner."}), 400

        if connection.execute(
            """
            SELECT 1 WHERE datetime('now', 'localtime')
            NOT BETWEEN datetime(?) AND datetime(?)
            """,
            (new_slot["slot_booking_start"], new_slot["slot_booking_end"]),
        ).fetchone():
            connection.rollback()
            return jsonify({"message": "Booking window is closed."}), 400

        connection.execute(
            """
            UPDATE examination_slots
            SET available_seats = available_seats + 1,
                status = 'Available'
            WHERE slot_id = ?
            """,
            (booking["old_slot_id"],),
        )

        connection.execute(
            """
            UPDATE examination_slots
            SET available_seats = available_seats - 1,
                status = CASE
                    WHEN available_seats - 1 = 0 THEN 'Full'
                    ELSE 'Available'
                END
            WHERE slot_id = ?
            """,
            (new_slot["slot_id"],),
        )

        connection.execute(
            "UPDATE bookings SET slot_id = ? WHERE booking_id = ?",
            (new_slot["slot_id"], booking_id),
        )

        connection.commit()
        return jsonify({"message": "Examiner reassigned successfully."}), 200

    except Exception:
        connection.rollback()
        return jsonify({"message": "Examiner reassignment failed."}), 500

    finally:
        connection.close()


@admin_bp.route("/reminders/send-now", methods=["POST"])
@admin_required
def trigger_daily_reminders():
    """Queues examination reminder emails for a selected date."""

    data = request.get_json(silent=True) or {}
    exam_date = data.get("exam_date")

    if not exam_date:
        return jsonify({"message": "Examination date is required."}), 400

    try:
        date.fromisoformat(exam_date)
    except ValueError:
        return jsonify({"message": "Invalid examination date."}), 400

    task = send_daily_reminders.delay(exam_date)

    return (
        jsonify(
            {"message": "Examination reminders have been queued.", "task_id": task.id}
        ),
        202,
    )


@admin_bp.route("/reports/monthly/send-now", methods=["POST"])
@admin_required
def trigger_monthly_report():
    task = generate_monthly_report.delay()

    return (
        jsonify(
            {
                "message": "Monthly examination report has been queued.",
                "task_id": task.id,
            }
        ),
        202,
    )
