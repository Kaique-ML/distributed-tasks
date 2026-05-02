# 🔄 Distributed Tasks — Celery + Kafka + Redis
> Sistema de processamento distribuído de tarefas com Celery, Kafka e monitoramento em tempo real

[![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)](https://python.org)
[![Celery](https://img.shields.io/badge/Celery-5.3-37814A)](https://docs.celeryq.dev)
[![Kafka](https://img.shields.io/badge/Apache_Kafka-3.7-231F20?logo=apachekafka)](https://kafka.apache.org)
[![Redis](https://img.shields.io/badge/Redis-Broker-DC382D?logo=redis)](https://redis.io)
[![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?logo=docker)](https://docker.com)

## 🎯 Sobre

Sistema de **processamento assíncrono de tarefas** para casos que exigem alta performance: envio de e-mails em massa, processamento de imagens, geração de relatórios, notificações em bulk.

**Caso de uso demo:** Processamento de 100.000 e-mails de notificação em background sem travar a API.

## 🛠️ Stack

| Componente | Tech |
|-----------|------|
| Task Queue | Celery 5.3 |
| Broker | Redis + Apache Kafka |
| Result Backend | Redis |
| API | FastAPI |
| Monitoramento | Flower + Prometheus |

## 🚀 Rodando

```bash
git clone https://github.com/Kaique-ML/distributed-tasks
cd distributed-tasks

docker compose up --build
# API:    http://localhost:8000/docs
# Flower: http://localhost:5555
```

## 📊 Performance

| Tarefa | Volume | Tempo | Workers |
|--------|--------|-------|---------|
| Envio de e-mail | 100K | ~8min | 3 |
| Geração de PDF | 10K | ~12min | 2 |
| Notificação push | 500K | ~25min | 5 |

---
**Gabriel Kaique Portel Silva** | [LinkedIn](https://linkedin.com/in/gabriel-kaique-881475284) | [GitHub](https://github.com/Kaique-ML)
