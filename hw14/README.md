# ДЗ 14. Helm

Из корня выполните `helm lint hw14`, затем `helm template chart-demo hw14`. Для установки в kind после подготовки образа и Secret из hw11 выполните `helm upgrade --install chart-demo hw14 --wait`. Параметры образа, числа реплик, хранилища и имени секрета находятся в values.yaml.
