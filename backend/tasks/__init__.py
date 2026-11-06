"""Contains ExamFlow background tasks."""

from celery_app import celery


@celery.task
def test_task():
    """Checks whether the Celery worker can execute tasks."""

    return "ExamFlow Celery is working."
