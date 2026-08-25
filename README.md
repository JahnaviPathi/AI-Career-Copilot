AI Career Co-Pilot

An AI-powered career assistant that analyzes a candidate's resume against a job description and provides personalized career guidance.

Features

Upload resume as PDF
Upload job description as PDF
Paste job description as text
Extract text from PDF files
AI-powered resume and job description analysis
Career fit score
Identify strong matching skills
Identify skill gaps
Personalized learning recommendations
Recommended project for the target role
AI Career Co-Pilot for follow-up questions
Continuous conversation during the session

Tech Stack

Python
Streamlit
OpenRouter API
Large Language Model (LLM)
PyPDF
python-dotenv
Requests

How It Works

Resume + Job Description
↓
PDF/Text Extraction
↓
OpenRouter API
↓
Free LLM
↓
Career Analysis
↓
Career Co-Pilot Chat

Setup

Clone the repository

git clone YOUR_GITHUB_REPOSITORY_URL

Create a virtual environment

python -m venv .venv

Activate the virtual environment

For Windows PowerShell:

.venv\Scripts\Activate.ps1

Install dependencies

pip install -r requirements.txt

Create the .env file

Create a file named .env in the project folder and add:

OPENROUTER_API_KEY=your_api_key_here

Do not upload your real API key to GitHub.

Run the application

streamlit run app.py

The application will open in your browser.

Security

The API key is stored in .env and is not committed to GitHub.

The .venv directory is also excluded from Git using .gitignore.

Never share or commit your real API key.

Project Structure

AI-Career-Copilot/

app.py
requirements.txt
README.md
.gitignore
.env
.venv/

.env and .venv/ are local files and should not be uploaded to GitHub.