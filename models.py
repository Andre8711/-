from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import declarative_base, relationship
from datetime import datetime

Base = declarative_base()

class Book(Base):
    __tablename__ = 'books'
    id = Column(Integer, primary_key=True)
    title = Column(String(100), nullable=False, index=True)
    author = Column(String(100), nullable=False, index=True)
    year = Column(Integer, nullable=False)

    records = relationship("Record", back_populates="book")

class Client(Base):
    __tablename__ = 'clients'
    id = Column(Integer, primary_key=True)
    first_name = Column(String(50), nullable=False)
    last_name = Column(String(50), nullable=False, index=True)
    phone = Column(String(20), nullable=False, unique=True)

    records = relationship("Record", back_populates="client")

class Record(Base):
    __tablename__ = 'records'
    id = Column(Integer, primary_key=True)
    book_id = Column(Integer, ForeignKey('books.id'))
    client_id = Column(Integer, ForeignKey('clients.id'))
    issue_date = Column(DateTime, default=datetime.now)
    return_date = Column(DateTime, nullable=True)

    book = relationship("Book", back_populates="records")
    client = relationship("Client", back_populates="records")