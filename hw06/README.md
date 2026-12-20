# ДЗ 6. DVC и профилирование

Из hw06 в отдельном Python 3.12 с CPU torch 2.8 и requirements.txt выполните `dvc repro --force`, затем `dvc exp run -S lr=0.001` и `dvc exp run -S lr=0.01`. Модель и функции обучения включены в core. Из 1437 обучающих примеров 287 выделены для валидации. За 6 эпох accuracy выросла с 80,84% до 93,03% при увеличении lr. См. experiments.csv. perfetto.json и profile.txt — копии trace.json и summary.txt для одного шага на копии сети. Открыть в https://ui.perfetto.dev. Идентификаторы экспериментов относятся к среде запуска.
