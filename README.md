🤖 AI GitHub Issue Agent

Analyze, classify, and prioritize GitHub issues using AI.

An AI-powered web application that acts as a smart assistant for engineering teams, helping them quickly understand and triage GitHub issues using Large Language Models (LLMs).

Built as part of the Seedling Labs Craft Case – “Agentic Thinking in a Box”.

🚀 What This Project Does

Given:

A public GitHub repository URL

An issue number

The system:

Fetches issue data using the GitHub API.

Sends the issue context (title, body, comments) to an LLM.

Returns a structured AI analysis including:

One-line summary

Issue type classification

Priority score with justification

Suggested GitHub labels

Potential user impact

All results are displayed in a clean, interactive web UI.

🧠 Why This Is Interesting

This project demonstrates a real-world AI agent pipeline:

API → Data Ingestion → Prompt Engineering → LLM Reasoning → Structured Output → UI

It reflects how modern AI-native products are built:

Human + AI co-creation

Real production APIs

Robust edge-case handling

Clean system design

This is not just a model demo — it is a complete AI micro-product.

🏗️ Tech Stack
Backend

FastAPI – API layer

Groq LLM API – ultra-fast inference (LLaMA models)

GitHub REST API – issue data

Python

Frontend

Streamlit – interactive UI

Requests – API calls

📂 Project Structure
github-issue-agent/
│
├── backend/
│   ├── main.py            # FastAPI entry point
│   ├── github_client.py   # GitHub API integration
│   ├── llm_agent.py       # LLM reasoning logic
│   ├── schemas.py         # Pydantic response schema
│   ├── utils.py           # Helper utilities
│   ├── config.py          # Environment config
│   └── requirements.txt
│
├── frontend/
│   └── app.py             # Streamlit UI
│
├── .env.example           # Environment variables template
└── README.md

⚙️ Setup Instructions (Under 5 Minutes)
1. Clone the repository
git clone <your-repo-url>
cd github-issue-agent

2. Create virtual environment
python -m venv venv
venv\Scripts\activate  

3. Install dependencies
pip install -r backend/requirements.txt
pip install streamlit requests

4. Set environment variables

Create a .env file (copy from .env.example):

GROQ_API_KEY=your_groq_key_here
GITHUB_TOKEN=your_github_token_here  

▶️ Running the Application
Terminal 1 – Start Backend
cd backend
uvicorn main:app --reload


Backend runs on:

http://127.0.0.1:8000

Terminal 2 – Start Frontend
cd frontend
streamlit run app.py


Open in browser:

http://localhost:8501

🧪 Sample Test Inputs
Primary Demo Input
Repo URL: https://github.com/pallets/flask
Issue Number: 1

Other Good Tests
https://github.com/tiangolo/fastapi → 1
https://github.com/facebook/react → 1
https://github.com/streamlit/streamlit → 10

Edge Case Test
https://github.com/pallets/flask → 999999


Returns:

❌ GitHub issue not found (graceful error handling)

📤 Example AI Output
{
  "summary": "Implement dotted names for URL endpoints to handle large applications.",
  "type": "feature_request",
  "priority_score": "3 - affects many users by improving scalability.",
  "suggested_labels": ["enhancement", "routing"],
  "potential_impact": "Improves maintainability for large Flask apps."
}

🧩 Key Features

🔍 Real GitHub API integration

🧠 LLM-powered reasoning

📊 Structured JSON output

🖥 Interactive web UI

⏳ Loading indicators

📄 Downloadable results

📋 Copy JSON

⚠️ User-friendly error handling

🛡 Graceful handling of edge cases

💡 Thoughtful Enhancements

Beyond the core requirements:

Download JSON button

Clean UI sections with feedback

Graceful handling of:

Non-existent issues

Empty comments

Very long issue bodies

Human-readable error messages

These reflect a production engineering mindset.

🧪 Evaluation Mapping (Seedling Rubric)

| Criteria | How This Project Meets It |
|---------|----------------------------|
| Problem Solving | End-to-end AI agent |
| Prompt Engineering | Structured JSON output |
| System Design | Modular backend |
| Edge Cases | Handled gracefully |
| Code Quality | Clean & readable |
| Speed & Efficiency | Groq ultra-fast LLM |
| Tool Usage | FastAPI + Streamlit |
| Communication | Clear UI + README |
| Extra Mile | Download + Copy JSON |




📌 What This Demonstrates

This project shows:

How to build AI-native products

How to combine LLMs + APIs + UI

How to think in terms of agents, not scripts

How to ship real, usable AI systems

👩‍💻 Author

Shalu Kumari
Final-year Engineering Student
AI & Full-Stack Enthusiast

Built for the Seedling Labs Engineering Intern Craft Case.

🌱 Final Note

This project is designed as a microcosm of real AI product development — not just a demo, but a small, complete AI system.

“From raw data to AI reasoning to user experience — all in one box.”
