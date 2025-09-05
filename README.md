# Library Management System

A simple **Python-based Library Management System** using **MySQL** as a backend database. This project allows you to manage books, members, and book issues/returns efficiently from the command line.

---

## Features

- Add, update, delete, and show books
- Add, update, delete, and show members
- Issue and return books
- Generate reports:
  - Total books
  - Borrowed books
  - Overdue books
  - Top 5 most borrowed books

---

## Technologies Used

- Python 3.x
- MySQL
- `mysql-connector-python` library

---

## Setup Instructions

1. Clone the repository:

```bash
git clone https://github.com/username/library-management-system.git
cd library-management-system
```

2. Install required Python library:

```bash
pip install mysql-connector-python
```

3. Setup MySQL database:

```sql
CREATE DATABASE library_db;

CREATE TABLE books (
    book_id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255),
    author VARCHAR(255),
    category VARCHAR(100),
    total_copies INT,
    available_copies INT
);

CREATE TABLE members (
    member_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255),
    email VARCHAR(255),
    join_date DATE,
    status VARCHAR(10)
);

CREATE TABLE book_issues (
    issue_id INT AUTO_INCREMENT PRIMARY KEY,
    book_id INT,
    member_id INT,
    issue_date DATE,
    due_date DATE,
    return_date DATE,
    FOREIGN KEY (book_id) REFERENCES books(book_id),
    FOREIGN KEY (member_id) REFERENCES members(member_id)
);
```

4. Update database credentials in `library_system.py`:

```python
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "your_password",
    "database": "library_db"
}
```

5. Run the program:

```bash
python library_system.py
```

---

## Usage

- Follow the menu prompts to perform library operations.
- Enter book/member IDs carefully when updating, deleting, issuing, or returning books.

