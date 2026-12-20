# ДЗ 11. Конфигурация и том

ConfigMap задаёт путь к модели. Создайте Secret digits-key с ключом API_KEY перед `kubectl apply -f hw11`. Init-контейнер копирует модель из образа в PVC. Для POST /predict нужен X-API-Key. Полный пример в hw13/check.sh.
