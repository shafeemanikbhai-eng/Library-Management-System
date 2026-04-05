# 📚 Library Management System

A Python-based console application that automates core library operations including book management, member registration, book issuing, and fine calculation.

> **Course:** Introduction to Python Programming  
> **Team Members:**
> - Mohammed Suhaan Z — 2411021061492
> - Havyas KK — 2411021061571
> - Shafee Manikbhai — 2411021061577
> - Arjun KT — 2411021061713
> - Aryan Dasgupta — 24110210611089

---

## 📖 About the Project

Manual library systems are slow, error-prone, and hard to scale. This project solves that by providing a lightweight, Python-powered system that digitizes essential library operations — all through a simple console interface.

The system is built using **Object-Oriented Programming (OOP)** principles, leveraging Python classes, dictionaries, loops, and the `datetime` module to simulate a real-world library workflow.

---

## ✨ Features

| Feature | Description |
|---|---|
| 📗 Add Book | Register new books with ID, title, author, and quantity |
| 👤 Add Member | Register library members with a unique member ID |
| 🔍 Search Book | Search books by title or author keyword |
| 📤 Issue Book | Issue a book to a member with a 7-day due date |
| 📥 Return Book | Return a book and auto-calculate late fines |
| 💰 Fine Calculation | ₹2 per day charged for late returns |

---

## 🛠️ Technologies Used

- **Python 3.x** — Core programming language
- **OOP (Classes & Objects)** — Modular, clean code structure
- **Dictionaries** — In-memory data storage
- **`datetime` module** — Due date and fine calculation
- **Loops & Conditionals** — Menu navigation and control flow

---

## 🏗️ Project Structure

```
Library-Management-System/
│
├── library.py       # Main Python file containing all classes and logic
└── README.md        # Project documentation
```

---

## 🔧 Classes Overview

### `Book`
Represents a library book.
- Stores: `book_id`, `title`, `author`, `quantity`
- Methods: `display_info()`, `update_quantity(amount)`

### `Member`
Represents a library member.
- Stores: `member_id`, `name`, `borrowed_books` (dict of book_id → due_date)
- Methods: `borrow_book()`, `return_book()`, `view_borrowed_books()`

### `Library`
The main controller class.
- Manages all books and members
- Handles issuing, returning, searching, and fine calculation
- Fine rate: ₹2 per day for late returns

---

## 🚀 How to Run

**Prerequisites:** Python 3.x installed on your system.

1. **Clone the repository**
   ```bash
   git clone https://github.com/YOUR_USERNAME/Library-Management-System.git
   cd Library-Management-System
   ```

2. **Run the program**
   ```bash
   python library.py
   ```

3. **Use the menu** to interact with the system:
   ```
   ===== Library Menu =====
   1. Add Book
   2. Add Member
   3. Search Book
   4. Issue Book
   5. Return Book
   6. Exit
   ```

---

## 📋 Sample Usage

```
Enter choice: 1
Enter book ID: B001
Enter title: Python Programming
Enter author: Guido van Rossum
Enter quantity: 5
Book added successfully.

Enter choice: 4
Enter member ID: M001
Enter book ID: B001
Book issued successfully. Due date: 2025-04-12
```

---

## ⚠️ Limitations

- **No persistent storage** — data is lost when the program exits
- **Console-only interface** — no GUI
- **Single-user** — no multi-user or login support

---

## 🔮 Future Improvements

- [ ] File/database storage for persistent data
- [ ] GUI using Tkinter or PyQt
- [ ] Multi-user login system
- [ ] Export reports to PDF or CSV
- [ ] Email notifications for due dates

---

## 📄 License

This project was developed as part of an academic course assignment.  
Feel free to use or modify it for educational purposes.
