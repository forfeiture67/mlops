# Распознавание цифр и оркестрация данных · ДЗ 6–15

Содержимое архива распаковывается в корень репозитория. Все пути ниже отсчитываются от него. Папки предыдущих заданий не нужны. Нумерация следует варианту курса с GitHub Actions в ДЗ 12 и Helm в ДЗ 14.

## Проверка на GitHub

После push в main откройте Actions → Digits checks → запуск для своего коммита. При отключённых Actions включите их для репозитория и выберите Run workflow → main. Для ветки с первым запуском workflow должен находиться в основной ветке. Нужен доступ к GitHub-hosted runners и внешним реестрам.

| Job | Проверка | Где смотреть |
|---|---|---|
| tests | Ruff и FastAPI с готовой ONNX-моделью | api-tests |
| training | DVC, два эксперимента, MLflow, экспорт и паритет | training-results |
| infrastructure | Compose, передача ONNX через том, kind, Secret, PVC, Helm, HTTP | журнал шагов |
| airflow | Тестовый запуск четырёх задач с проверкой выручки | daily-orders |

Проверка завершена, когда все четыре задания показывают Success. Skipped означает, что проверка не выполнялась. Сервисы существуют только до конца задания. Для разбора ошибки откройте первый красный шаг и найдите первое сообщение об ошибке над exit code.

## Локальная демонстрация без Docker

На Windows x64 установите Python 3.12 с py launcher. Из PowerShell в корне выполните:

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\hw08\demo.ps1
```

Скрипт создаёт отдельное окружение, устанавливает зависимости из интернета, выполняет тест и запускает API на 127.0.0.1:8000. Откройте http://127.0.0.1:8000/docs. Для запроса из второго окна:

```powershell
$body = @{pixels = @(1..64 | ForEach-Object { 0.0 })} | ConvertTo-Json
Invoke-RestMethod -Uri http://127.0.0.1:8000/predict -Method Post -ContentType application/json -Body $body
```

Нулевой вход проверяет доступность API. Для распознавания передайте 64 яркости от 0 до 1 построчно, светлая цифра на чёрном фоне. Остановка Ctrl+C.

На Linux с Python 3.12 из корня:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -c hw06/constraints.txt -r hw08/requirements.txt
python -m pytest -q hw08
python -m uvicorn hw08.api:app --host 127.0.0.1 --port 8000
```

## Полный запуск

Команды установки и запуска каждого задания находятся в .github/workflows/digits.yml. Для DVC нужен Git checkout с коммитом и настроенным автором Git. Для обучения используется CPU PyTorch, для Airflow отдельное окружение Python 3.12 на Linux. Не объединяйте их зависимости. Скрипт hw13/check.sh рассчитан на одноразовый runner с образом digits:local. На своём компьютере после теста удалите созданный кластер командой `kind delete cluster --name digits-ci`. Ключ ci-only предназначен только для временного теста.

## Результаты до публикации

На Linux выполнены DVC, профилирование, регистрация двух версий через MLflow HTTP, сравнение PyTorch с ONNX на 360 примерах, тесты FastAPI и Airflow dags test. CSV и JSON относятся к этим запускам. При повторении ID будут другими. Проверены Compose config, actionlint, helm lint и шаблоны, kubeconform для 6 ресурсов. Сборка Docker, запуск kind, GitHub Actions и Windows PowerShell требуют проверки в целевой среде.
