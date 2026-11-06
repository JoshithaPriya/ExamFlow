"""Generates and emails monthly examination reports to the Admin."""

import sqlite3
from config import Config
from celery_app import celery
from tasks.email_utils import send_email


@celery.task(name="tasks.report_tasks.generate_monthly_report")
def generate_monthly_report():
    """Generates monthly examination statistics and emails an HTML report to Admin."""

    connection = sqlite3.connect(Config.DATABASE_PATH)
    connection.row_factory = sqlite3.Row

    try:
        stats = connection.execute("""
            SELECT
                COUNT(DISTINCT s.exam_id) AS exams_conducted,
                COUNT(DISTINCT ev.student_id) AS students_evaluated,
                COUNT(DISTINCT CASE WHEN b.status = 'Completed'
                    THEN b.booking_id END) AS completed_bookings,
                COUNT(DISTINCT CASE WHEN b.status = 'Booked'
                    AND ev.evaluation_id IS NULL
                    THEN b.booking_id END) AS pending_evaluations
            FROM examination_slots s
            LEFT JOIN bookings b ON b.slot_id = s.slot_id
            LEFT JOIN evaluations ev ON ev.booking_id = b.booking_id
            WHERE s.exam_date >= date('now', 'start of month', '-1 month')
            AND s.exam_date < date('now', 'start of month')
            """).fetchone()

        active_examiners = connection.execute("""
            SELECT u.full_name, COUNT(ev.evaluation_id) AS evaluations_count
            FROM evaluations ev
            JOIN users u ON ev.examiner_id = u.user_id
            WHERE ev.evaluation_date >= date('now', 'start of month', '-1 month')
            AND ev.evaluation_date < date('now', 'start of month')
            GROUP BY ev.examiner_id
            ORDER BY evaluations_count DESC
            LIMIT 5
            """).fetchall()

        examiner_rows = "".join(
            f"<tr><td>{row['full_name']}</td><td>{row['evaluations_count']}</td></tr>"
            for row in active_examiners
        )

        html = f"""
        <html>
        <body>
            <h2>ExamFlow Monthly Examination Report</h2>
            <h3>Previous Month Statistics</h3>
            <p>Examinations conducted: {stats['exams_conducted']}</p>
            <p>Students evaluated: {stats['students_evaluated']}</p>
            <p>Completed bookings: {stats['completed_bookings']}</p>
            <p>Pending evaluations: {stats['pending_evaluations']}</p>
            <h3>Most Active Examiners</h3>
            <table border="1" cellpadding="8">
                <tr><th>Examiner</th><th>Evaluations</th></tr>
                {examiner_rows}
            </table>
        </body>
        </html>
        """

        send_email(
            Config.ADMIN_EMAIL, "ExamFlow Monthly Examination Report", html, html=True
        )

        return {"message": "Monthly report emailed successfully."}

    finally:
        connection.close()
