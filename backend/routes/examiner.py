"""Provides Examiner dashboard, examination, slot and student APIs."""

from flask import Blueprint, jsonify, request, session
from database.connection import get_db_connection
from routes.auth import role_required

examiner_bp = Blueprint("examiner", __name__, url_prefix="/api/examiner")


@examiner_bp.route("/dashboard", methods=["GET"])
@role_required("examiner")
def examiner_dashboard():
    """Returns dashboard counts for the logged-in Examiner."""

    examiner_id = session["user_id"]
    connection = get_db_connection()

    try:
        assigned_exams = connection.execute(
            "SELECT COUNT(DISTINCT exam_id) FROM examination_slots WHERE examiner_id = ?",
            (examiner_id,),
        ).fetchone()[0]

        total_slots = connection.execute(
            "SELECT COUNT(*) FROM examination_slots WHERE examiner_id = ?",
            (examiner_id,),
        ).fetchone()[0]

        booked_students = connection.execute(
            """
            SELECT COUNT(*) FROM bookings b
            JOIN examination_slots s ON b.slot_id = s.slot_id
            WHERE s.examiner_id = ? AND b.status = 'Booked'
            """,
            (examiner_id,),
        ).fetchone()[0]

        pending_evaluations = connection.execute(
            """
            SELECT COUNT(*) FROM bookings b
            JOIN examination_slots s ON b.slot_id = s.slot_id
            LEFT JOIN evaluations e ON e.booking_id = b.booking_id
            WHERE s.examiner_id = ? AND b.status = 'Booked'
            AND (e.evaluation_id IS NULL OR e.status = 'Pending')
            """,
            (examiner_id,),
        ).fetchone()[0]

        return (
            jsonify(
                {
                    "assigned_exams": assigned_exams,
                    "total_slots": total_slots,
                    "booked_students": booked_students,
                    "pending_evaluations": pending_evaluations,
                }
            ),
            200,
        )

    finally:
        connection.close()


@examiner_bp.route("/examinations", methods=["GET"])
@role_required("examiner")
def get_assigned_examinations():
    """Lists examinations available for slot creation."""

    connection = get_db_connection()

    try:
        exams = connection.execute("""
            SELECT e.exam_id, e.exam_name, e.exam_type,
                   e.duration, e.maximum_marks, e.status,
                   c.course_name
            FROM examinations e
            JOIN courses c ON e.course_id = c.course_id
            WHERE e.status = 'Slot Creation'
            ORDER BY e.exam_id DESC
            """).fetchall()

        return jsonify([dict(exam) for exam in exams]), 200

    finally:
        connection.close()


@examiner_bp.route("/slots", methods=["POST"])
@role_required("examiner")
def create_slot():
    """Creates an examination slot during the permitted slot-creation window."""

    data = request.get_json(silent=True) or {}

    required = ["exam_id", "exam_date", "start_time", "end_time", "maximum_capacity"]

    if any(data.get(field) in (None, "") for field in required):
        return jsonify({"message": "All slot details are required."}), 400

    try:
        capacity = int(data["maximum_capacity"])
        if capacity <= 0 or data["start_time"] >= data["end_time"]:
            raise ValueError()
    except (ValueError, TypeError):
        return jsonify({"message": "Invalid capacity or time range."}), 400

    examiner_id = session["user_id"]
    connection = get_db_connection()

    try:
        exam = connection.execute(
            """
            SELECT * FROM examinations
            WHERE exam_id = ? AND status = 'Slot Creation'
            AND datetime('now', 'localtime') BETWEEN
                datetime(slot_creation_start) AND datetime(slot_creation_end)
            """,
            (data["exam_id"],),
        ).fetchone()

        if not exam:
            return (
                jsonify({"message": "Slot creation is not open for this examination."}),
                400,
            )

        cursor = connection.execute(
            """
            INSERT INTO examination_slots (
                exam_id, examiner_id, exam_date, start_time,
                end_time, maximum_capacity, available_seats, meeting_link
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                data["exam_id"],
                examiner_id,
                data["exam_date"],
                data["start_time"],
                data["end_time"],
                capacity,
                capacity,
                data.get("meeting_link"),
            ),
        )

        connection.commit()

        return (
            jsonify(
                {"message": "Slot created successfully.", "slot_id": cursor.lastrowid}
            ),
            201,
        )

    except Exception:
        connection.rollback()
        return jsonify({"message": "Slot creation failed."}), 500

    finally:
        connection.close()


@examiner_bp.route("/slots", methods=["GET"])
@role_required("examiner")
def get_my_slots():
    """Lists slots created by the logged-in Examiner."""

    connection = get_db_connection()

    try:
        slots = connection.execute(
            """
            SELECT s.*, e.exam_name
            FROM examination_slots s
            JOIN examinations e ON s.exam_id = e.exam_id
            WHERE s.examiner_id = ?
            ORDER BY s.exam_date, s.start_time
            """,
            (session["user_id"],),
        ).fetchall()

        return jsonify([dict(slot) for slot in slots]), 200

    finally:
        connection.close()


@examiner_bp.route("/slots/<int:slot_id>", methods=["PUT"])
@role_required("examiner")
def update_slot(slot_id):
    """Updates an Examiner's slot before student booking begins."""

    data = request.get_json(silent=True) or {}
    connection = get_db_connection()

    try:
        slot = connection.execute(
            """
            SELECT s.*, e.status AS exam_status
            FROM examination_slots s
            JOIN examinations e ON s.exam_id = e.exam_id
            WHERE s.slot_id = ? AND s.examiner_id = ?
            """,
            (slot_id, session["user_id"]),
        ).fetchone()

        if not slot:
            return jsonify({"message": "Slot not found."}), 404

        if (
            slot["exam_status"] != "Slot Creation"
            or slot["available_seats"] != slot["maximum_capacity"]
        ):
            return (
                jsonify({"message": "Slot cannot be changed after booking starts."}),
                400,
            )

        exam_date = data.get("exam_date", slot["exam_date"])
        start_time = data.get("start_time", slot["start_time"])
        end_time = data.get("end_time", slot["end_time"])
        capacity = data.get("maximum_capacity", slot["maximum_capacity"])
        meeting_link = data.get("meeting_link", slot["meeting_link"])

        capacity = int(capacity)

        if capacity <= 0 or start_time >= end_time:
            return jsonify({"message": "Invalid slot details."}), 400

        connection.execute(
            """
            UPDATE examination_slots
            SET exam_date = ?, start_time = ?, end_time = ?,
                maximum_capacity = ?, available_seats = ?, meeting_link = ?
            WHERE slot_id = ?
            """,
            (
                exam_date,
                start_time,
                end_time,
                capacity,
                capacity,
                meeting_link,
                slot_id,
            ),
        )

        connection.commit()
        return jsonify({"message": "Slot updated successfully."}), 200

    except (ValueError, TypeError):
        return jsonify({"message": "Invalid slot capacity."}), 400

    finally:
        connection.close()


@examiner_bp.route("/slots/<int:slot_id>", methods=["DELETE"])
@role_required("examiner")
def delete_slot(slot_id):
    """Deletes an Examiner's unbooked slot during slot creation."""

    connection = get_db_connection()

    try:
        slot = connection.execute(
            """
            SELECT s.slot_id, e.status AS exam_status
            FROM examination_slots s
            JOIN examinations e ON s.exam_id = e.exam_id
            WHERE s.slot_id = ? AND s.examiner_id = ?
            """,
            (slot_id, session["user_id"]),
        ).fetchone()

        if not slot:
            return jsonify({"message": "Slot not found."}), 404

        if slot["exam_status"] != "Slot Creation":
            return jsonify({"message": "Slot deletion is closed."}), 400

        bookings = connection.execute(
            "SELECT COUNT(*) FROM bookings WHERE slot_id = ? AND status = 'Booked'",
            (slot_id,),
        ).fetchone()[0]

        if bookings:
            return jsonify({"message": "Cannot delete a booked slot."}), 400

        connection.execute(
            "DELETE FROM examination_slots WHERE slot_id = ?", (slot_id,)
        )

        connection.commit()
        return jsonify({"message": "Slot deleted successfully."}), 200

    finally:
        connection.close()


@examiner_bp.route("/slots/<int:slot_id>/students", methods=["GET"])
@role_required("examiner")
def get_booked_students(slot_id):
    """Lists students booked into a slot owned by the Examiner."""

    connection = get_db_connection()

    try:
        slot = connection.execute(
            """
            SELECT slot_id FROM examination_slots
            WHERE slot_id = ? AND examiner_id = ?
            """,
            (slot_id, session["user_id"]),
        ).fetchone()

        if not slot:
            return jsonify({"message": "Slot not found."}), 404

        students = connection.execute(
            """
            SELECT b.booking_id, b.status AS booking_status,
                   u.user_id AS student_id, u.full_name, u.email,
                   u.contact_number
            FROM bookings b
            JOIN users u ON b.student_id = u.user_id
            WHERE b.slot_id = ?
            ORDER BY u.full_name
            """,
            (slot_id,),
        ).fetchall()

        return jsonify([dict(student) for student in students]), 200

    finally:
        connection.close()


@examiner_bp.route("/evaluations", methods=["POST"])
@role_required("examiner")
def submit_evaluation():
    """Evaluates a booked student using the examination rubric."""

    data = request.get_json(silent=True) or {}

    booking_id = data.get("booking_id")
    criteria = data.get("criteria")
    remarks = data.get("remarks", "")

    if not booking_id or not isinstance(criteria, list) or not criteria:
        return (
            jsonify({"message": "Booking ID and evaluation criteria are required."}),
            400,
        )

    connection = get_db_connection()

    try:
        booking = connection.execute(
            """
            SELECT b.booking_id, b.student_id, b.status,
                   s.exam_id, s.examiner_id, e.maximum_marks
            FROM bookings b
            JOIN examination_slots s ON b.slot_id = s.slot_id
            JOIN examinations e ON s.exam_id = e.exam_id
            WHERE b.booking_id = ? AND s.examiner_id = ?
            """,
            (booking_id, session["user_id"]),
        ).fetchone()

        if not booking:
            return (
                jsonify({"message": "Booking not found or not assigned to you."}),
                404,
            )

        if booking["status"] != "Booked":
            return jsonify({"message": "This booking cannot be evaluated."}), 400

        if connection.execute(
            "SELECT evaluation_id FROM evaluations WHERE booking_id = ? AND status = 'Submitted'",
            (booking_id,),
        ).fetchone():
            return jsonify({"message": "Evaluation has already been submitted."}), 409

        total_marks = 0
        validated_criteria = []
        seen_rubrics = set()

        for item in criteria:
            rubric_id = item.get("rubric_id")

            if not rubric_id or rubric_id in seen_rubrics:
                return jsonify({"message": "Invalid or duplicate rubric."}), 400

            try:
                marks = float(item.get("marks_obtained"))
                if marks < 0:
                    raise ValueError()
            except (ValueError, TypeError):
                return jsonify({"message": "Invalid marks obtained."}), 400

            rubric = connection.execute(
                """
                SELECT rubric_id, maximum_marks
                FROM examination_rubrics
                WHERE rubric_id = ? AND exam_id = ?
                """,
                (rubric_id, booking["exam_id"]),
            ).fetchone()

            if not rubric or marks > rubric["maximum_marks"]:
                return (
                    jsonify({"message": "Invalid rubric or marks exceed its maximum."}),
                    400,
                )

            seen_rubrics.add(rubric_id)
            total_marks += marks
            validated_criteria.append((rubric_id, marks))

        if total_marks > booking["maximum_marks"]:
            return (
                jsonify({"message": "Total marks exceed examination maximum marks."}),
                400,
            )

        cursor = connection.execute(
            """
            INSERT INTO evaluations (
                booking_id, student_id, examiner_id,
                total_marks, remarks, status
            )
            VALUES (?, ?, ?, ?, ?, 'Submitted')
            """,
            (
                booking_id,
                booking["student_id"],
                session["user_id"],
                total_marks,
                remarks,
            ),
        )

        evaluation_id = cursor.lastrowid

        for rubric_id, marks in validated_criteria:
            connection.execute(
                """
                INSERT INTO evaluation_criteria (
                    evaluation_id, rubric_id, marks_obtained
                )
                VALUES (?, ?, ?)
                """,
                (evaluation_id, rubric_id, marks),
            )

        connection.execute(
            "UPDATE bookings SET status = 'Completed' WHERE booking_id = ?",
            (booking_id,),
        )

        connection.commit()

        return (
            jsonify(
                {
                    "message": "Evaluation submitted successfully.",
                    "evaluation_id": evaluation_id,
                    "total_marks": total_marks,
                }
            ),
            201,
        )

    except Exception:
        connection.rollback()
        return jsonify({"message": "Evaluation submission failed."}), 500

    finally:
        connection.close()


@examiner_bp.route("/evaluations", methods=["GET"])
@role_required("examiner")
def get_my_evaluations():
    """Lists evaluations submitted by the logged-in Examiner."""

    connection = get_db_connection()

    try:
        evaluations = connection.execute(
            """
            SELECT ev.*, u.full_name AS student_name,
                   ex.exam_name, b.booking_id
            FROM evaluations ev
            JOIN users u ON ev.student_id = u.user_id
            JOIN bookings b ON ev.booking_id = b.booking_id
            JOIN examination_slots s ON b.slot_id = s.slot_id
            JOIN examinations ex ON s.exam_id = ex.exam_id
            WHERE ev.examiner_id = ?
            ORDER BY ev.evaluation_date DESC
            """,
            (session["user_id"],),
        ).fetchall()

        return jsonify([dict(item) for item in evaluations]), 200

    finally:
        connection.close()


@examiner_bp.route("/evaluations/pending", methods=["GET"])
@role_required("examiner")
def get_pending_evaluations():
    """Lists booked students awaiting evaluation by the logged-in Examiner."""

    examiner_id = session["user_id"]
    connection = get_db_connection()

    try:
        bookings = connection.execute(
            """
            SELECT
                b.booking_id,
                b.status AS booking_status,
                u.user_id AS student_id,
                u.full_name AS student_name,
                u.email AS student_email,
                u.contact_number,
                s.slot_id,
                s.exam_date,
                s.start_time,
                s.end_time,
                e.exam_id,
                e.exam_name,
                e.maximum_marks,
                c.course_name
            FROM bookings b
            JOIN users u ON b.student_id = u.user_id
            JOIN examination_slots s ON b.slot_id = s.slot_id
            JOIN examinations e ON s.exam_id = e.exam_id
            JOIN courses c ON e.course_id = c.course_id
            WHERE s.examiner_id = ?
              AND b.status = 'Booked'
              AND NOT EXISTS (
                  SELECT 1
                  FROM evaluations ev
                  WHERE ev.booking_id = b.booking_id
                    AND ev.status = 'Submitted'
              )
            ORDER BY s.exam_date, s.start_time
            """,
            (examiner_id,),
        ).fetchall()

        results = []

        for booking in bookings:
            booking_data = dict(booking)

            rubric = connection.execute(
                """
                SELECT rubric_id, criterion_name,
                       description, maximum_marks, weightage
                FROM examination_rubrics
                WHERE exam_id = ?
                ORDER BY rubric_id
                """,
                (booking_data["exam_id"],),
            ).fetchall()

            booking_data["rubric"] = [dict(item) for item in rubric]

            results.append(booking_data)

        return jsonify(results), 200

    finally:
        connection.close()
