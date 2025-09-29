"""
Модуль для оновлення моделей - додаємо індекси
"""
from sqlalchemy import Column, Integer, String, ForeignKey, Date, Float, DateTime, Index
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime

Base = declarative_base()


class Group(Base):
    """Модель для таблиці груп"""
    __tablename__ = 'groups'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(50), nullable=False, unique=True, index=True)  # Додано індекс
    
    # Зв'язок один-до-багатьох з студентами
    students = relationship('Student', back_populates='group', cascade='all, delete-orphan')
    
    def __repr__(self):
        return f"<Group(id={self.id}, name='{self.name}')>"


class Student(Base):
    """Модель для таблиці студентів"""
    __tablename__ = 'students'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False, index=True)  # Додано індекс
    group_id = Column(Integer, ForeignKey('groups.id'), nullable=False, index=True)  # Додано індекс
    
    # Зв'язки
    group = relationship('Group', back_populates='students')
    grades = relationship('Grade', back_populates='student', cascade='all, delete-orphan')
    
    def __repr__(self):
        return f"<Student(id={self.id}, name='{self.name}', group_id={self.group_id})>"


class Teacher(Base):
    """Модель для таблиці викладачів"""
    __tablename__ = 'teachers'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False, index=True)  # Додано індекс
    
    # Зв'язок один-до-багатьох з предметами
    subjects = relationship('Subject', back_populates='teacher', cascade='all, delete-orphan')
    
    def __repr__(self):
        return f"<Teacher(id={self.id}, name='{self.name}')>"


class Subject(Base):
    """Модель для таблиці предметів"""
    __tablename__ = 'subjects'
    
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False, index=True)  # Додано індекс
    teacher_id = Column(Integer, ForeignKey('teachers.id'), nullable=False, index=True)  # Додано індекс
    
    # Зв'язки
    teacher = relationship('Teacher', back_populates='subjects')
    grades = relationship('Grade', back_populates='subject', cascade='all, delete-orphan')
    
    def __repr__(self):
        return f"<Subject(id={self.id}, name='{self.name}', teacher_id={self.teacher_id})>"


class Grade(Base):
    """Модель для таблиці оцінок"""
    __tablename__ = 'grades'
    
    id = Column(Integer, primary_key=True)
    student_id = Column(Integer, ForeignKey('students.id'), nullable=False, index=True)  # Додано індекс
    subject_id = Column(Integer, ForeignKey('subjects.id'), nullable=False, index=True)  # Додано індекс
    grade = Column(Float, nullable=False, index=True)  # Додано індекс
    date_received = Column(Date, nullable=False, default=datetime.now().date(), index=True)  # Додано індекс
    
    # Зв'язки
    student = relationship('Student', back_populates='grades')
    subject = relationship('Subject', back_populates='grades')
    
    # Композитний індекс для швидких запитів по студенту та предмету
    __table_args__ = (
        Index('ix_student_subject', 'student_id', 'subject_id'),
        Index('ix_subject_date', 'subject_id', 'date_received'),
    )
    
    def __repr__(self):
        return f"<Grade(id={self.id}, student_id={self.student_id}, subject_id={self.subject_id}, grade={self.grade}, date={self.date_received})>"