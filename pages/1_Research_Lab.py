import streamlit as st
from modules.database import database

st.set_page_config(
    page_title="Research Lab | QuantumMind",
    page_icon="🔬",
    layout="wide"
)

# -------------------------------
# HEADER
# -------------------------------

st.title("🔬 Quantum Research Lab")
st.caption("Your personal workspace for scientific discovery.")

st.markdown("---")

# -------------------------------
# LOAD PROJECTS
# -------------------------------

try:
    projects = database.get_projects()
except Exception:
    st.error("Unable to load research projects.")
    st.stop()

# -------------------------------
# RESEARCH STATISTICS
# -------------------------------

col1, col2, col3 = st.columns(3)

col1.metric("Total Projects", len(projects))

col2.metric(
    "In Progress",
    sum(1 for project in projects if project[4] == "In Progress")
)

col3.metric(
    "Completed",
    sum(1 for project in projects if project[4] == "Completed")
)

st.markdown("---")

# -------------------------------
# CREATE PROJECT
# -------------------------------

st.subheader("🚀 Create a Research Project")

with st.form("research_project_form"):

    project_title = st.text_input(
        "Project Title",
        placeholder="Understanding Quantum Entanglement"
    )

    research_question = st.text_area(
        "Research Question",
        placeholder="What scientific question do you want to investigate?"
    )

    hypothesis = st.text_area(
        "Research Hypothesis",
        placeholder="What do you currently think the answer might be?"
    )

    submitted = st.form_submit_button(
        "Create Research Project",
        use_container_width=True
    )

    if submitted:

        if not project_title.strip() or not research_question.strip():
            st.error("Please enter a project title and research question.")

        else:
            try:
                database.save_project(
                    project_title.strip(),
                    research_question.strip(),
                    hypothesis.strip()
                )

                st.success("Research project created!")
                st.rerun()

            except Exception:
                st.error("Could not save the project. Please try again.")

st.markdown("---")

# -------------------------------
# DISPLAY PROJECTS
# -------------------------------

st.subheader("📚 Your Research Projects")

try:
    projects = database.get_projects()

    if not projects:
        st.info(
            "No research projects yet. "
            "Create your first project above!"
        )

    else:

        for project in projects:

            (
                project_id,
                project_title,
                question,
                hypothesis,
                status,
                created
            ) = project

            with st.expander(f"🔬 {project_title}"):

                st.write("**Research Question**")
                st.write(question)

                st.write("**Research Hypothesis**")
                st.write(hypothesis or "No hypothesis recorded.")

                st.write("**Current Status:**", status)
                st.caption(f"Created: {created}")

                # STATUS UPDATE

                allowed_statuses = [
                    "In Progress",
                    "Completed",
                    "Paused"
                ]

                current_index = (
                    allowed_statuses.index(status)
                    if status in allowed_statuses
                    else 0
                )

                new_status = st.selectbox(
                    "Update Project Status",
                    allowed_statuses,
                    index=current_index,
                    key=f"status_{project_id}"
                )

                if st.button(
                    "Save Status",
                    key=f"save_{project_id}"
                ):

                    try:
                        with database.connect() as connection:
                            connection.execute(
                                """
                                UPDATE research_projects
                                SET status = ?
                                WHERE id = ?
                                """,
                                (new_status, project_id)
                            )

                        st.success("Project status updated!")
                        st.rerun()

                    except Exception:
                        st.error("Unable to update project status.")

                # DELETE PROJECT

                if st.button(
                    "Delete Project",
                    key=f"delete_{project_id}"
                ):

                    try:
                        database.delete_project(project_id)
                        st.success("Project deleted.")
                        st.rerun()

                    except Exception:
                        st.error("Unable to delete project.")

except Exception:
    st.error("Something went wrong while displaying your projects.")

