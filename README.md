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

Для просмотра документации API необходимо:

1. Развернуть проект, следуя инструкциям из раздела **Установка**
2. Запустить сервер:

    python manage.py runserver

3. Открыть в браузере:

    http://127.0.0.1:8000/redoc/

Документация в формате ReDoc содержит описание всех эндпоинтов,
параметров запросов, форматов ответов и возможных ошибок.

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
        "refresh": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
        "access": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
    }

### Создание поста

    POST /api/v1/posts/
    Authorization: Bearer <access_token>
    Content-Type: application/json

    {
        "text": "Текст поста",
        "group": 1
    }

Ответ:

    {
        "id": 1,
        "author": "regular_user",
        "text": "Текст поста",
        "pub_date": "2024-01-01T12:00:00Z",
        "image": null,
        "group": 1
    }

### Получение списка постов

    GET /api/v1/posts/

Ответ:

    [
        {
            "id": 1,
            "author": "regular_user",
            "text": "Текст поста",
            "pub_date": "2024-01-01T12:00:00Z",
            "image": null,
            "group": 1
        }
    ]

### Подписка на автора

    POST /api/v1/follow/
    Authorization: Bearer <access_token>
    Content-Type: application/json

    {
        "following": "root"
    }

Ответ:

    {
        "user": "regular_user",
        "following": "root"
    }

### Создание комментария

    POST /api/v1/posts/1/comments/
    Authorization: Bearer <access_token>
    Content-Type: application/json

    {
        "text": "Отличный пост!"
    }

Ответ:

    {
        "id": 1,
        "author": "regular_user",
        "post": 1,
        "text": "Отличный пост!",
        "created": "2024-01-01T12:30:00Z"
    }

# Автор

Ivan Zhilyaev (zhilyaeff.ivan@gmail.com)