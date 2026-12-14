# pip install streamlit
# run: streamlit run StudentGradeManager_Streamlit.py

import streamlit as st

MIN_MARK = 0
MAX_MARK = 100

GRADE_COLORS = {
    "A": "#2e7d32",
    "B": "#558b2f",
    "C": "#f9a825",
    "D": "#ef6c00",
    "E": "#c62828",
}

st.set_page_config(page_title="Student Grade Manager", page_icon="🎓", layout="centered")

st.markdown(
    """
    <style>
    .block-container { max-width: 700px; padding-top: 2rem; padding-bottom: 2rem; }
    .stApp { background-color: #0e1117; color: #e6e6e6; font-size: 14px; }
    h1 { color: #4fc3f7; text-align: center; padding-bottom: 6px; font-size: 1.6rem; }
    h2 { color: #90caf9; border-bottom: 2px solid #2d3748; padding-bottom: 4px; font-size: 1.1rem; }
    label, .stMarkdown, p { color: #e6e6e6 !important; font-size: 14px; }
    div[data-testid="stForm"] {
        background-color: #1a1f2b;
        padding: 14px;
        border-radius: 12px;
        border: 1px solid #2d3748;
    }
    div[data-testid="stTextInput"] input,
    div[data-testid="stNumberInput"] input {
        background-color: #0e1117 !important;
        color: #ffffff !important;
        border: 1px solid #3d4a5c !important;
    }
    div[data-testid="stMetric"] {
        background-color: #1a1f2b;
        border-radius: 10px;
        padding: 10px;
        border: 1px solid #2d3748;
    }
    div[data-testid="stMetricLabel"] { color: #90caf9 !important; }
    div[data-testid="stMetricValue"] { color: #ffffff !important; }
    div[data-testid="stFormSubmitButton"] button,
    div[data-testid="stBaseButton-secondaryFormSubmit"] button,
    div[data-testid="stBaseButton-secondary"] button,
    .stButton button,
    button {
        background-color: #1565c0 !important;
        color: #ffffff !important;
        border: 1px solid #1976d2 !important;
    }
    div[data-testid="stFormSubmitButton"] button:hover,
    .stButton button:hover,
    button:hover {
        background-color: #1976d2 !important;
        color: #ffffff !important;
        border: 1px solid #42a5f5 !important;
    }
    div[data-testid="stFormSubmitButton"] button p,
    .stButton button p,
    button p {
        color: #ffffff !important;
    }
    div[data-testid*="Alert"], div[class*="stAlert"], div[role="alert"] {
        background-color: #1a1f2b !important;
        border: 1px solid #2d3748 !important;
    }
    div[data-testid*="Alert"] *, div[class*="stAlert"] *, div[role="alert"] * {
        color: #e6e6e6 !important;
        fill: #90caf9 !important;
    }
    .grade-table { width: 100%; border-collapse: collapse; margin-top: 10px; color: #e6e6e6; }
    .grade-table th {
        background-color: #1a1f2b;
        color: #90caf9;
        padding: 10px;
        text-align: left;
    }
    .grade-table td {
        padding: 10px;
        border-bottom: 1px solid #2d3748;
        color: #e6e6e6;
    }
    .grade-badge {
        padding: 3px 10px;
        border-radius: 8px;
        color: white;
        font-weight: bold;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

if "students" not in st.session_state:
    st.session_state.students = []


def get_grade(mark):
    """Return the letter grade for a mark. Boundaries are inclusive."""
    if mark >= 90:
        return "A"
    if mark >= 80:
        return "B"
    if mark >= 70:
        return "C"
    if mark >= 60:
        return "D"
    return "E"


st.title("🎓 Student Grade Manager")

st.header("Add Student")
with st.form("add_student_form", clear_on_submit=True):
    name = st.text_input("Student name")
    mark = st.number_input(
        f"Mark ({MIN_MARK}-{MAX_MARK})", min_value=MIN_MARK, max_value=MAX_MARK, step=1
    )
    submitted = st.form_submit_button("Add student")

    if submitted:
        name = name.strip()
        if not name:
            st.error("Name cannot be empty.")
        elif any(ch.isdigit() for ch in name):
            st.error("Name should not contain digits.")
        else:
            already_there = any(
                s["name"].lower() == name.lower() for s in st.session_state.students
            )
            if already_there:
                st.warning(f"A student named '{name}' already exists. Added anyway.")
            st.session_state.students.append({"name": name, "mark": int(mark)})
            st.success(f"Added {name}: {int(mark)} ({get_grade(int(mark))})")

st.header("Results")
students = st.session_state.students

if not students:
    st.info("No students yet. Add a student above.")
else:
    rows = ""
    for s in students:
        grade = get_grade(s["mark"])
        color = GRADE_COLORS[grade]
        rows += (
            f"<tr><td>{s['name']}</td><td>{s['mark']}</td>"
            f"<td><span class='grade-badge' style='background-color:{color}'>{grade}</span></td></tr>"
        )
    st.markdown(
        f"""
        <table class="grade-table">
            <tr><th>Name</th><th>Mark</th><th>Grade</th></tr>
            {rows}
        </table>
        """,
        unsafe_allow_html=True,
    )

    marks = [s["mark"] for s in students]
    average = sum(marks) / len(marks)
    col1, col2, col3 = st.columns(3)
    col1.metric("Average", f"{average:.1f}")
    col2.metric("Highest", max(marks))
    col3.metric("Lowest", min(marks))

    if st.button("Clear all students"):
        st.session_state.students = []
        st.rerun()
