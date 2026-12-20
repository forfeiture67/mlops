# ДЗ 10. Kubernetes

Базовые Deployment и Service для образа digits:local. В kind загрузите образ командой `kind load docker-image digits:local`, затем `kubectl apply -f hw10`. Проверка через `kubectl port-forward svc/basic 18080:80`.
