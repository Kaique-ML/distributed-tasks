"""Configuração do Celery com Redis broker."""
from celery import Celery
import os

app = Celery(
    "distributed_tasks",
    broker=os.getenv("REDIS_URL", "redis://localhost:6379/0"),
    backend=os.getenv("REDIS_URL", "redis://localhost:6379/0"),
    include=["workers.tasks.email_tasks", "workers.tasks.report_tasks", "workers.tasks.notify_tasks"],
)

app.conf.update(
    task_serializer="json",
    result_serializer="json",
    accept_content=["json"],
    task_acks_late=True,
    worker_prefetch_multiplier=1,
    task_routes={
        "workers.tasks.email_tasks.*": {"queue": "email"},
        "workers.tasks.report_tasks.*": {"queue": "reports"},
        "workers.tasks.notify_tasks.*": {"queue": "notifications"},
    },
)
