# Лабораторная № 6 — RESTful API строительной компании

Вариант 5. Django REST Framework, SQLite, JWT, Swagger.

## Запуск (Windows PowerShell)

```powershell
py -3.9 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py createsuperuser
.\.venv\Scripts\python.exe manage.py runserver
```

Swagger: http://127.0.0.1:8000/api/docs/

В POST /api/token/ введите имя пользователя и пароль. Скопируйте access-токен, нажмите Authorize и вставьте токен без префикса Bearer.

| Адрес | Назначение |
| --- | --- |
| /api/clients/ | Клиенты |
| /api/projects/ | Строительные проекты |
| /api/works/ | Строительные работы |
| /api/token/ | Получение JWT |
| /api/token/refresh/ | Обновление JWT |

Для каждой таблицы доступны GET, POST, PUT, PATCH, DELETE. Для отдельных записей используется адрес с ID. В списках по 5 записей на страницу, параметр page. Запросы к данным требуют JWT. Документация и получение токена доступны без авторизации.

## Тесты

```powershell
.\.venv\Scripts\python.exe manage.py test
```

Проект предназначен для локальной учебной демонстрации.
