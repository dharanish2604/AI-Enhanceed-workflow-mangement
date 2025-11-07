import streamlit as st
import pandas as pd

st.set_page_config(page_title="AI Workforce Optimizer", layout="wide")

st.title("🤖 AI-Enhanced Workforce Planning Dashboard")

# Sidebar for uploading data
st.sidebar.header("Upload Your Data")
emp_file = st.sidebar.file_uploader("Upload Employee Data CSV", type=["csv"])
task_file = st.sidebar.file_uploader("Upload Task Data CSV", type=["csv"])

# Main logic
if emp_file and task_file:
    emp_df = pd.read_csv(emp_file)
    task_df = pd.read_csv(task_file)

    st.subheader("📋 Employee Overview")
    st.dataframe(emp_df)

    st.subheader("🛠️ Task List")
    st.dataframe(task_df)

    # Assign tasks
    st.subheader("✅ Optimized Task Assignment")

    assignments = []
    for _, task in task_df.iterrows():
        eligible = emp_df[(emp_df["Department"] == task["Dept"]) & 
                          (emp_df["SkillLevel"] >= task["RequiredSkill"])]
        
        if not eligible.empty:
            eligible = eligible.copy()
            eligible["Score"] = eligible["SkillLevel"] * 2 + eligible["AvailableHours"] - eligible["FatigueLevel"] * 1.5
            best_fit = eligible.sort_values("Score", ascending=False).iloc[0]
            assignments.append({
                "TaskID": task["TaskID"],
                "AssignedTo": best_fit["Name"],
                "EmployeeID": best_fit["EmployeeID"],
                "Department": task["Dept"],
                "Score": round(best_fit["Score"], 2)
            })
        else:
            assignments.append({
                "TaskID": task["TaskID"],
                "AssignedTo": "No eligible employee",
                "EmployeeID": "-",
                "Department": task["Dept"],
                "Score": 0
            })

    result_df = pd.DataFrame(assignments)
    st.dataframe(result_df)

    # Download option
    st.download_button("📥 Download Assignment CSV", result_df.to_csv(index=False), "optimized_assignments.csv", "text/csv")
else:
    st.info("Upload both employee and task CSV files to continue."