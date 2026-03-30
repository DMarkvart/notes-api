# Notes API

REST API для управления заметками.

## Стек
- Python 3.10+
- FastAPI
- Uvicorn

## Установка
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Запуск
```bash
uvicorn main:app --reload
```

## Документация

После запуска: http://127.0.0.1:8000/docs

## Эндпоинты

| Метод | Адрес | Описание |
|-------|-------|----------|
| GET | /notes | Все заметки |
| GET | /notes?tag=work | Фильтр по тегу |
| GET | /notes/{id} | Заметка по ID |
| POST | /notes | Создать заметку |
| PUT | /notes/{id} | Обновить заметку |
| DELETE | /notes/{id} | Удалить заметку |

## Структура проекта
```
notes-api/
├── routers/
├── services/
├── storage/
├── schemas/
├── tests/
└── main.py
```