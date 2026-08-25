import streamlit as st
from pypdf import PdfReader
from dotenv import load_dotenv
import os
import requests


# -----------------------------
# Setup
# -----------------------------

load_dotenv()

api_key = os.getenv("OPENROUTER_API_KEY")

if "career_analysis" not in st.session_state:
    st.session_state.career_analysis = None

if "match_score" not in st.session_state:
    st.session_state.match_score = None

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []


# -----------------------------
# Page
# -----------------------------

st.title("🤖 AI Career Co-Pilot")

st.write(
    "Analyze your resume against a job description, "
    "identify skill gaps, and get personalized career guidance."
)

st.divider()


# -----------------------------
# Resume
# -----------------------------

resume = st.file_uploader(
    "Upload your resume (PDF)",
    type=["pdf"]
)


# -----------------------------
# Job Description
# -----------------------------

st.subheader("Job Description")

job_description_pdf = st.file_uploader(
    "Option 1: Upload job description (PDF)",
    type=["pdf"]
)

job_description_text = st.text_area(
    "Option 2: Paste job description",
    height=200
)


# -----------------------------
# Read Resume
# -----------------------------

resume_text = ""

if resume is not None:

    reader = PdfReader(resume)

    for page in reader.pages:

        page_text = page.extract_text()

        if page_text:
            resume_text = resume_text + page_text

    st.success("Resume uploaded successfully!")


# -----------------------------
# Read Job Description
# -----------------------------

jd_text = ""

if job_description_pdf is not None:

    reader = PdfReader(job_description_pdf)

    for page in reader.pages:

        page_text = page.extract_text()

        if page_text:
            jd_text = jd_text + page_text

elif job_description_text.strip():

    jd_text = job_description_text


# -----------------------------
# Job Description Status
# -----------------------------

if jd_text:

    st.success("Job description added successfully!")


# -----------------------------
# Analyze Career Fit
# -----------------------------

if st.button("Analyze My Career Fit"):

    if resume is None:

        st.warning("Please upload your resume.")

    elif not jd_text:

        st.warning("Please provide a job description.")

    else:

        prompt = f"""
You are an AI Career Co-Pilot helping a candidate evaluate their fit for a job.

Analyze the candidate's resume against the job description.

RESUME:
{resume_text}

JOB DESCRIPTION:
{jd_text}

Give a practical career assessment.

At the very beginning of your response, provide:
MATCH_SCORE: <number from 0 to 100>

Choose the score based on how well the resume matches the
important requirements in the job description.
Do not give a score simply because the candidate has some
related skills.

Use exactly these sections:

## Overall Fit
Give a short assessment of how well the candidate matches the role.
Do not invent experience or skills that are not present in the resume.

## Strong Matches
List the skills, education, projects, or experience from the resume that match the job requirements.

## Skill Gaps
List important skills or requirements in the job description that are missing or weak in the resume.

## Recommended Learning
Suggest the most important skills the candidate should learn for this role.
Prioritize them from most important to least important.

## Recommended Project
Suggest one practical project that would strengthen the candidate's profile for this specific role.
Explain briefly why it is relevant.

## Final Recommendation
Give a short conclusion about the candidate's current fit and what they should focus on next.

Be concise, realistic, and based only on the provided resume and job description.
"""

        response = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            },
            json={
                "model": "openrouter/free",
                "messages": [
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            }
        )

        result = response.json()

        if response.status_code == 200:

            answer = result["choices"][0]["message"]["content"]

            # -----------------------------
            # Extract Match Score
            # -----------------------------

            match_score = None

            for line in answer.splitlines():

                if line.startswith("MATCH_SCORE:"):

                    try:

                        match_score = int(
                            line.split(":")[1].strip()
                        )

                    except ValueError:

                        match_score = None


            # -----------------------------
            # Remove Technical Score
            # -----------------------------

            display_answer = "\n".join(
                line
                for line in answer.splitlines()
                if not line.startswith("MATCH_SCORE:")
            )


            # -----------------------------
            # Save Analysis
            # -----------------------------

            st.session_state.career_analysis = display_answer

            st.session_state.match_score = match_score

        else:

            st.error("Something went wrong while contacting the AI.")

            st.write(result)


# -----------------------------
# Display Saved Career Analysis
# -----------------------------

if st.session_state.career_analysis:

    st.subheader("Career Analysis")

    if st.session_state.match_score is not None:

        st.metric(
            "Career Fit Score",
            f"{st.session_state.match_score}%"
        )

    st.write(
        st.session_state.career_analysis
    )


# -----------------------------
# Career Co-Pilot Chat
# -----------------------------

st.subheader("Ask Your Career Co-Pilot")

user_question = st.text_input(
    "Ask a question about your resume and this job"
)


if st.button("Ask Co-Pilot"):

    if resume is None:

        st.warning("Please upload your resume first.")

    elif not jd_text:

        st.warning("Please provide a job description first.")

    elif not st.session_state.career_analysis:

        st.warning("Please analyze your career fit first.")

    elif not user_question.strip():

        st.warning("Please enter a question.")

    else:

        chat_prompt = f"""
You are an AI Career Co-Pilot.

Use the candidate's resume, job description,
previous career analysis, and conversation history.

RESUME:
{resume_text}

JOB DESCRIPTION:
{jd_text}

PREVIOUS CAREER ANALYSIS:
{st.session_state.career_analysis}

CONVERSATION HISTORY:
{st.session_state.chat_history}

USER QUESTION:
{user_question}

Answer the user's question specifically based on the
provided information.

Do not invent skills, experience, education,
certifications, or achievements.

Give practical and concise advice.
"""

        response = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            },
            json={
                "model": "openrouter/free",
                "messages": [
                    {
                        "role": "user",
                        "content": chat_prompt
                    }
                ]
            }
        )

        result = response.json()

        if response.status_code == 200:

            answer = result["choices"][0]["message"]["content"]


            # -----------------------------
            # Save Question + Answer
            # -----------------------------

            st.session_state.chat_history.append(
                {
                    "question": user_question,
                    "answer": answer
                }
            )

        else:

            st.error("Something went wrong while contacting the AI.")

            st.write(result)


# -----------------------------
# Display Chat History
# -----------------------------

for chat in st.session_state.chat_history:

    st.write("**You:**")

    st.write(chat["question"])

    st.write("**Career Co-Pilot:**")

    st.write(chat["answer"])

    st.divider()