from fastapi import FastAPI, HTTPException
from github_client import fetch_issue
from llm_agent import analyze_with_llm
from schemas import IssueAnalysis

app = FastAPI(title="AI GitHub Issue Agent")

@app.post("/analyze", response_model=IssueAnalysis)
def analyze(repo_url: str, issue_number: int):
    try:
        issue = fetch_issue(repo_url, issue_number)
        analysis = analyze_with_llm(issue)
        return analysis
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Internal Server Error")
