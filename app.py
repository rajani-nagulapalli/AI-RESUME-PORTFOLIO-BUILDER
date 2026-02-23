import streamlit as st
from ai_helper import generate_ai_content
st.set_page_config(page_title="AI Resume & Portfolio Builder", layout="wide")

st.title("🚀 AI Resume & Portfolio Builder")

# ----------------------------
# Student Details Form
# ----------------------------
st.header("Enter Your Details")

name = st.text_input("Full Name")
email = st.text_input("Email")
phone = st.text_input("Phone")
education = st.text_area("Education")
skills = st.text_area("Skills")
projects = st.text_area("Projects")
experience = st.text_area("Experience")
career_goal = st.text_area("Career Objective")

col1, col2, col3 = st.columns(3)

# ----------------------------
# Resume Generation
# ----------------------------
if col1.button("Generate Resume"):

    prompt = f"""
    Create a professional ATS-friendly resume.

    Name: {name}
    Email: {email}
    Phone: {phone}
    Education: {education}
    Skills: {skills}
    Projects: {projects}
    Experience: {experience}
    Career Goal: {career_goal}

    Make it clean, structured, and professional.
    """

    with st.spinner("Generating Resume..."):
        result = generate_ai_content(prompt)

    st.subheader("Generated Resume")
    st.text_area("Resume Output", result, height=400)


# ----------------------------
# Cover Letter Generation
# ----------------------------
if col2.button("Generate Cover Letter"):

    prompt = f"""
    Write a professional cover letter for a student.

    Name: {name}
    Email: {email}
    Skills: {skills}
    Projects: {projects}
    Experience: {experience}
    Career Goal: {career_goal}

    Keep it formal and job-ready.
    """

    with st.spinner("Generating Cover Letter..."):
        result = generate_ai_content(prompt)

    st.subheader("Generated Cover Letter")
    st.text_area("Cover Letter Output", result, height=400)


# ----------------------------
# Portfolio Content Generation
# ----------------------------
if col3.button("Generate Portfolio Content"):

    prompt = f"""
    Create personal portfolio website content.

    Name: {name}
    Skills: {skills}
    Projects: {projects}
    Experience: {experience}
    Career Goal: {career_goal}

    Include:
    - About Me
    - Skills Section
    - Projects Section
    - Contact Section
    """

    with st.spinner("Generating Portfolio Content..."):
        result = generate_ai_content(prompt)

    st.subheader("Generated Portfolio Content")
    st.text_area("Portfolio Output", result, height=400)