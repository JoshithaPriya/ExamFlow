"""Handles scheduled examination reminder emails."""

import sqlite3
from datetime import date, timedelta
from config import Config
from celery_app import celery
from tasks.email_utils import send_email


@celery.task(name="tasks.reminder_tasks.send_daily_reminders")
def send_daily_reminders():
    """Emails students about their examinations scheduled for tomorrow."""

    tomorrow = (date.today() + timedelta(days=1)).isoformat()
    connection = sqlite3.connect(Config.DATABASE_PATH)
    connection.row_factory = sqlite3.Row

    try:
        records = connection.execute(
            """
            SELECT u.email, u.full_name, e.exam_name,
                   s.exam_date, s.start_time, s.end_time,
                   examiner.full_name AS examiner_name,
                   e.instructions
            FROM bookings b
            JOIN users u ON b.student_id = u.user_id
            JOIN examination_slots s ON b.slot_id = s.slot_id
            JOIN examinations e ON s.exam_id = e.exam_id
            JOIN users examiner ON s.examiner_id = examiner.user_id
            WHERE b.status = 'Booked'
            AND s.exam_date = ?
            AND u.status = 'active'
            """,
            (tomorrow,),
        ).fetchall()

        sent = 0

        for record in records:
            body = (
                f"Hello {record['full_name']},\n\n"
                f"This is a reminder for your upcoming examination.\n"
                f"Examination: {record['exam_name']}\n"
                f"Date: {record['exam_date']}\n"
                f"Time: {record['start_time']} - {record['end_time']}\n"
                f"Examiner: {record['examiner_name']}\n"
                f"Instructions: {record['instructions'] or 'No additional instructions'}\n\n"
                "Please be prepared.\nExamFlow"
            )

            send_email(record["email"], "ExamFlow: Examination Reminder", body)
            sent += 1

        return {"reminders_sent": sent}

    finally:
        connection.close()
