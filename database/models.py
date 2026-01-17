from sqlalchemy import Column, BigInteger, String, Integer, DateTime, ForeignKey, Boolean
from sqlalchemy.orm import declarative_base
import datetime

Base = declarative_base()

class User(Base):
    __tablename__ = 'users'
    telegram_id = Column(BigInteger, primary_key=True)
    full_name = Column(String)
    student_id = Column(String, unique=True) # 4-6 raqamli ID
    sinf = Column(String)
    fan = Column(String)
    phone = Column(String)
    parent_id = Column(BigInteger, nullable=True)
    lang = Column(String, default="O'zbek tili")
    role = Column(String, default="User") # SuperAdmin, Teacher, User
    status = Column(String, default="active")
    daily_attempts = Column(Integer, default=0)
    last_attempt_date = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

class Question(Base):
    __tablename__ = 'test_bank'
    id = Column(Integer, primary_key=True)
    fan = Column(String)
    sinf = Column(String)
    mavzu = Column(String)
    savol = Column(String)
    image_url = Column(String, nullable=True)
    option_a = Column(String)
    option_b = Column(String)
    option_c = Column(String)
    option_d = Column(String)
    correct_key = Column(String) # A, B, C, D