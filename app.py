import streamlit as st
import json

FILE_NAME = "students.json"

st.set_page_config(
    page_title="Student Grade Management System",
    layout="wide"
)

st.title("🎓 Student Grade Management System")

# -------------------------
# Functions
# -------------------------

def load_students():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except:
        return []

def save_students(students):
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)

def calculate_grade(percentage):
    if percentage >= 95:
        return "S"
    elif percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "Fail"

# -------------------------
# Sidebar
# -------------------------

menu = [
    "Add Student",
    "Display Students",
    "Search Student",
    "Update Student",
    "Delete Student"
]

choice = st.sidebar.selectbox("Select Menu", menu)

# -------------------------
# Add Student
# -------------------------

if choice == "Add Student":

    st.header("Add Student")

    roll_no = st.number_input(
        "Roll Number",
        min_value=1,
        step=1,
        key="add_roll"
    )

    name = st.text_input(
        "Student Name",
        key="add_name"
    )

    english = st.number_input(
        "English Marks",
        min_value=0,
        max_value=100,
        key="eng"
    )

    mathematics = st.number_input(
        "Mathematics Marks",
        min_value=0,
        max_value=100,
        key="math"
    )

    science = st.number_input(
        "Science Marks",
        min_value=0,
        max_value=100,
        key="sci"
    )

    if st.button("Add Student"):

        students = load_students()

        total = english + mathematics + science
        percentage = total / 3
        grade = calculate_grade(percentage)

        student = {
            "roll_no": int(roll_no),
            "name": name,
            "english": int(english),
            "mathematics": int(mathematics),
            "science": int(science),
            "total": int(total),
            "percentage": round(percentage, 2),
            "grade": grade
        }

        students.append(student)

        save_students(students)

        st.success("Student Added Successfully!")
        # -------------------------
# Display Students
# -------------------------

elif choice == "Display Students":

    st.header("Student Records")

    students = load_students()

    if len(students) == 0:
        st.warning("No Student Records Found")
    else:
        st.table(students)


# -------------------------
# Search Student
# -------------------------

elif choice == "Search Student":

    st.header("Search Student")

    roll_no = st.number_input(
        "Enter Roll Number",
        min_value=1,
        step=1,
        key="search_roll"
    )

    if st.button("Search Student"):

        students = load_students()

        found = False

        for student in students:
            if student["roll_no"] == int(roll_no):
                st.success("Student Found")
                st.write(student)
                found = True
                break

        if not found:
            st.error("Student Not Found")
            # -------------------------
# Update Student
# -------------------------

elif choice == "Update Student":

    st.header("Update Student")

    roll_no = st.number_input(
        "Enter Roll Number",
        min_value=1,
        step=1,
        key="update_roll"
    )

    students = load_students()

    for student in students:
        if student["roll_no"] == int(roll_no):

            name = st.text_input(
                "Student Name",
                value=student["name"],
                key="update_name"
            )

            english = st.number_input(
                "English Marks",
                0, 100,
                value=student["english"],
                key="update_eng"
            )

            mathematics = st.number_input(
                "Mathematics Marks",
                0, 100,
                value=student["mathematics"],
                key="update_math"
            )

            science = st.number_input(
                "Science Marks",
                0, 100,
                value=student["science"],
                key="update_sci"
            )

            if st.button("Update Student"):

                total = english + mathematics + science
                percentage = total / 3
                grade = calculate_grade(percentage)

                student["name"] = name
                student["english"] = english
                student["mathematics"] = mathematics
                student["science"] = science
                student["total"] = total
                student["percentage"] = round(percentage, 2)
                student["grade"] = grade

                save_students(students)

                st.success("Student Updated Successfully!")

            break

# -------------------------
# Delete Student
# -------------------------

elif choice == "Delete Student":

    st.header("Delete Student")

    roll_no = st.number_input(
        "Enter Roll Number",
        min_value=1,
        step=1,
        key="delete_roll"
    )

    if st.button("Delete Student"):

        students = load_students()

        found = False

        for student in students:
            if student["roll_no"] == int(roll_no):
                students.remove(student)
                save_students(students)
                st.success("Student Deleted Successfully!")
                found = True
                break

        if not found:
            st.error("Student Not Found")