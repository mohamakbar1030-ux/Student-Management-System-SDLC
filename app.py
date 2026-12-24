import streamlit as st
import sqlite3
import pandas as pd

# ---------------- DATABASE ----------------

conn = sqlite3.connect("students.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    usn TEXT UNIQUE NOT NULL,
    branch TEXT NOT NULL,
    semester INTEGER NOT NULL,
    email TEXT
)
""")
conn.commit()

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="Student Management System",
    page_icon="🎓",
    layout="wide"
)

# ---------------- FUNCTIONS ----------------

def get_students():
    return pd.read_sql_query("SELECT * FROM students", conn)

# ---------------- SIDEBAR ----------------

st.sidebar.title("🎓 Student Portal")
page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Add Student", "View Students", "Update Student", "Delete Student"]
)

# ---------------- DASHBOARD ----------------

if page == "Dashboard":

    st.title("🎓 Student Management System")
    st.write("Manage student information efficiently.")

    df = get_students()

    total = len(df)

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Students", total)
    col2.metric("Branches", df["branch"].nunique() if total else 0)
    col3.metric("Semesters", df["semester"].nunique() if total else 0)

    st.subheader("Recent Student Records")
    st.dataframe(df.tail(5), use_container_width=True)

# ---------------- ADD STUDENT ----------------

elif page == "Add Student":

    st.title("➕ Add New Student")

    with st.form("add_student_form"):

        name = st.text_input("Student Name")
        usn = st.text_input("USN")
        branch = st.selectbox(
            "Branch",
            ["CSE", "ISE", "AIML", "ECE", "EEE", "ME", "Civil", "Other"]
        )
        semester = st.selectbox("Semester", range(1, 9))
        email = st.text_input("Email Address")

        submit = st.form_submit_button("Add Student")

        if submit:
            if name.strip() and usn.strip():
                try:
                    cursor.execute(
                        """INSERT INTO students
                        (name, usn, branch, semester, email)
                        VALUES (?, ?, ?, ?, ?)""",
                        (name.strip(), usn.strip().upper(),
                         branch, semester, email.strip())
                    )
                    conn.commit()
                    st.success("Student added successfully!")
                except sqlite3.IntegrityError:
                    st.error("This USN already exists.")
            else:
                st.warning("Please enter the student name and USN.")

# ---------------- VIEW STUDENTS ----------------

elif page == "View Students":

    st.title("📋 Student Records")

    df = get_students()

    search = st.text_input("Search by name or USN")

    if search:
        df = df[
            df["name"].str.contains(search, case=False, na=False) |
            df["usn"].str.contains(search, case=False, na=False)
        ]

    st.dataframe(df, use_container_width=True)

# ---------------- UPDATE STUDENT ----------------

elif page == "Update Student":

    st.title("✏️ Update Student Details")

    df = get_students()

    if not df.empty:

        selected = st.selectbox("Select Student", df["usn"].tolist())

        student = df[df["usn"] == selected].iloc[0]

        with st.form("update_form"):

            name = st.text_input("Name", student["name"])
            branch = st.text_input("Branch", student["branch"])
            semester = st.number_input(
                "Semester", 1, 8, int(student["semester"])
            )
            email = st.text_input("Email", student["email"] or "")

            update = st.form_submit_button("Update Details")

            if update:
                cursor.execute("""
                    UPDATE students
                    SET name=?, branch=?, semester=?, email=?
                    WHERE usn=?
                """, (name, branch, semester, email, selected))

                conn.commit()
                st.success("Student details updated successfully!")
    else:
        st.info("No student records available.")

# ---------------- DELETE STUDENT ----------------

elif page == "Delete Student":

    st.title("🗑️ Delete Student")

    df = get_students()

    if not df.empty:

        selected = st.selectbox("Select Student USN", df["usn"].tolist())

        if st.button("Delete Student", type="primary"):

            cursor.execute(
                "DELETE FROM students WHERE usn=?",
                (selected,)
            )

            conn.commit()
            st.success("Student deleted successfully!")
    else:
        st.info("No student records available.")
