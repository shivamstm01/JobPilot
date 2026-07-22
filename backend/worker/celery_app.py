import os
from celery import Celery

REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")

celery_app = Celery(
    "tasks",
    broker=REDIS_URL,
    backend=REDIS_URL
)

celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="UTC",
    enable_utc=True,
)

# Automated Beat Schedule
celery_app.conf.beat_schedule = {
    'sync-jobs-every-30-minutes': {
        'task': 'worker.tasks.collect_and_update_jobs',
        'schedule': 1800.0, # 30 minutes in seconds
    },
}
