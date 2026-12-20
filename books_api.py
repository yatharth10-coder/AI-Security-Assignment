"""Retrieve books via Open Library, store them in SQLite, and display them."""
from pathlib import Path
import sqlite3
from contextlib import closing
import requests

BASE = Path(__file__).resolve().parent
API_URL = "https://openlibrary.org/search.json"
DB_NAME = BASE / "books.db"


def fetch_books():
    response = requests.get(
        API_URL,
        params={"q": "cybersecurity", "limit": 10,
                "fields": "key,title,author_name,first_publish_year"},
        headers={"User-Agent": "CollegePythonAssignment/1.0"},
        timeout=30,
    )
    response.raise_for_status()
    books = []
    for book in response.json()["docs"]:
        books.append((
            book["key"],
            book.get("title") or "Unknown",
            ", ".join(book.get("author_name") or ["Unknown"]),
            book.get("first_publish_year"),
        ))
    return books


def store_books(books, db_path=DB_NAME):
    with closing(sqlite3.connect(db_path)) as conn, conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                book_key TEXT UNIQUE NOT NULL,
                title TEXT NOT NULL,
                author TEXT,
                publication_year INTEGER
            )
        """)
        conn.executemany("""
            INSERT INTO books (book_key, title, author, publication_year)
            VALUES (?, ?, ?, ?)
            ON CONFLICT(book_key) DO UPDATE SET
                title = excluded.title,
                author = excluded.author,
                publication_year = excluded.publication_year
        """, books)


def get_books(db_path=DB_NAME):
    with closing(sqlite3.connect(db_path)) as conn, conn:
        return conn.execute("""
            SELECT title, author, publication_year FROM books ORDER BY title
        """).fetchall()


def main():
    try:
        store_books(fetch_books())
        records = get_books()
        print("BOOKS RETRIEVED FROM DATABASE")
        print("=" * 60)
        for title, author, year in records:
            print(f"Title: {title}\nAuthor: {author}\nPublication Year: {year or 'Unknown'}")
            print("-" * 60)
        print(f"Total books: {len(records)}")
        return 0
    except (requests.RequestException, sqlite3.Error, ValueError, KeyError) as error:
        print(f"Error: {error}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
