# ДЗ 8. Docker и FastAPI

Из корня выполните `docker build -f hw08/Dockerfile.serve -t digits:local .` и `docker run --rm -p 8000:8000 digits:local`. GET /health проверяет готовность. POST /predict принимает JSON с полем pixels из 64 чисел от 0 до 1. Для обучения используйте Compose из hw09.
