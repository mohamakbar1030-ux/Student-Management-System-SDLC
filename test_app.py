import sqlite3
import pytest


# Create a temporary database for testing
@pytest.fixture
def database():
    conn = sqlite3.connect(":memory:")

    conn.execute("""
        CREATE TABLE students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            usn TEXT UNIQUE NOT NULL,
            branch TEXT NOT NULL,
            semester INTEGER NOT NULL,
            email TEXT
        )
    """)

    yield conn
    conn.close()


# Test 1: Add a student
def test_add_student(database):
    database.execute(
        """
        INSERT INTO students (name, usn, branch, semester, email)
        VALUES (?, ?, ?, ?, ?)
        """,
        ("Rahul Sharma", "1AB23CS001", "CSE", 6, "rahul@gmail.com")
    )

    result = database.execute(
        "SELECT * FROM students WHERE usn = ?",
        ("1AB23CS001",)
    ).fetchone()

    assert result is not None
    assert result[1] == "Rahul Sharma"
    assert result[2] == "1AB23CS001"


# Test 2: View student details
def test_view_student(database):
    database.execute(
        """
        INSERT INTO students (name, usn, branch, semester, email)
        VALUES (?, ?, ?, ?, ?)
        """,
        ("Amit Kumar", "1AB23CS002", "ISE", 5, "amit@gmail.com")
    )

    result = database.execute(
        "SELECT name, branch FROM students WHERE usn = ?",
        ("1AB23CS002",)
    ).fetchone()

    assert result == ("Amit Kumar", "ISE")


# Test 3: Update student details
def test_update_student(database):
    database.execute(
        """
        INSERT INTO students (name, usn, branch, semester, email)
        VALUES (?, ?, ?, ?, ?)
        """,
        ("Rahul Sharma", "1AB23CS001", "CSE", 6, "rahul@gmail.com")
    )

    database.execute(
        "UPDATE students SET semester = ? WHERE usn = ?",
        (7, "1AB23CS001")
    )

    result = database.execute(
        "SELECT semester FROM students WHERE usn = ?",
        ("1AB23CS001",)
    ).fetchone()

    assert result[0] == 7


# Test 4: Delete a student
def test_delete_student(database):
    database.execute(
        """
        INSERT INTO students (name, usn, branch, semester, email)
        VALUES (?, ?, ?, ?, ?)
        """,
        ("Rahul Sharma", "1AB23CS001", "CSE", 6, "rahul@gmail.com")
    )

    database.execute(
        "DELETE FROM students WHERE usn = ?",
        ("1AB23CS001",)
    )

    result = database.execute(
        "SELECT * FROM students WHERE usn = ?",
        ("1AB23CS001",)
    ).fetchone()

    assert result is None


# Test 5: Prevent duplicate USN
def test_duplicate_usn(database):
    database.execute(
        """
        INSERT INTO students (name, usn, branch, semester, email)
        VALUES (?, ?, ?, ?, ?)
        """,
        ("Rahul Sharma", "1AB23CS001", "CSE", 6, "rahul@gmail.com")
    )

    with pytest.raises(sqlite3.IntegrityError):
        database.execute(
            """
            INSERT INTO students (name, usn, branch, semester, email)
            VALUES (?, ?, ?, ?, ?)
            """,
            ("Amit Kumar", "1AB23CS001", "ISE", 5, "amit@gmail.com")
        )
