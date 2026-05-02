"""FastAPI — API para disparar tasks Celery."""
from fastapi import FastAPI
from pydantic import BaseModel
from workers.tasks.email_tasks import send_bulk_email
from workers.tasks.report_tasks import generate_report

app = FastAPI(title="Distributed Tasks API")


class BulkEmailRequest(BaseModel):
    recipients: list[str]
    template: str
    subject: str


class ReportRequest(BaseModel):
    name: str
    data_source: str


@app.post("/email/send-bulk")
async def dispatch_bulk_email(req: BulkEmailRequest):
    task = send_bulk_email.delay(req.recipients, req.template, req.subject)
    return {"task_id": task.id, "total": len(req.recipients)}


@app.get("/tasks/{task_id}")
async def get_task_status(task_id: str):
    from workers.celery_app import app as celery_app
    result = celery_app.AsyncResult(task_id)
    return {"task_id": task_id, "status": result.status, "result": result.result}
