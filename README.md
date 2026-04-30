# AI Viral Post Generator

Python app that connects to the Groq API to generate social media posts - user picks a topic, tone, and platform and gets AI-generated content instantly.

## Tech Stack
Python · Groq API · Streamlit · REST API

## Run Locally
pip install -r requirements.txt
# Add your GROQ_API_KEY to a .env file
streamlit run API.py

## What it does
- Takes user input for topic, tone, and target platform
- Calls Groq API and parses the response
- Returns multiple post variations with error handling

---
Built by Shanmugaapriyaa Swaminathan - github.com/ShaRiyaa5
