import streamlit as st

st.set_page_config(page_title="AI Resume & Portfolio Builder")

st.title("📄 AI Resume & Portfolio Builder")

st.write("""
Many students struggle to present their skills in a professional format.
This AI tool helps generate tailored resumes, cover letters, and portfolio content.
""")

menu = st.tabs(["📄 Resume Generator", "✉ Cover Letter Generator", "🌐 Portfolio Builder"])

# ---------------- RESUME GENERATOR ----------------
with menu[0]:
    st.subheader("Generate Your Professional Resume")

    name = st.text_input("Full Name")
    email = st.text_input("Email")
    phone = st.text_input("Phone Number")
    education = st.text_area("Education Details")
    skills = st.text_area("Skills")
    projects = st.text_area("Projects")
    experience = st.text_area("Work Experience")

    if st.button("Generate Resume"):
        if name and education and skills:

            resume_output = f"""
{name}
Email: {email}
Phone: {phone}

EDUCATION:
{education}

SKILLS:
{skills}

PROJECTS:
{projects}

EXPERIENCE:
{experience}
            """

            st.success("Resume Generated Successfully!")
            st.text_area("Your Resume", resume_output, height=400)
        else:
            st.warning("Please fill required fields.")

# ---------------- COVER LETTER ----------------
with menu[1]:
    st.subheader("Generate Cover Letter")

    company = st.text_input("Company Name")
    role = st.text_input("Job Role")

    if st.button("Generate Cover Letter"):
        if name and company and role:

            cover_letter = f"""
Dear Hiring Manager,

I am excited to apply for the position of {role} at {company}.
With my background in {education} and skills in {skills},
I am confident I can contribute to your organization.

Sincerely,
{name}
            """

            st.success("Cover Letter Generated!")
            st.text_area("Your Cover Letter", cover_letter, height=300)
        else:
            st.warning("Please fill required fields.")

# ---------------- PORTFOLIO ----------------
with menu[2]:
    st.subheader("Generate Portfolio Content")

    about = st.text_area("Write About Yourself")

    if st.button("Generate Portfolio"):
        if name and about:

            portfolio = f"""
Welcome to {name}'s Portfolio

About Me:
{about}

Skills:
{skills}

Projects:
{projects}

Contact:
Email: {email}
Phone: {phone}
            """

            st.success("Portfolio Content Generated!")
            st.text_area("Portfolio Output", portfolio, height=350)
        else:
            st.warning("Please provide details.")