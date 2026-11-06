"""Configures Celery workers, Redis and scheduled batch jobs."""

from celery import Celery
from celery.schedules import crontab
from config import Config

celery = Celery(
    "examflow",
    broker=Config.REDIS_URL,
    backend=Config.REDIS_URL,
    include=["tasks.reminder_tasks", "tasks.report_tasks", "tasks.export_tasks"],
)

celery.conf.update(
    timezone="Asia/Kolkata",
    enable_utc=True,
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    task_track_started=True,
    beat_schedule={
        "daily-examination-reminders": {
            "task": "tasks.reminder_tasks.send_daily_reminders",
            "schedule": crontab(hour=8, minute=0),
        },
        "monthly-admin-report": {
            "task": "tasks.report_tasks.generate_monthly_report",
            "schedule": crontab(day_of_month=1, hour=9, minute=0),
        },
    },
)
