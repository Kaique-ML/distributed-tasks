"""Configuração do Celery com Redis broker."""
from celery import Celery
import os

# No Docker, o padrão deve ser redis://redis:6379/0
REDIS_URL = os.getenv("REDIS_URL", "redis://redis:6379/0")

app = Celery(
    "distributed_tasks",
    broker=REDIS_URL,
    backend=REDIS_URL,
    include=["workers.tasks.email_tasks", "workers.tasks.report_tasks"],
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
    },
)