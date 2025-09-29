"""
Скрипт для заповнення бази даних випадковими даними
"""

import random
from datetime import date, timedelta
from faker import Faker
from sqlalchemy.orm import sessionmaker
from database import engine
from models import Group, Student, Teacher, Subject, Grade

# Ініціалізація Faker для української локалізації
fake = Faker("uk_UA")

# Створення сесії
Session = sessionmaker(bind=engine)


def clear_database():
    """Очистити всі таблиці перед заповненням"""
    session = Session()
    try:
        print("🗑️  Очищення бази даних...")
        session.query(Grade).delete()
        session.query(Subject).delete()
        session.query(Student).delete()
        session.query(Teacher).delete()
        session.query(Group).delete()
        session.commit()
        print("✅ База даних очищена")
    except Exception as e:
        print(f"❌ Помилка при очищенні: {e}")
        session.rollback()
    finally:
        session.close()


def create_groups(session, count=3):
    """Створити групи"""
    print(f"👥 Створення {count} груп...")

    group_names = [
        "ПІ-21-1",
        "ПІ-21-2",
        "ПІ-21-3",
        "КН-21-1",
        "КН-21-2",
        "ІТ-21-1",
        "ІТ-21-2",
        "СА-21-1",
        "ПЗ-21-1",
        "ІС-21-1",
    ]

    groups = []
    for i in range(count):
        group = Group(name=group_names[i] if i < len(group_names) else f"ГР-21-{i+1}")
        groups.append(group)
        session.add(group)

    session.commit()
    print(f"✅ Створено {len(groups)} груп")
    return groups


def create_teachers(session, count=5):
    """Створити викладачів"""
    print(f"👨‍🏫 Створення {count} викладачів...")

    teachers = []
    for _ in range(count):
        # Генеруємо українські ПІБ
        teacher = Teacher(name=fake.name())
        teachers.append(teacher)
        session.add(teacher)

    session.commit()
    print(f"✅ Створено {len(teachers)} викладачів")
    return teachers


def create_subjects(session, teachers, count=7):
    """Створити предмети"""
    print(f"📚 Створення {count} предметів...")

    subject_names = [
        "Математика",
        "Фізика",
        "Програмування",
        "Алгоритми та структури даних",
        "Бази даних",
        "Комп'ютерні мережі",
        "Операційні системи",
        "Web-технології",
        "Машинне навчання",
        "Кібербезпека",
        "Англійська мова",
        "Українська мова",
    ]

    subjects = []
    for i in range(count):
        subject = Subject(
            name=subject_names[i] if i < len(subject_names) else f"Предмет {i+1}",
            teacher_id=random.choice(teachers).id,
        )
        subjects.append(subject)
        session.add(subject)

    session.commit()
    print(f"✅ Створено {len(subjects)} предметів")
    return subjects


def create_students(session, groups, count=40):
    """Створити студентів"""
    print(f"🎓 Створення {count} студентів...")

    students = []
    for _ in range(count):
        student = Student(name=fake.name(), group_id=random.choice(groups).id)
        students.append(student)
        session.add(student)

    session.commit()
    print(f"✅ Створено {len(students)} студентів")
    return students


def create_grades(session, students, subjects, max_grades_per_student=20):
    """Створити оцінки"""
    print(f"📝 Створення оцінок (до {max_grades_per_student} на студента)...")

    grades = []
    grades_count = 0

    # Діапазон дат для оцінок (останні 6 місяців)
    end_date = date.today()
    start_date = end_date - timedelta(days=180)

    for student in students:
        # Кожен студент отримує від 10 до max_grades_per_student оцінок
        num_grades = random.randint(10, max_grades_per_student)

        # Вибираємо випадкові предмети для кожного студента
        student_subjects = random.sample(
            subjects, k=min(len(subjects), random.randint(4, len(subjects)))
        )

        for _ in range(num_grades):
            # Генеруємо оцінку від 2.0 до 5.0
            grade_value = round(random.uniform(2.0, 5.0), 1)

            # Випадкова дата в межах останніх 6 місяців
            random_date = start_date + timedelta(
                days=random.randint(0, (end_date - start_date).days)
            )

            grade = Grade(
                student_id=student.id,
                subject_id=random.choice(student_subjects).id,
                grade=grade_value,
                date_received=random_date,
            )
            grades.append(grade)
            grades_count += 1

    # Додаємо оцінки пачками для кращої продуктивності
    batch_size = 500
    for i in range(0, len(grades), batch_size):
        batch = grades[i : i + batch_size]
        session.add_all(batch)

    session.commit()
    print(f"✅ Створено {grades_count} оцінок")
    return grades


def show_statistics(session):
    """Показати статистику заповнення"""
    print("\n📊 Статистика заповнення бази даних:")
    print("-" * 40)

    groups_count = session.query(Group).count()
    students_count = session.query(Student).count()
    teachers_count = session.query(Teacher).count()
    subjects_count = session.query(Subject).count()
    grades_count = session.query(Grade).count()

    print(f"Груп: {groups_count}")
    print(f"Студентів: {students_count}")
    print(f"Викладачів: {teachers_count}")
    print(f"Предметів: {subjects_count}")
    print(f"Оцінок: {grades_count}")

    # Показуємо середню кількість оцінок на студента
    if students_count > 0:
        avg_grades = round(grades_count / students_count, 1)
        print(f"Середня кількість оцінок на студента: {avg_grades}")

    print("-" * 40)


def seed_database():
    """Основна функція заповнення бази даних"""
    session = Session()

    try:
        print("🌱 Початок заповнення бази даних випадковими даними")
        print("=" * 50)

        # Очищення бази даних
        clear_database()

        # Створення даних
        groups = create_groups(session, count=3)
        teachers = create_teachers(session, count=5)
        subjects = create_subjects(session, teachers, count=7)
        students = create_students(session, groups, count=40)
        grades = create_grades(session, students, subjects, max_grades_per_student=20)

        print("\n🎉 Заповнення завершено успішно!")

        # Показуємо статистику
        show_statistics(session)

    except Exception as e:
        print(f"❌ Помилка при заповненні бази даних: {e}")
        session.rollback()
        raise
    finally:
        session.close()


def show_sample_data():
    """Показати зразки створених даних"""
    session = Session()

    try:
        print("\n📋 Зразки створених даних:")
        print("=" * 50)

        # Показуємо групи
        print("\n👥 Групи:")
        groups = session.query(Group).limit(3).all()
        for group in groups:
            students_in_group = (
                session.query(Student).filter_by(group_id=group.id).count()
            )
            print(f"  • {group.name} ({students_in_group} студентів)")

        # Показуємо викладачів та їх предмети
        print("\n👨‍🏫 Викладачі та їх предмети:")
        teachers = session.query(Teacher).all()
        for teacher in teachers:
            subjects = session.query(Subject).filter_by(teacher_id=teacher.id).all()
            subject_names = [s.name for s in subjects]
            print(f"  • {teacher.name}: {', '.join(subject_names)}")

        # Показуємо кілька студентів з їх оцінками
        print("\n🎓 Зразки студентів з оцінками:")
        students = session.query(Student).limit(3).all()
        for student in students:
            grades = (
                session.query(Grade).filter_by(student_id=student.id).limit(5).all()
            )
            group_name = student.group.name
            grades_info = [f"{g.subject.name}: {g.grade}" for g in grades]
            print(f"  • {student.name} (група {group_name})")
            if grades_info:
                print(f"    Оцінки: {', '.join(grades_info)}...")

    except Exception as e:
        print(f"❌ Помилка при отриманні даних: {e}")
    finally:
        session.close()


if __name__ == "__main__":
    print("🚀 Автоматичне заповнення бази даних...")
    seed_database()
    show_sample_data()
    print("\n✨ Готово! База даних заповнена випадковими даними.")
