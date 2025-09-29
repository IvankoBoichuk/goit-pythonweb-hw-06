# Університетська база даних - SQLAlchemy моделі

Цей проєкт містить реалізацію мо## Міграції з Alembic

Проєкт використовує Alembic для управління схемою бази даних.

### Основні команди Alembic:

```bash
# Перевірка поточного стану
alembic current

# Історія міграцій
alembic history --verbose

# Створення нової міграції
alembic revision --autogenerate -m "Description of changes"

# Застосування міграцій
alembic upgrade head        # Всі міграції
alembic upgrade +1          # Одна міграція вперед
alembic upgrade <revision>  # До конкретної ревізії

# Відкат міграцій
alembic downgrade -1        # Одна міграція назад
alembic downgrade <revision> # До конкретної ревізії
alembic downgrade base      # Відкотити всі
```

### Створені міграції:
1. **Initial migration** - Створення всіх таблиць
2. **Add indexes** - Додавання індексів для покращення продуктивності

## Приклади використання

Див. файл `main.py` для прикладів створення даних та запитів.ей SQLAlchemy для університетської бази даних.

## Структура бази даних

### Таблиці:

1. **groups** - Групи студентів
   - `id` (Primary Key)
   - `name` (унікальна назва групи)

2. **students** - Студенти
   - `id` (Primary Key)
   - `name` (ім'я студента)
   - `group_id` (Foreign Key до groups)

3. **teachers** - Викладачі
   - `id` (Primary Key)
   - `name` (ім'я викладача)

4. **subjects** - Предмети
   - `id` (Primary Key)
   - `name` (назва предмету)
   - `teacher_id` (Foreign Key до teachers)

5. **grades** - Оцінки
   - `id` (Primary Key)
   - `student_id` (Foreign Key до students)
   - `subject_id` (Foreign Key до subjects)
   - `grade` (оцінка)
   - `date_received` (дата отримання оцінки)

## Зв'язки між таблицями

- **Group** ↔ **Student**: Один-до-багатьох (одна група має багато студентів)
- **Teacher** ↔ **Subject**: Один-до-багатьох (один викладач веде багато предметів)
- **Student** ↔ **Grade**: Один-до-багатьох (один студент має багато оцінок)
- **Subject** ↔ **Grade**: Один-до-багатьох (з одного предмету багато оцінок)

## Файли проєкту

- `models.py` - Моделі SQLAlchemy
- `database.py` - Налаштування підключення до бази даних
- `main.py` - Приклад використання моделей
- `seed.py` - Скрипт для заповнення БД випадковими даними
- `my_select.py` - 10 запитів до бази даних
- `select_demo.py` - Інтерактивна демонстрація запитів
- `requirements.txt` - Залежності проєкту
- `alembic/` - Директорія з міграціями Alembic

## Встановлення та запуск

1. Запустити PostgreSQL в Docker:
```bash
docker run --name goit-pythonweb-hw-06 -p 5432:5432 -e POSTGRES_PASSWORD=12345 -d postgres
```

2. Встановити залежності:
```bash
pip install -r requirements.txt
```

3. Застосувати міграції:
```bash
alembic upgrade head
```

4. Заповнити БД випадковими даними:
```bash
python seed.py
```

5. Запустити запити до БД:
```bash
python my_select.py
```

6. Інтерактивна демонстрація запитів:
```bash
python select_demo.py
```

## Підтримувані бази даних

- SQLite (закоментовано в `database.py`)
- PostgreSQL (активна конфігурація)

### Запуск PostgreSQL в Docker

Для запуску PostgreSQL контейнера виконайте:

```bash
docker run --name goit-pythonweb-hw-06 -p 5432:5432 -e POSTGRES_PASSWORD=12345 -d postgres
```

Підключення налаштоване на:
- Host: localhost
- Port: 5432
- Username: postgres
- Password: 12345
- Database: postgres

## Функціональність

### Запити до бази даних (`my_select.py`):

1. **select_1()** - 5 студентів з найбільшим середнім балом
2. **select_2(subject_name)** - Студент з найвищим балом з предмета
3. **select_3(subject_name)** - Середній бал у групах з предмета
4. **select_4()** - Середній бал на потоці
5. **select_5(teacher_name)** - Курси певного викладача
6. **select_6(group_name)** - Студенти в групі
7. **select_7(group_name, subject_name)** - Оцінки групи з предмета
8. **select_8(teacher_name)** - Середній бал викладача
9. **select_9(student_name)** - Курси студента
10. **select_10(student_name, teacher_name)** - Курси студента у викладача

### Міграції Alembic:

- `alembic revision --autogenerate -m "message"` - Створити міграцію
- `alembic upgrade head` - Застосувати міграції
- `alembic current` - Поточний стан
- `alembic history` - Історія міграцій

## Приклади використання

- `main.py` - Основні приклади роботи з моделями
- `seed.py` - Заповнення БД випадковими даними (30-50 студентів)
- `my_select.py` - Демонстрація всіх запитів