# Система бронирования переговорных комнат

Консольное приложение для организации, позволяющее вести учёт переговорных комнат, создавать бронирования с проверкой пересечений по времени, редактировать и отменять брони, а также выгружать расписание в CSV.

## Команда и роли

| Участник | Роль | Ветка | Основные функции |
|----------|------|-------|------------------|
| Иванова Алёна | Тимлид, Backend-разработчик | `main`, `feature/database` | Архитектура, подключение к PostgreSQL, бизнес-логика (`main.py`, `database.py`, `service.py`) |
| Загитова Валерия | UI/UX-разработчик | `feature/ui` | Консольное меню, валидация ввода пользователя (`menu_ui.py`) |
| Цепринская Валерия | Data / File-разработчик | `feature/data` | Модели данных, экспорт в CSV, импорт комнат (`models.py`, `file_manager.py`) |
| Павленко Варвара | QA-инженер / Тестировщик | `feature/testing` | Тестирование всех сценариев, поиск и обработка ошибок, оформление `README.md` |

## Как запустить проект

1. Склонируйте репозиторий:
   ```bash
   git clone https://github.com/8len8/meeting-room-booking
   cd meeting-room-booking
2. Создайте виртуальное окружение:
   ```bash
    python -m venv .venv
3. Активируйте: Windows: 
    ```bash
    .venv\Scripts\activate или macOS/Linux: source .venv/bin/activate
4. Установите зависимости:
    ```bash
    pip install -r requirements.txt
5. Настройте файл .env (скопируйте .env.example и укажите свои данные от PostgreSQL):
    ```bash
    DB_HOST=localhost
    DB_PORT=5432
    DB_NAME=meeting_rooms
    DB_USER=postgres
    DB_PASSWORD=your_password
6. Создайте базу данных и таблицы: В pgAdmin создайте БД meeting_rooms.Выполните скрипт schema.sql в Query Tool
7. Запустите:
    ```bash
    python main.py

## Технологии и модули
- Python 3.10+
- PostgreSQL (драйвер psycopg2-binary)
- python-dotenv для работы с переменными окружения
- Стандартные библиотеки: csv, datetime, os, sys

## Структура репозитория
```
meeting-room-booking/
├── README.md
├── requirements.txt
├── .gitignore
├── .env.example
├── main.py              # Точка входа
├── schema.sql           # SQL-скрипт создания таблиц
├── modules/
│   ├── __init__.py
│   ├── models.py        # Классы Room и Booking
│   ├── database.py      # Подключение к PostgreSQL
│   ├── service.py       # Бизнес-логика (проверка пересечений)
│   ├── file_manager.py  # Экспорт в CSV и импорт комнат
│   └── menu_ui.py       # Консольный интерфейс
├── data/
│   └── rooms.csv        # Тестовые данные для импорта
└── reports/             # Сюда сохраняются CSV-отчёты
```

## Реализованный функционал
- Создание комнат (название, вместимость, оборудование)
- Просмотр всех комнат
- Бронирование с проверкой: время окончания > времени начала
- Проверка пересечения броней по времени
- Просмотр расписания комнаты на дату
- Редактирование и отмена бронирования (UPDATE, DELETE)
- Экспорт расписания в CSV
- Импорт комнат из CSV (чтение файла)
- Обработка ошибок ввода и подключения к БД