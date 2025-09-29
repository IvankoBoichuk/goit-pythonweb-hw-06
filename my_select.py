"""
Модуль з запитами до бази даних університету (спрощена версія)
"""

from sqlalchemy.orm import sessionmaker
from sqlalchemy import func, desc, and_
from database import engine
from models import Student, Teacher, Subject, Group, Grade

# Створення сесії
Session = sessionmaker(bind=engine)


def select_1():
    """
    Знайти 5 студентів із найбільшим середнім балом з усіх предметів
    """
    session = Session()
    try:
        result = (
            session.query(Student.name, func.avg(Grade.grade).label("avg_grade"))
            .join(Grade)
            .group_by(Student.id, Student.name)
            .order_by(desc("avg_grade"))
            .limit(5)
            .all()
        )

        print("1. П'ять студентів із найбільшим середнім балом:")
        for student_name, avg_grade in result:
            print(f"   {student_name}: {avg_grade:.2f}")
        return result
    finally:
        session.close()


def select_2(subject_name):
    """
    Знайти студента із найвищим середнім балом з певного предмета
    """
    session = Session()
    try:
        result = (
            session.query(Student.name, func.avg(Grade.grade).label("avg_grade"))
            .join(Grade)
            .join(Subject)
            .filter(Subject.name == subject_name)
            .group_by(Student.id, Student.name)
            .order_by(desc("avg_grade"))
            .first()
        )

        print(f"2. Студент з найвищим середнім балом з предмета '{subject_name}':")
        if result:
            print(f"   {result[0]}: {result[1]:.2f}")
        else:
            print(f"   Предмет '{subject_name}' не знайдено")
        return result
    finally:
        session.close()


def select_3(subject_name):
    """
    Знайти середній бал у групах з певного предмета
    """
    session = Session()
    try:
        result = (
            session.query(Group.name, func.avg(Grade.grade).label("avg_grade"))
            .select_from(Grade)
            .join(Student)
            .join(Group)
            .join(Subject)
            .filter(Subject.name == subject_name)
            .group_by(Group.id, Group.name)
            .order_by(Group.name)
            .all()
        )

        print(f"3. Середній бал у групах з предмета '{subject_name}':")
        for group_name, avg_grade in result:
            print(f"   Група {group_name}: {avg_grade:.2f}")
        return result
    finally:
        session.close()


def select_4():
    """
    Знайти середній бал на потоці (по всій таблиці оцінок)
    """
    session = Session()
    try:
        result = session.query(func.avg(Grade.grade)).scalar()

        print(f"4. Середній бал на потоці: {result:.2f}")
        return result
    finally:
        session.close()


def select_5(teacher_name):
    """
    Знайти які курси читає певний викладач
    """
    session = Session()
    try:
        result = (
            session.query(Subject.name)
            .join(Teacher)
            .filter(Teacher.name == teacher_name)
            .all()
        )

        print(f"5. Курси, які читає викладач '{teacher_name}':")
        for (subject_name,) in result:
            print(f"   {subject_name}")
        return result
    finally:
        session.close()


def select_6(group_name):
    """
    Знайти список студентів у певній групі
    """
    session = Session()
    try:
        result = (
            session.query(Student.name)
            .join(Group)
            .filter(Group.name == group_name)
            .order_by(Student.name)
            .all()
        )

        print(f"6. Студенти в групі '{group_name}':")
        for (student_name,) in result:
            print(f"   {student_name}")
        return result
    finally:
        session.close()


def select_7(group_name, subject_name):
    """
    Знайти оцінки студентів у окремій групі з певного предмета
    """
    session = Session()
    try:
        result = (
            session.query(Student.name, Grade.grade, Grade.date_received)
            .select_from(Grade)
            .join(Student)
            .join(Group)
            .join(Subject)
            .filter(and_(Group.name == group_name, Subject.name == subject_name))
            .order_by(Student.name, Grade.date_received)
            .all()
        )

        print(f"7. Оцінки студентів групи '{group_name}' з предмета '{subject_name}':")
        for student_name, grade, date_received in result:
            print(f"   {student_name}: {grade} ({date_received})")
        return result
    finally:
        session.close()


def select_8(teacher_name):
    """
    Знайти середній бал, який ставить певний викладач зі своїх предметів
    """
    session = Session()
    try:
        result = (
            session.query(func.avg(Grade.grade))
            .select_from(Grade)
            .join(Subject)
            .join(Teacher)
            .filter(Teacher.name == teacher_name)
            .scalar()
        )

        print(f"8. Середній бал викладача '{teacher_name}':")
        if result:
            print(f"   {result:.2f}")
        else:
            print(f"   Викладача '{teacher_name}' не знайдено")
        return result
    finally:
        session.close()


def select_9(student_name):
    """
    Знайти список курсів, які відвідує певний студент
    """
    session = Session()
    try:
        result = (
            session.query(Subject.name)
            .select_from(Grade)
            .join(Student)
            .join(Subject)
            .filter(Student.name == student_name)
            .distinct()
            .all()
        )

        print(f"9. Курси студента '{student_name}':")
        for (subject_name,) in result:
            print(f"   {subject_name}")
        return result
    finally:
        session.close()


def select_10(student_name, teacher_name):
    """
    Список курсів, які певному студенту читає певний викладач
    """
    session = Session()
    try:
        result = (
            session.query(Subject.name)
            .select_from(Grade)
            .join(Student)
            .join(Subject)
            .join(Teacher)
            .filter(and_(Student.name == student_name, Teacher.name == teacher_name))
            .distinct()
            .all()
        )

        print(f"10. Курси студента '{student_name}' у викладача '{teacher_name}':")
        for (subject_name,) in result:
            print(f"    {subject_name}")
        return result
    finally:
        session.close()


def run_all_selects():
    """
    Запустити всі запити з прикладами даних
    """
    print("=" * 60)
    print("ВИКОНАННЯ ВСІХ ЗАПИТІВ ДО БАЗИ ДАНИХ")
    print("=" * 60)

    # Отримуємо приклади даних для демонстрації
    session = Session()
    try:
        # Отримуємо назви для прикладів
        sample_subject = session.query(Subject.name).first()
        sample_teacher = session.query(Teacher.name).first()
        sample_group = session.query(Group.name).first()
        sample_student = session.query(Student.name).first()

        if not all([sample_subject, sample_teacher, sample_group, sample_student]):
            print("Помилка: База даних порожня. Спочатку запустіть seed.py")
            return

        subject_name = sample_subject[0]
        teacher_name = sample_teacher[0]
        group_name = sample_group[0]
        student_name = sample_student[0]

    finally:
        session.close()

    # Виконуємо всі запити
    print()
    select_1()
    print()
    select_2(subject_name)
    print()
    select_3(subject_name)
    print()
    select_4()
    print()
    select_5(teacher_name)
    print()
    select_6(group_name)
    print()
    select_7(group_name, subject_name)
    print()
    select_8(teacher_name)
    print()
    select_9(student_name)
    print()
    select_10(student_name, teacher_name)
    print()
    print("=" * 60)


if __name__ == "__main__":
    run_all_selects()
