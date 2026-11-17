"""Generates and emails monthly examination reports to the Admin."""

import sqlite3
from config import Config
from celery_app import celery
from tasks.email_utils import send_email


@celery.task(name="tasks.report_tasks.generate_monthly_report")
def generate_monthly_report():
    """Generates examination statistics from previous month's start until today."""

    connection = sqlite3.connect(Config.DATABASE_PATH)
    connection.row_factory = sqlite3.Row

    try:
        period = connection.execute("""
            SELECT
                date('now', 'start of month', '-1 month') AS start_date,
                date('now') AS end_date
        """).fetchone()

        start_date = period["start_date"]
        end_date = period["end_date"]

        # Examinations scheduled within the reporting period
        exams = connection.execute(
            """
            SELECT COUNT(DISTINCT exam_id) AS total
            FROM examination_slots
            WHERE exam_date >= ? AND exam_date <= ?
        """,
            (start_date, end_date),
        ).fetchone()

        # Students evaluated within the reporting period
        evaluated = connection.execute(
            """
            SELECT
                COUNT(DISTINCT student_id) AS total
            FROM evaluations
            WHERE date(evaluation_date) >= ?
              AND date(evaluation_date) <= ?
        """,
            (start_date, end_date),
        ).fetchone()

        # Completed bookings with evaluations in the reporting period
        completed = connection.execute(
            """
            SELECT COUNT(DISTINCT b.booking_id) AS total
            FROM bookings b
            JOIN evaluations ev ON ev.booking_id = b.booking_id
            WHERE b.status = 'Completed'
              AND date(ev.evaluation_date) >= ?
              AND date(ev.evaluation_date) <= ?
        """,
            (start_date, end_date),
        ).fetchone()

        # Pending evaluations for examinations scheduled in the period
        pending = connection.execute(
            """
            SELECT COUNT(DISTINCT b.booking_id) AS total
            FROM bookings b
            JOIN examination_slots s ON s.slot_id = b.slot_id
            LEFT JOIN evaluations ev ON ev.booking_id = b.booking_id
            WHERE b.status = 'Booked'
              AND ev.evaluation_id IS NULL
              AND s.exam_date >= ?
              AND s.exam_date <= ?
        """,
            (start_date, end_date),
        ).fetchone()

        # Most active examiners based on evaluation date
        active_examiners = connection.execute(
            """
            SELECT
                u.full_name,
                COUNT(ev.evaluation_id) AS evaluations_count
            FROM evaluations ev
            JOIN users u ON u.user_id = ev.examiner_id
            WHERE date(ev.evaluation_date) >= ?
              AND date(ev.evaluation_date) <= ?
            GROUP BY ev.examiner_id
            ORDER BY evaluations_count DESC
            LIMIT 5
        """,
            (start_date, end_date),
        ).fetchall()

        examiner_rows = "".join(
            f"<tr><td>{row['full_name']}</td>"
            f"<td>{row['evaluations_count']}</td></tr>"
            for row in active_examiners
        )

        if not examiner_rows:
            examiner_rows = "<tr><td colspan='2'>No evaluations recorded</td></tr>"

        html = f"""
        <html>
        <body>
            <h2>ExamFlow Monthly Examination Report</h2>

            <h3>Examination Statistics</h3>

            <p><strong>Reporting Period:</strong>
            {start_date} to {end_date}</p>

            <p>Examinations conducted: {exams['total']}</p>
            <p>Students evaluated: {evaluated['total']}</p>
            <p>Completed bookings: {completed['total']}</p>
            <p>Pending evaluations: {pending['total']}</p>

            <h3>Most Active Examiners</h3>

            <table border="1" cellpadding="8">
                <tr>
                    <th>Examiner</th>
                    <th>Evaluations</th>
                </tr>
                {examiner_rows}
            </table>
        </body>
        </html>
        """

        send_email(
            Config.ADMIN_EMAIL, "ExamFlow Monthly Examination Report", html, html=True
        )

        return {
            "message": "Monthly report emailed successfully.",
            "start_date": start_date,
            "end_date": end_date,
        }

    finally:
        connection.close()
