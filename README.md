# DDS Manager

Веб-приложение для учета движения денежных средств (ДДС).

Проект реализован на Django с использованием PostgreSQL, Django REST Framework и Docker. Основной акцент сделан на чистую архитектуру, соблюдение бизнес-правил и разделение ответственности между слоями приложения.

---

## Возможности

- CRUD операций ДДС
- Управление справочниками
  - Статус
  - Типы
  - Категории
  - Подкатегории
- Зависимые списки (AJAX)
- Фильтрация операций
- REST API
- Docker
- PostgreSQL

---

## Стек технологий

- Python 3.12
- Django 5
- Django ORM
- Django REST Framework
- PostgreSQL
- Docker
- Bootstrap 5
- JavaScript (Fetch API)

---

## Структура проекта

```
dds_project/
│
├── apps/
│   ├── common/              # Общие миксины, базовые классы и переиспользуемые компоненты
│   ├── directories/         # Справочники (типы, категории, подкатегории)
│   └── transactions/        # Операции ДДС, REST API, фильтрация и бизнес-логика
│
├── config/                  # Настройки Django, маршрутизация проекта (settings, urls)
├── templates/               # HTML-шаблоны приложения
├── .env.example             # Пример переменных окружения
└── manage.py                # Точка входа Django
```

---

## Бизнес-логика

Реализованы ограничения предметной области:

- Категория принадлежит определенному типу операции.
- Подкатегория принадлежит определенной категории.
- Невозможно создать некорректную комбинацию
  Тип -> Категория -> Подкатегория.
- Бизнес-валидация выполняется на уровне модели и используется как HTML-формами, так и REST API.

---
## Требования

Для запуска проекта необходимы:

- Docker
- Docker Compose
---
## Запуск через Docker

### 1. Клонировать репозиторий

```bash
git clone https://github.com/slava225678/dds_project.git

# Нырнуть в него
cd dds_project
```

### 2. Создать `.env`

На основе файла

```
.env.example
```

### 3. Запуск проекта

Выполнить:

```bash
docker compose up --build -d
# Создание суперпользователя 
docker compose exec web python manage.py createsuperuser
```
После запуска приложение будет доступно по адресу:

```
http://127.0.0.1:8000/
```
---
## REST API endpoints:
```
http://127.0.0.1:8000/api/
```
---

## Используемые технологии

- Class Based Views
- Django ORM
- Model Validation (`clean()`)
- Bootstrap Form Mixin
- AJAX (Fetch API)
- select_related()
- Django REST Framework
- Docker Compose

---

Выполнено в рамках тестового задания.