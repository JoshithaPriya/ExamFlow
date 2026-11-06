"""Generates and emails student examination history CSV exports."""

import csv
import os
import sqlite3
from config import Config
from celery_app import celery
from tasks.email_utils import send_email_with_attachment


@celery.task(name="tasks.export_tasks.export_student_history")
def export_student_history(student_id):
    """Generates a student's examination history CSV and emails it as an attachment."""

    connection = sqlite3.connect(Config.DATABASE_PATH)
    connection.row_factory = sqlite3.Row

    try:
        student = connection.execute(
            "SELECT full_name, email FROM users WHERE user_id = ? AND role = 'student'",
            (student_id,),
        ).fetchone()

        if not student:
            return {"message": "Student not found."}

        records = connection.execute(
            """
            SELECT u.user_id AS student_id,
                   e.exam_name AS examination_name,
                   c.course_name AS course,
                   s.exam_date AS examination_date,
                   examiner.full_name AS examiner,
                   ev.total_marks AS marks_obtained,
                   b.status AS booking_status
            FROM bookings b
            JOIN users u ON b.student_id = u.user_id
            JOIN examination_slots s ON b.slot_id = s.slot_id
            JOIN examinations e ON s.exam_id = e.exam_id
            JOIN courses c ON e.course_id = c.course_id
            JOIN users examiner ON s.examiner_id = examiner.user_id
            LEFT JOIN evaluations ev ON ev.booking_id = b.booking_id
            WHERE b.student_id = ?
            ORDER BY s.exam_date DESC
            """,
            (student_id,),
        ).fetchall()

        export_directory = os.path.join(
            os.path.dirname(Config.DATABASE_PATH), "exports"
        )
        os.makedirs(export_directory, exist_ok=True)

        file_path = os.path.join(
            export_directory, f"student_{student_id}_exam_history.csv"
        )

        with open(file_path, "w", newline="", encoding="utf-8-sig") as file:
            writer = csv.writer(file)
            writer.writerow(
                [
                    "Student ID",
                    "Examination Name",
                    "Course",
                    "Examination Date",
                    "Examiner",
                    "Marks Obtained",
                    "Booking Status",
                ]
            )

            for record in records:
                writer.writerow(list(record))

        send_email_with_attachment(
            student["email"],
            "ExamFlow: Your Examination History Export",
            "Your requested examination history CSV is attached.",
            file_path,
        )

        return {
            "message": "CSV generated and emailed successfully.",
            "file_path": file_path,
        }

    finally:
        connection.close()
