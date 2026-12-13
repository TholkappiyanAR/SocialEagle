
# ==========================================
# WEEK 1 - DAY 4
# STUDENT GRADE MANAGER
# Streamlit Web Application
# ==========================================

import streamlit as st

# ==========================================
# STEP 1: PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Student Grade Manager",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 Student Grade Manager")
st.write("Manage student marks and grades.")

# ==========================================
# STEP 2: SESSION STATE
# ==========================================

# Experiment:
# First try using students = [] here.
# Add Priya and then Arun.
# You will notice that Priya disappears
# because Streamlit reruns the entire script.
#
# Solution:
# Use st.session_state to preserve records
# across Streamlit reruns.

if "students" not in st.session_state:
    st.session_state.students = []


# ==========================================
# STEP 3: CALCULATE STUDENT GRADE
# Same grading logic as Day 2
# ==========================================

def get_grade(mark):

    if mark >= 90:
        return "A"

    elif mark >= 80:
        return "B"

    elif mark >= 70:
        return "C"

    elif mark >= 60:
        return "D"

    else:
        return "E"


# ==========================================
# STEP 4: ADD STUDENT FORM
# ==========================================

st.subheader("Add Student")

with st.form("add_student", clear_on_submit=True):

    name = st.text_input("Name")

    mark = st.number_input(
        "Mark",
        min_value=0.0,
        max_value=100.0,
        value=0.0,
        step=1.0
    )

    submitted = st.form_submit_button("Add")

    if submitted:

        if not name.strip():

            st.error("Student name cannot be empty!")

        elif mark < 0 or mark > 100:

            st.error("Mark must be between 0 and 100!")

        else:

            # Calculate grade
            grade = get_grade(mark)

            # Create student record
            student = {
                "Name": name.strip(),
                "Mark": mark,
                "Grade": grade
            }

            # Store student in session state
            st.session_state.students.append(student)

            st.success(
                f"Student {name.strip()} added successfully!"
            )


# ==========================================
# STEP 5: DISPLAY STUDENT RESULTS
# ==========================================

st.subheader("Student Results")

if st.session_state.students:

    # Display all student records
    st.table(st.session_state.students)

    # ======================================
    # STEP 6: CALCULATE CLASS STATISTICS
    # ======================================

    marks = [
        student["Mark"]
        for student in st.session_state.students
    ]

    average = sum(marks) / len(marks)

    highest = max(marks)

    lowest = min(marks)

    # ======================================
    # STEP 7: DISPLAY CLASS METRICS
    # ======================================

    st.subheader("Class Statistics")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        label="Average",
        value=f"{average:.2f}"
    )

    col2.metric(
        label="Highest",
        value=f"{highest:.2f}"
    )

    col3.metric(
        label="Lowest",
        value=f"{lowest:.2f}"
    )

else:

    st.info(
        "No student records available. Please add a student."
    )


# ==========================================
# END OF STUDENT GRADE MANAGER
# ==========================================
