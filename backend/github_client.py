import requests
from config import GITHUB_TOKEN

HEADERS = {
    "Authorization": f"token {GITHUB_TOKEN}" if GITHUB_TOKEN else None
}

def fetch_issue(repo_url: str, issue_number: int):
    repo_url = repo_url.strip()
    owner, repo = repo_url.rstrip("/").split("/")[-2:]

    issue_url = f"https://api.github.com/repos/{owner}/{repo}/issues/{issue_number}"
    comments_url = issue_url + "/comments"

    issue_resp = requests.get(issue_url, headers=HEADERS)

    # 🔥 EDGE CASE HANDLING
    if issue_resp.status_code != 200:
        raise ValueError("GitHub issue not found")

    issue = issue_resp.json()
    comments = requests.get(comments_url, headers=HEADERS).json()

    return {
        "title": issue.get("title", ""),
        "body": issue.get("body", ""),
        "comments": [c.get("body", "") for c in comments]
    }
