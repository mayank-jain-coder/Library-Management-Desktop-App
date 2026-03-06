# Imports
import tkinter as tk
import sqlite3

# Database Setup:
conn = sqlite3.connect("library.db")
c = conn.cursor()

c.execute("""CREATE TABLE IF NOT EXISTS books(
    id INTEGER PRIMARY KEY,
    title TEXT,
    author TEXT,
    year INTEGER) """)

conn.commit()

# Functions:
def add_book():
    title = title_entry.get()
    author = author_entry.get()
    year = year_entry.get()

    if title and author and year:
        c.execute("INSERT INTO books (title,author,year) VALUES (?,?,?)",(title, author, year))

        conn.commit()
        clear_entries()


def display_books():
    listbox.delete(0, tk.END)
    for row in c.execute("SELECT * FROM books"):
        listbox.insert(tk.END, row)


def delete_book():
    selected = listbox.curselection()
    if selected:
        book_data = listbox.get(selected[0])
        book_id=book_data[0]
        c.execute("DELETE FROM books WHERE id=?", (book_id,))
        conn.commit()
        display_books()


def clear_entries():
    title_entry.delete(0, tk.END)
    author_entry.delete(0, tk.END)
    year_entry.delete(0, tk.END)


# GUI Setup:
root = tk.Tk()
root.title("Library Management System")

tk.Label(root, text="Title").pack()
title_entry = tk.Entry(root)
title_entry.pack()

tk.Label(root, text="Author").pack()
author_entry = tk.Entry(root)
author_entry.pack()

tk.Label(root, text="Year").pack()
year_entry = tk.Entry(root)
year_entry.pack()

tk.Button(root, text="Add Book", command=add_book).pack(pady=2)
tk.Button(root, text="View Books", command=display_books).pack(pady=2)
tk.Button(root, text="Delete Selected Book", command=delete_book).pack(pady=2)

listbox = tk.Listbox(root, width=60, height=10)
listbox.pack(pady=10)

root.mainloop()
