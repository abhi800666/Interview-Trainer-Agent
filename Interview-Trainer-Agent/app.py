import streamlit as st

st.set_page_config(
    page_title="Interview Trainer Agent",
    layout="wide"
)

st.title("AI-Powered Interview Trainer Agent")

name = st.text_input("Enter Your Name")

role = st.selectbox(
    "Select Target Role",
    [
        "Software Engineer",
        "Cloud Engineer",
        "DevOps Engineer",
        "Cybersecurity Analyst"
    ]
)

resume = st.file_uploader(
    "Upload Resume",
    type=["pdf", "docx"]
)

if st.button("Generate Interview Questions"):

    questions = [
        "Tell me about yourself.",
        "Explain CI/CD Pipeline.",
        "What is Docker?",
        "Why should we hire you?"
    ]

    st.subheader("Generated Questions")

    for question in questions:
        st.write(question)

st.sidebar.title("Features")

st.sidebar.write("Resume Analysis")
st.sidebar.write("Mock Interview")
st.sidebar.write("Feedback & Scoring")
st.sidebar.write("Career Guidance")