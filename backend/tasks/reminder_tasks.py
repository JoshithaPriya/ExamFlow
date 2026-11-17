"""Handles scheduled examination reminder emails."""

import sqlite3
import logging
from datetime import date, timedelta

from config import Config
from celery_app import celery
from tasks.email_utils import send_email

logger = logging.getLogger(__name__)


@celery.task(name="tasks.reminder_tasks.send_daily_reminders")
def send_daily_reminders(exam_date=None):
    """Emails students about examinations scheduled for tomorrow."""
    target_date = (
        date.fromisoformat(exam_date)
        if exam_date
        else date.today() + timedelta(days=1)
    )

    tomorrow = target_date.isoformat()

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

        records = [dict(record) for record in records]

    finally:
        connection.close()

    sent = 0
    failed = 0

    for record in records:
        body = (
            f"Hello {record['full_name']},\n\n"
            "This is a reminder for your upcoming examination.\n\n"
            f"Examination: {record['exam_name']}\n"
            f"Date: {record['exam_date']}\n"
            f"Time: {record['start_time']} - {record['end_time']}\n"
            f"Examiner: {record['examiner_name']}\n"
            f"Instructions: {record['instructions'] or 'No additional instructions'}\n\n"
            "Please be prepared.\nExamFlow"
        )

        try:
            send_email(record["email"], "ExamFlow: Examination Reminder", body)
            sent += 1

            logger.info(
    "REMINDER EMAIL SENT | Student: %s | Email: %s | Examination: %s | Date: %s",
    record["full_name"],
    record["email"],
    record["exam_name"],
    record["exam_date"]
)

            print(f"SUCCESS: Reminder email sent to {record['email']}")

        except Exception:
            failed += 1
            logger.exception(
                "Failed to send examination reminder to %s", record["email"]
            )

    logger.info("Daily reminders completed. Sent: %s, Failed: %s", sent, failed)
    print(
        f"DAILY REMINDER TASK COMPLETED | "
        f"Found: {len(records)} | Sent: {sent} | Failed: {failed}"
    )
    return {
        "reminders_found": len(records),
        "reminders_sent": sent,
        "reminders_failed": failed,
    }
