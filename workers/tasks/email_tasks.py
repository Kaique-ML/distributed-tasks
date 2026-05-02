"""Tasks de envio de e-mail."""
from workers.celery_app import app
from celery.utils.log import get_task_logger
import smtplib
from email.mime.text import MIMEText

logger = get_task_logger(__name__)


@app.task(bind=True, max_retries=3, default_retry_delay=60)
def send_email(self, to: str, subject: str, body: str):
    """Envia um e-mail individual."""
    try:
        logger.info(f"Enviando e-mail para {to}")
        # msg = MIMEText(body)
        # msg["Subject"] = subject
        # msg["To"] = to
        # com smtplib.SMTP("smtp.gmail.com", 587) as smtp: ...
        return {"status": "sent", "to": to}
    except Exception as exc:
        raise self.retry(exc=exc)


@app.task
def send_bulk_email(recipients: list[str], template: str, subject: str):
    """Dispara e-mails em massa usando group."""
    from celery import group
    job = group(send_email.s(r, subject, template) for r in recipients)
    result = job.apply_async()
    return {"task_group_id": result.id, "total": len(recipients)}
