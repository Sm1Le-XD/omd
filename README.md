# Анализ данных о Нобелевских лауреатах

Учебный проект: загружаем данные о лауреатах и смотрим, как менялись страны, возраст и гендерный состав. В конце есть небольшой разбор текстов мотиваций. Для расчётов используются Python и matplotlib, без pandas и numpy.

## Запуск

Нужен Python 3.10 или новее и доступ к интернету.

```bash
python -m pip install -r requirements.txt
python -m jupyter notebook laureates_countries_task.ipynb
```

Откройте ноутбук и выберите **Run All**, чтобы выполнить все ячейки.

## Тесты

```bash
python -m pytest -q
```

## Файлы проекта

- `laureates_countries_task.ipynb` - загрузка данных, анализ и графики.
- `json_dict_processing.py`, `laureates_configs.py`, `prizes_configs.py` - обработка данных API.
- `dataset_helpers.py`, `aggregations.py`, `atribute_manager.py` - фильтрация и расчёты.
- `test_*.py` - тесты для модулей.

Данные загружаются из Nobel Prize API, поэтому результаты могут меняться. Страну считаем по современному месту рождения или основания организации. Возраст примерный: это разница между годом рождения и годом первой премии.
