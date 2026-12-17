# Кадровая служба королевства

Учебный backend-проект на Django. Реализованы регистрация, вход, роли «Король» и «Подданный», тесты True/False, зачисление, журнал действий, Excel-экспорт, админка и простой REST API.

## Запуск без Docker

Нужен Python 3.10 или новее.

### Windows
```bash
py -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py makemigrations hr
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

### macOS / Linux
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py makemigrations hr
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Откройте http://127.0.0.1:8000/

## Запуск через Docker
```bash
docker compose up --build
```
Откройте http://127.0.0.1:8000/

## Администрирование
Зайдите на `/admin/` под суперпользователем. Сначала создайте королевство, затем тест для этого королевства. Вопросы теста задаются в JSON-формате, например:

```json
[
  {"text": "Столица королевства — город?", "answer": true},
  {"text": "Драконы умеют плавать?", "answer": false}
]
```

Поле `answer` — правильный ответ для проверки. Кандидат видит только текст вопросов и выбирает «Да» или «Нет».

## Основные адреса
- `/` — регистрация / вход
- `/dashboard/` — кабинет в зависимости от роли
- `/api/kingdoms/` — список королевств (API)
- `/api/tests/` — список испытаний (API)
- `/logs/export/` — выгрузка журнала в Excel (только суперпользователь)

## Тесты
```bash
python manage.py test
```

Почта для уведомлений в учебной версии выводится в консоль. Для реальной отправки нужно настроить SMTP в `config/settings.py`.

## GitHub
Создайте пустой репозиторий на GitHub, затем выполните:
```bash
git init
git add .
git commit -m "Initial project"
git branch -M main
git remote add origin https://github.com/ВАШ_ЛОГИН/ВАШ_РЕПОЗИТОРИЙ.git
git push -u origin main
```
