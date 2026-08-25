# MLOps Experiments Tracking with MLflow, Prometheus PushGateway and ArgoCD

Цей проєкт реалізує трекінг ML-експериментів за допомогою MLflow, логування артефактів у MinIO S3, передачу метрик у Prometheus через PushGateway та візуалізацію в Grafana з декларативним розгортанням через ArgoCD.

---

## Структура проєкту

```text
mlops-experiments/
├── argocd/
│   └── applications/
│       ├── mlflow.yaml
│       ├── minio.yaml
│       ├── postgres.yaml
│       └── pushgateway.yaml
├── experiments/
│   ├── train_and_push.py
│   └── requirements.txt
├── best_model/
│   └── model/
├── screenshots/
│   ├── argocd_apps.png
│   ├── mlflow_experiments.png
│   ├── grafana_metrics.png
│   └── best_model_local.png
└── README.md
```

## Інструкція запуску

### 1. Прокидання портів для сервісів

```bash
# MLflow Tracking Server
kubectl port-forward svc/mlflow -n mlflow 5000:5000 &

# MinIO S3 Storage
kubectl port-forward svc/minio -n mlflow 9000:9000 &

# Prometheus PushGateway
kubectl port-forward svc/pushgateway -n monitoring 9091:9091 &

# Grafana UI
kubectl port-forward svc/kube-prometheus-stack-grafana -n monitoring 3000:80 &

# Argo CD UI
kubectl port-forward svc/argo-cd-argocd-server -n infra-tools 8080:80 &
```

### 2. Запуск експериментів та збереження найкращої моделі

```bash
pip install -r experiments/requirements.txt
python experiments/train_and_push.py
```

### 3. Перевірка метрик та артефактів

- MLflow UI: http://localhost:5000 — список запусків, параметри C, max_iter, метрики accuracy, loss та збережені артефакти.

- Grafana Explore: http://localhost:3000 (User: admin) — запити mlflow_accuracy та mlflow_loss з мітками run_id.

- Argo CD UI: http://localhost:8080 (User: admin) — статус застосунків Synced / Healthy.

## Підтвердження працездатності (Скріншоти)

### 1. Argo CD UI (Розгорнуті застосунки)

![Argo CD UI](screenshots/argocd_apps.png)

### 2. MLflow Tracking UI (Параметри, метрики та артефакти)

![MLflow Tracking UI](screenshots/mlflow_experiments.png)

### 3. Grafana Explore (Метрики accuracy та loss через PushGateway)

![Grafana Explore](screenshots/grafana_metrics.png)

### 4. Термінал та збережена модель у папці best_model/

![best_model](screenshots/best_model_local.png)
