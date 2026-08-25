import os
import shutil
import mlflow
import mlflow.sklearn
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, log_loss
from prometheus_client import CollectorRegistry, Gauge, push_to_gateway

# 1. Налаштування підключення до MLflow та MinIO
os.environ["MLFLOW_TRACKING_URI"] = "http://localhost:5000"
os.environ["MLFLOW_S3_ENDPOINT_URL"] = "http://localhost:9000"
os.environ["AWS_ACCESS_KEY_ID"] = "minioadmin"
os.environ["AWS_SECRET_ACCESS_KEY"] = "minioadmin"

PUSHGATEWAY_URI = "localhost:9091"
EXPERIMENT_NAME = "iris_classification_experiment"

mlflow.set_experiment(EXPERIMENT_NAME)

# 2. Підготовка даних
X, y = load_iris(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 3. Сітка гіперпараметрів для експериментів
experiments_grid = [
    {"C": 0.01, "max_iter": 100},
    {"C": 0.1,  "max_iter": 150},
    {"C": 1.0,  "max_iter": 200},
    {"C": 5.0,  "max_iter": 300},
]

best_accuracy = -1.0
best_run_id = None
best_model_artifact_uri = None

# 4. Проходження циклу тренувань
for params in experiments_grid:
    with mlflow.start_run() as run:
        run_id = run.info.run_id
        
        # Тренування моделі
        model = LogisticRegression(C=params["C"], max_iter=params["max_iter"])
        model.fit(X_train, y_train)
        
        # Обчислення метрик
        y_pred = model.predict(X_test)
        y_prob = model.predict_proba(X_test)
        
        acc = accuracy_score(y_test, y_pred)
        loss = log_loss(y_test, y_prob)
        
        # Логування в MLflow
        mlflow.log_params(params)
        mlflow.log_metric("accuracy", acc)
        mlflow.log_metric("loss", loss)
        mlflow.sklearn.log_model(model, "model")
        
        print(f"Run ID: {run_id} | Params: {params} | Accuracy: {acc:.4f} | Loss: {loss:.4f}")
        
        # Відправка метрик у Prometheus PushGateway
        registry = CollectorRegistry()
        g_acc = Gauge('mlflow_accuracy', 'Accuracy metric of MLflow run', ['run_id', 'C'], registry=registry)
        g_loss = Gauge('mlflow_loss', 'Loss metric of MLflow run', ['run_id', 'C'], registry=registry)
        
        g_acc.labels(run_id=run_id, C=str(params["C"])).set(acc)
        g_loss.labels(run_id=run_id, C=str(params["C"])).set(loss)
        
        try:
            push_to_gateway(PUSHGATEWAY_URI, job='mlflow_iris_training', registry=registry)
        except Exception as e:
            print(f"Помилка пушу в PushGateway: {e}")
            
        # Визначення найкращої моделі
        if acc > best_accuracy:
            best_accuracy = acc
            best_run_id = run_id
            best_model_artifact_uri = run.info.artifact_uri

print("\n" + "="*50)
print(f"🏆 Найкраща модель визначена! Run ID: {best_run_id} з Accuracy: {best_accuracy:.4f}")
print("="*50)

# 5. Копіювання найкращої моделі у локальну директорію best_model/
best_model_local_dir = "./best_model"
if os.path.exists(best_model_local_dir):
    shutil.rmtree(best_model_local_dir)
os.makedirs(best_model_local_dir, exist_ok=True)

loaded_best_model = mlflow.sklearn.load_model(f"runs:/{best_run_id}/model")
mlflow.sklearn.save_model(loaded_best_model, os.path.join(best_model_local_dir, "model"))
print(f"✅ Найкращу модель успішно збережено у: {best_model_local_dir}/model")