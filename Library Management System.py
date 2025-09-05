import mysql.connector
from datetime import date, timedelta

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "tejas",
    "database": "library_db"
}

conn = mysql.connector.connect(**DB_CONFIG)
cur = conn.cursor()

def add_book(title, author, category, total_copies):
    cur.execute("""
        INSERT INTO books (title, author, category, total_copies, available_copies)
        VALUES (%s, %s, %s, %s, %s)
    """, (title, author, category, total_copies, total_copies))
    conn.commit()
    print("Book added successfully!")

def show_books():
    cur.execute("SELECT * FROM books")
    for row in cur.fetchall():
        print(row)

def update_book(book_id):
    print("1. Update Title\n2. Update Total Copies")
    choice = input("Choose what to update: ")
    if choice == "1":
        new_title = input("Enter new title: ")
        cur.execute("UPDATE books SET title=%s WHERE book_id=%s", (new_title, book_id))
    elif choice == "2":
        new_copies = int(input("Enter new total copies: "))
        cur.execute("SELECT total_copies, available_copies FROM books WHERE book_id=%s", (book_id,))
        result = cur.fetchone()
        if result:
            diff = new_copies - result[0]
            new_available = result[1] + diff
            cur.execute("UPDATE books SET total_copies=%s, available_copies=%s WHERE book_id=%s",
                        (new_copies, new_available, book_id))
    else:
        print("Invalid choice!")
        return
    conn.commit()
    print("Book updated successfully!")

def delete_book(book_id):
    cur.execute("""
        SELECT COUNT(*) FROM book_issues 
        WHERE book_id=%s AND return_date IS NULL
    """, (book_id,))
    result = cur.fetchone()
    if result[0] > 0:
        print("Cannot delete book. Book is currently issued to a member!")
    else:
        cur.execute("DELETE FROM books WHERE book_id=%s", (book_id,))
        conn.commit()
        print("Book deleted successfully!")

def add_member(name, email):
    cur.execute("""
        INSERT INTO members (name, email, join_date, status)
        VALUES (%s, %s, %s, 'active')
    """, (name, email, date.today()))
    conn.commit()
    print("Member added successfully!")

def show_members():
    cur.execute("SELECT * FROM members")
    for row in cur.fetchall():
        print(row)

def update_member_status(member_id, new_status):
    cur.execute("UPDATE members SET status=%s WHERE member_id=%s", (new_status, member_id))
    conn.commit()
    print("Member status updated successfully!")

def delete_member(member_id):
    cur.execute("""
        SELECT COUNT(*) FROM book_issues 
        WHERE member_id=%s AND return_date IS NULL
    """, (member_id,))
    result = cur.fetchone()
    if result[0] > 0:
        print("Cannot delete member. Member has unreturned books!")
    else:
        cur.execute("DELETE FROM members WHERE member_id=%s", (member_id,))
        conn.commit()
        print("Member deleted successfully!")

def issue_book(book_id, member_id):
    cur.execute("SELECT available_copies FROM books WHERE book_id=%s", (book_id,))
    result = cur.fetchone()
    if result and result[0] > 0:
        issue_date = date.today()
        due_date = issue_date + timedelta(days=14)
        cur.execute("""
            INSERT INTO book_issues (book_id, member_id, issue_date, due_date, return_date)
            VALUES (%s, %s, %s, %s, NULL)
        """, (book_id, member_id, issue_date, due_date))
        cur.execute("UPDATE books SET available_copies = available_copies - 1 WHERE book_id=%s", (book_id,))
        conn.commit()
        print("Book issued successfully!")
    else:
        print("Book not available!")

def return_book(issue_id):
    cur.execute("SELECT book_id FROM book_issues WHERE issue_id=%s AND return_date IS NULL", (issue_id,))
    result = cur.fetchone()
    if result:
        book_id = result[0]
        cur.execute("UPDATE book_issues SET return_date=%s WHERE issue_id=%s", (date.today(), issue_id))
        cur.execute("UPDATE books SET available_copies = available_copies + 1 WHERE book_id=%s", (book_id,))
        conn.commit()
        print("Book returned successfully!")
    else:
        print("Invalid issue ID or book already returned!")

def show_reports():
    print("\nTotal Books in Library:")
    cur.execute("SELECT COUNT(*) FROM books")
    print("Total books:", cur.fetchone()[0])

    print("\nBorrowed Books:")
    cur.execute("""
        SELECT m.name, b.title
        FROM book_issues bi
        JOIN members m ON bi.member_id = m.member_id
        JOIN books b ON bi.book_id = b.book_id
        WHERE bi.return_date IS NULL
    """)
    for row in cur.fetchall():
        print(row)

    print("\nOverdue Books:")
    cur.execute("""
        SELECT m.name, b.title, bi.due_date
        FROM book_issues bi
        JOIN members m ON bi.member_id = m.member_id
        JOIN books b ON bi.book_id = b.book_id
        WHERE bi.return_date IS NULL AND bi.due_date < %s
    """, (date.today(),))
    for row in cur.fetchall():
        print(row)

    print("\nTop 5 Most Borrowed Books:")
    cur.execute("""
        SELECT b.title, COUNT(*) as borrow_count
        FROM book_issues bi
        JOIN books b ON bi.book_id = b.book_id
        GROUP BY bi.book_id
        ORDER BY borrow_count DESC
        LIMIT 5
    """)
    for row in cur.fetchall():
        print(row)

def menu():
    while True:
        print("\n===== Library Management System =====")
        print("1. Add Book")
        print("2. Show All Books")
        print("3. Update Book")
        print("4. Delete Book")
        print("5. Add Member")
        print("6. Delete Member")
        print("7. Show All Members")
        print("8. Update Member Status")
        print("9. Issue Book")
        print("10. Return Book")
        print("11. Show Reports")
        print("0. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            title = input("Enter title: ")
            author = input("Enter author: ")
            category = input("Enter category: ")
            copies = int(input("Enter total copies: "))
            add_book(title, author, category, copies)
        elif choice == "2":
            show_books()
        elif choice == "3":
            book_id = int(input("Enter book ID: "))
            update_book(book_id)
        elif choice == "4":
            book_id = int(input("Enter book ID: "))
            delete_book(book_id)
        elif choice == "5":
            name = input("Enter member name: ")
            email = input("Enter member email: ")
            add_member(name, email)
        elif choice == "6":
            member_id = int(input("Enter member ID: "))
            delete_member(member_id)
        elif choice == "7":
            show_members()
        elif choice == "8":
            member_id = int(input("Enter member ID: "))
            new_status = input("Enter new status (active/inactive): ").lower()
            if new_status in ["active", "inactive"]:
                update_member_status(member_id, new_status)
            else:
                print("Invalid status!")
        elif choice == "9":
            book_id = int(input("Enter book ID: "))
            member_id = int(input("Enter member ID: "))
            issue_book(book_id, member_id)
        elif choice == "10":
            issue_id = int(input("Enter issue ID: "))
            return_book(issue_id)
        elif choice == "11":
            show_reports()
        elif choice == "0":
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    menu()
