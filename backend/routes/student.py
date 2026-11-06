"""Provides Student dashboard, examination booking, history and result APIs."""

from flask import Blueprint, jsonify, request, session
from database.connection import get_db_connection
from routes.auth import role_required
from tasks.export_tasks import export_student_history

student_bp = Blueprint("student", __name__, url_prefix="/api/student")


@student_bp.route("/dashboard", methods=["GET"])
@role_required("student")
def student_dashboard():
    """Returns dashboard counts for the logged-in Student."""

    student_id = session["user_id"]
    connection = get_db_connection()

    try:
        upcoming = connection.execute(
            """
            SELECT COUNT(*)
            FROM bookings b
            JOIN examination_slots s ON b.slot_id = s.slot_id
            WHERE b.student_id = ? AND b.status = 'Booked'
            AND datetime(s.exam_date || ' ' || s.start_time) >= datetime('now', 'localtime')
            """,
            (student_id,),
        ).fetchone()[0]

        completed = connection.execute(
            """
            SELECT COUNT(*) FROM bookings
            WHERE student_id = ? AND status = 'Completed'
            """,
            (student_id,),
        ).fetchone()[0]

        published_results = connection.execute(
            """
            SELECT COUNT(*)
            FROM evaluations ev
            JOIN examinations e ON e.exam_id = (
                SELECT s.exam_id
                FROM bookings b
                JOIN examination_slots s ON b.slot_id = s.slot_id
                WHERE b.booking_id = ev.booking_id
            )
            WHERE ev.student_id = ? AND e.results_published = 1
            """,
            (student_id,),
        ).fetchone()[0]

        return (
            jsonify(
                {
                    "upcoming_examinations": upcoming,
                    "completed_examinations": completed,
                    "published_results": published_results,
                }
            ),
            200,
        )

    finally:
        connection.close()


@student_bp.route("/examinations", methods=["GET"])
@role_required("student")
def available_examinations():
    """Lists examinations currently open for student slot booking."""

    connection = get_db_connection()

    try:
        exams = connection.execute("""
            SELECT e.exam_id, e.exam_name, e.exam_type,
                   e.duration, e.maximum_marks, c.course_name
            FROM examinations e
            JOIN courses c ON e.course_id = c.course_id
            WHERE e.status = 'Booking Open'
            AND datetime('now', 'localtime') BETWEEN
                datetime(e.slot_booking_start) AND datetime(e.slot_booking_end)
            ORDER BY e.exam_name
            """).fetchall()

        return jsonify([dict(exam) for exam in exams]), 200

    finally:
        connection.close()


@student_bp.route("/examinations/<int:exam_id>/slots", methods=["GET"])
@role_required("student")
def available_slots(exam_id):
    """Lists available slots for an examination open for booking."""

    connection = get_db_connection()

    try:
        exam = connection.execute(
            """
            SELECT exam_id FROM examinations
            WHERE exam_id = ? AND status = 'Booking Open'
            AND datetime('now', 'localtime') BETWEEN
                datetime(slot_booking_start) AND datetime(slot_booking_end)
            """,
            (exam_id,),
        ).fetchone()

        if not exam:
            return jsonify({"message": "Examination booking is not open."}), 400

        slots = connection.execute(
            """
            SELECT s.slot_id, s.exam_date, s.start_time, s.end_time,
                   s.maximum_capacity, s.available_seats,
                   u.full_name AS examiner_name
            FROM examination_slots s
            JOIN users u ON s.examiner_id = u.user_id
            WHERE s.exam_id = ? AND s.status = 'Available'
            AND s.available_seats > 0
            ORDER BY s.exam_date, s.start_time
            """,
            (exam_id,),
        ).fetchall()

        return jsonify([dict(slot) for slot in slots]), 200

    finally:
        connection.close()


@student_bp.route("/bookings", methods=["POST"])
@role_required("student")
def book_slot():
    """Books an available slot while preventing duplicate bookings and overbooking."""

    data = request.get_json(silent=True) or {}
    slot_id = data.get("slot_id")

    if not slot_id:
        return jsonify({"message": "Slot ID is required."}), 400

    student_id = session["user_id"]
    connection = get_db_connection()

    try:
        connection.execute("BEGIN IMMEDIATE")

        slot = connection.execute(
            """
            SELECT s.*, e.status AS exam_status,
                   e.slot_booking_start, e.slot_booking_end
            FROM examination_slots s
            JOIN examinations e ON s.exam_id = e.exam_id
            WHERE s.slot_id = ?
            """,
            (slot_id,),
        ).fetchone()

        if not slot:
            connection.rollback()
            return jsonify({"message": "Slot not found."}), 404

        if (
            slot["exam_status"] != "Booking Open"
            or connection.execute(
                """
                SELECT 1 WHERE datetime('now', 'localtime')
                NOT BETWEEN datetime(?) AND datetime(?)
                """,
                (slot["slot_booking_start"], slot["slot_booking_end"]),
            ).fetchone()
        ):
            connection.rollback()
            return jsonify({"message": "Booking is not open."}), 400

        existing = connection.execute(
            """
            SELECT b.booking_id
            FROM bookings b
            JOIN examination_slots s ON b.slot_id = s.slot_id
            WHERE b.student_id = ? AND s.exam_id = ?
            AND b.status = 'Booked'
            """,
            (student_id, slot["exam_id"]),
        ).fetchone()

        if existing:
            connection.rollback()
            return (
                jsonify(
                    {
                        "message": "You already have an active booking for this examination."
                    }
                ),
                409,
            )

        if slot["status"] != "Available" or slot["available_seats"] <= 0:
            connection.rollback()
            return jsonify({"message": "This slot is full or unavailable."}), 400

        connection.execute(
            """
            INSERT INTO bookings (student_id, slot_id, status)
            VALUES (?, ?, 'Booked')
            """,
            (student_id, slot_id),
        )

        connection.execute(
            """
            UPDATE examination_slots
            SET available_seats = available_seats - 1,
                status = CASE
                    WHEN available_seats - 1 = 0 THEN 'Full'
                    ELSE 'Available'
                END
            WHERE slot_id = ? AND available_seats > 0
            """,
            (slot_id,),
        )

        connection.commit()

        return jsonify({"message": "Examination slot booked successfully."}), 201

    except Exception:
        connection.rollback()
        return jsonify({"message": "Booking failed."}), 500

    finally:
        connection.close()


@student_bp.route("/bookings", methods=["GET"])
@role_required("student")
def get_bookings():
    """Returns the logged-in Student's booking history."""

    connection = get_db_connection()

    try:
        bookings = connection.execute(
            """
            SELECT b.booking_id, b.booking_date, b.status,
                   s.slot_id, s.exam_date, s.start_time, s.end_time,
                   e.exam_id, e.exam_name, c.course_name,
                   u.full_name AS examiner_name
            FROM bookings b
            JOIN examination_slots s ON b.slot_id = s.slot_id
            JOIN examinations e ON s.exam_id = e.exam_id
            JOIN courses c ON e.course_id = c.course_id
            JOIN users u ON s.examiner_id = u.user_id
            WHERE b.student_id = ?
            ORDER BY s.exam_date DESC, s.start_time DESC
            """,
            (session["user_id"],),
        ).fetchall()

        return jsonify([dict(booking) for booking in bookings]), 200

    finally:
        connection.close()


@student_bp.route("/bookings/<int:booking_id>/cancel", methods=["PATCH"])
@role_required("student")
def cancel_booking(booking_id):
    """Cancels an eligible booking and restores the slot's available seat."""

    connection = get_db_connection()

    try:
        connection.execute("BEGIN IMMEDIATE")

        booking = connection.execute(
            """
            SELECT b.booking_id, b.slot_id, b.status,
                   e.slot_booking_end
            FROM bookings b
            JOIN examination_slots s ON b.slot_id = s.slot_id
            JOIN examinations e ON s.exam_id = e.exam_id
            WHERE b.booking_id = ? AND b.student_id = ?
            """,
            (booking_id, session["user_id"]),
        ).fetchone()

        if not booking or booking["status"] != "Booked":
            connection.rollback()
            return jsonify({"message": "Active booking not found."}), 404

        deadline_passed = connection.execute(
            """
            SELECT datetime('now', 'localtime') > datetime(?)
            """,
            (booking["slot_booking_end"],),
        ).fetchone()[0]

        if deadline_passed:
            connection.rollback()
            return (
                jsonify({"message": "Booking cancellation deadline has passed."}),
                400,
            )

        connection.execute(
            "UPDATE bookings SET status = 'Cancelled' WHERE booking_id = ?",
            (booking_id,),
        )

        connection.execute(
            """
            UPDATE examination_slots
            SET available_seats = available_seats + 1,
                status = 'Available'
            WHERE slot_id = ? AND status != 'Cancelled'
            """,
            (booking["slot_id"],),
        )

        connection.commit()

        return jsonify({"message": "Booking cancelled successfully."}), 200

    except Exception:
        connection.rollback()
        return jsonify({"message": "Cancellation failed."}), 500

    finally:
        connection.close()


@student_bp.route("/results", methods=["GET"])
@role_required("student")
def get_results():
    """Returns published examination marks and examiner feedback."""

    connection = get_db_connection()

    try:
        results = connection.execute(
            """
            SELECT e.exam_name, c.course_name,
                   s.exam_date, ev.total_marks,
                   ev.remarks, ev.evaluation_date,
                   u.full_name AS examiner_name
            FROM evaluations ev
            JOIN bookings b ON ev.booking_id = b.booking_id
            JOIN examination_slots s ON b.slot_id = s.slot_id
            JOIN examinations e ON s.exam_id = e.exam_id
            JOIN courses c ON e.course_id = c.course_id
            JOIN users u ON ev.examiner_id = u.user_id
            WHERE ev.student_id = ? AND ev.status = 'Submitted'
            AND e.results_published = 1
            ORDER BY s.exam_date DESC
            """,
            (session["user_id"],),
        ).fetchall()

        return jsonify([dict(result) for result in results]), 200

    finally:
        connection.close()


@student_bp.route("/export-history", methods=["POST"])
@role_required("student")
def request_history_export():
    """Queues an asynchronous CSV export for the logged-in Student."""

    task = export_student_history.delay(session["user_id"])

    return (
        jsonify({"message": "Your CSV export has been queued.", "task_id": task.id}),
        202,
    )
