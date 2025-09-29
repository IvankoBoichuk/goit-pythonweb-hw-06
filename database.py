from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base

# Налаштування підключення до бази даних
# Для PostgreSQL (Docker контейнер) з psycopg3
DATABASE_URL = "postgresql+psycopg://postgres:12345@localhost:5432/postgres"

# Створення engine
engine = create_engine(DATABASE_URL, echo=True)

# Створення session maker
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def create_tables():
    """Створити всі таблиці в базі даних"""
    Base.metadata.create_all(bind=engine)


def get_db():
    """Отримати сесію бази даних"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


if __name__ == "__main__":
    # Створити таблиці при запуску файлу
    print("Створення таблиць...")
    create_tables()
    print("Таблиці створено успішно!")
