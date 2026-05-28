# API для Yatube

API для социальной сети Yatube. Позволяет публиковать посты, оставлять
комментарии, подписываться на авторов и управлять группами.

## Технологии

- Python 3.12
- Django 5.1
- Django REST Framework
- Djoser (JWT-аутентификация)
- Simple JWT

## Установка

1. Клонировать репозиторий:

    git clone <url_репозитория>
    cd api_final_yatube

2. Создать и активировать виртуальное окружение:

    python -m venv venv
    source venv/Scripts/activate  # Windows
    source venv/bin/activate  # Linux/Mac

3. Установить зависимости:

    pip install -r requirements.txt

4. Применить миграции:

    python manage.py migrate

5. Загрузить тестовые данные (опционально):

    cd postman_collection
    bash set_up_data.sh
    cd ..

6. Запустить сервер:

    python manage.py runserver

## Документация API

После запуска сервера документация доступна по адресу:
http://127.0.0.1:8000/redoc/

## Примеры запросов

### Получение JWT-токена

    POST /api/v1/jwt/create/
    Content-Type: application/json

    {
        "username": "regular_user",
        "password": "iWannaBeAdmin"
    }

Ответ:

    {
        "refresh": "string",
        "access": "string"
    }

### Создание поста

    POST /api/v1/posts/
    Authorization: Bearer <access_token>
    Content-Type: application/json

    {
        "text": "Текст поста",
        "group": 1
    }

### Подписка на автора

    POST /api/v1/follow/
    Authorization: Bearer <access_token>
    Content-Type: application/json

    {
        "following": "username"
    }