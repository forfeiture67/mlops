# ДЗ 9. Docker Compose

Из корня выполните `docker compose -f hw09/compose.yaml up -d --build`. MLflow слушает 5000. После обучения ONNX записывается в models, API читает том на порту 8000. Остановка через `docker compose -f hw09/compose.yaml down`.
