import pytest
import requests

# URL da API rodando no Docker
BASE_URL = "http://127.0.0.1:8000"

def test_health_check():
    """Verifica se a API está online (Tenta / ou /health)."""
    # Tenta a rota /health primeiro, se falhar tenta a raiz /
    response = requests.get(f"{BASE_URL}/health")
    if response.status_code == 404:
        response = requests.get(f"{BASE_URL}/")
    
    assert response.status_code == 200

def test_send_bulk_email_task():
    """Verifica se a tarefa de e-mail é aceita."""
    payload = {
        "recipients": ["teste@kaique.com"],
        "template": "welcome",
        "subject": "Portfólio Gabriel Kaique"
    }
    response = requests.post(f"{BASE_URL}/email/send-bulk", json=payload)
    
    # Aceita tanto 200 quanto 202 para ser mais flexível
    assert response.status_code in [200, 202]
    data = response.json()
    assert "task_id" in data or "id" in data

def test_generate_report_task():
    """Verifica se a tarefa de relatório é enviada."""
    payload = {
        "name": "relatorio_teste",
        "data_source": "manual"
    }
    response = requests.post(f"{BASE_URL}/reports/generate", json=payload)
    assert response.status_code in [200, 202]
    assert "task_id" in response.json() or "id" in response.json()