"""Tasks de geração de relatórios PDF."""
from workers.celery_app import app
from celery.utils.log import get_task_logger
import pandas as pd

logger = get_task_logger(__name__)


@app.task(bind=True, max_retries=2)
def generate_report(self, report_config: dict) -> dict:
    """Gera relatório PDF a partir de configuração."""
    logger.info(f"Gerando relatório: {report_config.get('name')}")
    try:
        # Aqui viria a lógica de geração do PDF com ReportLab
        output_path = f"/tmp/report_{report_config.get('name', 'report')}.pdf"
        return {"status": "generated", "path": output_path}
    except Exception as exc:
        raise self.retry(exc=exc)
