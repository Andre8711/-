from services import (
    add_book, find_books, add_client, find_clients,
    issue_book, return_book, get_unreturned_books, get_unreturned_books_by_client
)

def print_books(books):
    if not books:
        print("Книги не найдены.")
        return
    for b in books:
        print(f"[{b.id}] {b.title} — {b.author} ({b.year})")

def print_clients(clients):
    if not clients:
        print("Клиенты не найдены.")
        return
    for c in clients:
        print(f"[{c.id}] {c.first_name} {c.last_name}, {c.phone}")

def print_records(records):
    if not records:
        print("Нет записей.")
        return
    for r in records:
        print(f"ID записи: {r.id} | Книга: {r.book.title} | Клиент: {r.client.first_name} {r.client.last_name} | Выдана: {r.issue_date.strftime('%Y-%m-%d %H:%M:%S')} | Возврат: {r.return_date.strftime('%Y-%m-%d %H:%M:%S') if r.return_date else 'Нет'}")

def main():
    while True:
        print("\nМеню:")
        print("1. Добавить книгу")
        print("2. Найти книгу")
        print("3. Добавить клиента")
        print("4. Найти клиента")
        print("5. Выдать книгу")
        print("6. Вернуть книгу")
        print("7. Все невозвращенные книги")
        print("8. Невозвращенные книги клиента")
        print("0. Выход")
        cmd = input("Выберите действие: ")
        if cmd == "1":
            title = input("Название книги: ")
            author = input("Автор: ")
            year = int(input("Год издания: "))
            add_book(title, author, year)
            print("Книга добавлена.")
        elif cmd == "2":
            query = input("Введите название или автора: ")
            books = find_books(query)
            print_books(books)
        elif cmd == "3":
            first_name = input("Имя: ")
            last_name = input("Фамилия: ")
            phone = input("Телефон: ")
            add_client(first_name, last_name, phone)
            print("Клиент добавлен.")
        elif cmd == "4":
            last_name = input("Фамилия для поиска: ")
            clients = find_clients(last_name)
            print_clients(clients)
        elif cmd == "5":
            book_id = int(input("ID книги: "))
            client_id = int(input("ID клиента: "))
            issue_book(book_id, client_id)
            print("Книга выдана.")
        elif cmd == "6":
            record_id = int(input("ID записи о выдаче: "))
            return_book(record_id)
            print("Книга возвращена.")
        elif cmd == "7":
            records = get_unreturned_books()
            print_records(records)
        elif cmd == "8":
            client_id = int(input("ID клиента: "))
            records = get_unreturned_books_by_client(client_id)
            print_records(records)
        elif cmd == "0":
            print("Выход.")
            break
        else:
            print("Неизвестная команда.")

if __name__ == "__main__":
    main()