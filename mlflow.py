import mlflow

with mlflow.start_run():
    mlflow.log_param("parameter", 0.01)
    mlflow.log_metric("accuracy", 0.95)
