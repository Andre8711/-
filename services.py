from sqlalchemy import create_engine, or_
from sqlalchemy.orm import sessionmaker
from models import Base, Book, Client, Record
from datetime import datetime

engine = create_engine('sqlite:///library.db')
Session = sessionmaker(bind=engine)
Base.metadata.create_all(engine)

def add_book(title, author, year):
    session = Session()
    book = Book(title=title, author=author, year=year)
    session.add(book)
    session.commit()
    session.close()

def find_books(query):
    session = Session()
    books = session.query(Book).filter(
        or_(Book.title.ilike(f"%{query}%"), Book.author.ilike(f"%{query}%"))
    ).all()
    session.close()
    return books

def add_client(first_name, last_name, phone):
    session = Session()
    client = Client(first_name=first_name, last_name=last_name, phone=phone)
    session.add(client)
    session.commit()
    session.close()

def find_clients(last_name):
    session = Session()
    clients = session.query(Client).filter(Client.last_name.ilike(f"%{last_name}%")).all()
    session.close()
    return clients

def issue_book(book_id, client_id):
    session = Session()
    record = Record(book_id=book_id, client_id=client_id)
    session.add(record)
    session.commit()
    session.close()

def return_book(record_id):
    session = Session()
    record = session.query(Record).get(record_id)
    if record and not record.return_date:
        record.return_date = datetime.now()
        session.commit()
    session.close()

def get_unreturned_books():
    session = Session()
    records = session.query(Record).filter(Record.return_date == None).all()
    session.close()
    return records

def get_unreturned_books_by_client(client_id):
    session = Session()
    records = session.query(Record).filter(
        Record.client_id == client_id, Record.return_date == None
    ).all()
    session.close()
    return records