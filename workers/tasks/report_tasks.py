"""Tasks de geração de relatórios PDF."""
from workers.celery_app import app
from celery.utils.log import get_task_logger
import pandas as pd

logger = get_task_logger(__name__)


@app.task(bind=True, max_retries=2)
def generate_report(self, report_config: dict) -> dict:
    """Gera relatório PDF a partir de configuração."""
    # O .get evita erro 500 se o dicionário vier vazio
    name = report_config.get('name', 'sem_nome')
    source = report_config.get('data_source', 'desconhecido')
    
    logger.info(f"📊 Iniciando geração do relatório: {name} via {source}")
    
    try:
        # Simulação de processamento
        output_path = f"/tmp/report_{name}.pdf"
        return {"status": "generated", "path": output_path}
    except Exception as exc:
        raise self.retry(exc=exc)
