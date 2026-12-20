"""Regression tests: run python -m unittest -v."""
import sqlite3
from contextlib import closing
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from http.server import HTTPServer
from threading import Thread

import books_api
import csv_import
import student_scores


class AssignmentTests(unittest.TestCase):
    @patch("books_api.requests.get")
    def test_books_fetch_and_upsert(self, get):
        get.return_value.json.return_value = {"docs": [
            {"key": "/works/test", "title": "Test Book",
             "author_name": ["Sample Author"], "first_publish_year": 2020}
        ]}
        with tempfile.TemporaryDirectory() as tmp:
            db = Path(tmp) / "books.db"
            books = books_api.fetch_books()
            books_api.store_books(books, db)
            books_api.store_books(books, db)
            self.assertEqual(books_api.get_books(db),
                             [("Test Book", "Sample Author", 2020)])
        get.return_value.raise_for_status.assert_called_once()

    def test_student_api_and_chart(self):
        server = HTTPServer(("127.0.0.1", 0), student_scores.StudentAPI)
        thread = Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            data = student_scores.fetch_students(
                f"http://127.0.0.1:{server.server_address[1]}/students")
            names, averages, overall = student_scores.process_scores(data)
            self.assertEqual(averages, [85, 92, 75, 92, 80, 88])
            self.assertAlmostEqual(overall, 85.33333333333333)
            with tempfile.TemporaryDirectory() as tmp:
                output = Path(tmp) / "scores.png"
                student_scores.visualize_scores(names, averages, overall, output)
                self.assertTrue(output.read_bytes().startswith(b"\x89PNG"))
        finally:
            server.shutdown()
            server.server_close()
            thread.join()

    def test_csv_import_duplicate_and_invalid_records(self):
        with closing(sqlite3.connect(":memory:")) as conn, conn:
            csv_import.create_table(conn)
            self.assertEqual(csv_import.import_csv(conn), (6, 0))
            self.assertEqual(csv_import.import_csv(conn), (0, 6))
            self.assertEqual(conn.execute("SELECT COUNT(*) FROM users").fetchone()[0], 6)
            self.assertFalse(csv_import.valid_email("bad-email"))
            self.assertTrue(csv_import.valid_email("valid@example.com"))


if __name__ == "__main__":
    unittest.main()
