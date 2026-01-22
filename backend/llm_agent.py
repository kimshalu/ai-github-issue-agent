from groq import Groq
import json
from config import GROQ_API_KEY
from prompt import SYSTEM_PROMPT
from utils import truncate_text, safe_list

client = Groq(api_key=GROQ_API_KEY)

def analyze_with_llm(issue):
    title = truncate_text(issue["title"], 500)
    body = truncate_text(issue["body"], 2000)
    comments = safe_list(issue["comments"])

    prompt = f"""
{SYSTEM_PROMPT}

Analyze the following GitHub issue and return ONLY valid JSON.

Issue Title:
{title}

Issue Body:
{body}

Comments:
{comments}

Return JSON strictly in this format:
{{
 "summary": "...",
 "type": "bug | feature_request | documentation | question | other",
 "priority_score": "1-5 with justification",
 "suggested_labels": ["...", "..."],
 "potential_impact": "..."
}}
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        temperature=0,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt}
        ]
    )

    return json.loads(response.choices[0].message.content)
