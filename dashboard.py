import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="Resume AI Dashboard", layout="wide")

st.title("🚀 Resume Intelligence Dashboard")

tab1, tab2 = st.tabs(["📄 Resume Ranking", "📊 Analytics"])

# -------------------------
# TAB 1: Resume Ranking
# -------------------------
with tab1:
    st.header("Upload Resume")

    uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])
    job_description = st.text_area("Enter Job Description")

    if st.button("Analyze Resume"):
        if uploaded_file and job_description:

            files = [
    ("file", (uploaded_file.name, uploaded_file.getvalue(), "application/pdf"))
]

            data = {
                "job_description": job_description
            }

            response = requests.post(
                f"{API_URL}/rank/",
                files=files,
                data=data
            )

            st.write("Status:", response.status_code)
            st.write("Response:", response.text)

            if response.status_code == 200:
                result = response.json()

                st.success("Analysis Complete ✅")
                st.metric("Match Score", f"{result['score']} %")

                if result["missing_skills"]:
                    st.subheader("Missing Skills")
                    for skill in result["missing_skills"]:
                        st.write(f"- {skill}")
                else:
                    st.write("No missing skills 🎯")
            else:
                st.error("Something went wrong.")
        else:
            st.warning("Please upload file and enter job description.")

# -------------------------
# TAB 2: Analytics
# -------------------------
with tab2:
    st.header("System Analytics")

    if st.button("Refresh Analytics"):
        response = requests.get(f"{API_URL}/analytics/summary")

        if response.status_code == 200:
            data = response.json()

            col1, col2, col3 = st.columns(3)

            col1.metric("Total Resumes", data["total_resumes_analyzed"])
            col2.metric("Average Score", data["average_similarity_score"])
            col3.metric("Most Missing Skill", data["most_commonly_missing_skill"])
        else:
            st.error("Could not fetch analytics.")