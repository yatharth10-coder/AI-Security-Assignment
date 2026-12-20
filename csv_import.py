"""Validate CSV user records and import them into a SQLite table."""
import csv
import re
import sqlite3
from contextlib import closing
from pathlib import Path

BASE = Path(__file__).resolve().parent
CSV_FILE = BASE / "users.csv"
DB_NAME = BASE / "users.db"


def create_table(conn):
    conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)


def valid_email(email):
    return re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email) is not None


def import_csv(conn, csv_path=CSV_FILE):
    inserted = skipped = 0
    with open(csv_path, encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        if not {"name", "email"}.issubset(reader.fieldnames or []):
            raise ValueError("CSV requires name and email columns.")
        for row in reader:
            name = (row.get("name") or "").strip()
            email = (row.get("email") or "").strip().lower()
            if not name or not valid_email(email):
                skipped += 1
                continue
            cursor = conn.execute("""
                INSERT INTO users (name, email) VALUES (?, ?)
                ON CONFLICT(email) DO NOTHING
            """, (name, email))
            if cursor.rowcount == 1:
                inserted += 1
            else:
                skipped += 1
    return inserted, skipped


def display_users(conn):
    records = conn.execute("SELECT id, name, email FROM users ORDER BY id").fetchall()
    print("\nUSER DATABASE RECORDS")
    print(f"{'ID':<5}{'Name':<22}{'Email':<30}")
    print("-" * 60)
    for user_id, name, email in records:
        print(f"{user_id:<5}{name:<22}{email:<30}")
    print(f"Total users: {len(records)}")


def main():
    try:
        with closing(sqlite3.connect(DB_NAME)) as conn, conn:
            create_table(conn)
            inserted, skipped = import_csv(conn)
            print(f"Successfully inserted: {inserted}")
            print(f"Skipped records: {skipped}")
            display_users(conn)
        return 0
    except (OSError, sqlite3.Error, ValueError, csv.Error) as error:
        print(f"Error: {error}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
