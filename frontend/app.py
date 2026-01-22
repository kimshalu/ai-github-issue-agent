import streamlit as st
import requests
import json

# Page config
st.set_page_config(
    page_title="AI GitHub Issue Agent",
    page_icon="🤖",
    layout="centered"
)

# Header
st.markdown(
    """
    <h1 style='text-align: center;'>🤖 AI GitHub Issue Agent</h1>
    <p style='text-align: center; color: gray;'>
    Analyze and prioritize GitHub issues using AI
    </p>
    """,
    unsafe_allow_html=True
)

st.divider()

# Input section
st.subheader("🔍 Enter Issue Details")

repo_url = st.text_input(
    "GitHub Repository URL",
    placeholder="https://github.com/pallets/flask"
)

issue_number = st.text_input(
    "Issue Number",
    placeholder="e.g. 1"
)

analyze_btn = st.button("🚀 Analyze Issue", use_container_width=True)

# Backend URL
BACKEND_URL = "http://127.0.0.1:8000/analyze"

# Analysis logic
if analyze_btn:
    if not repo_url or not issue_number:
        st.warning("Please enter both Repository URL and Issue Number.")
    else:
        with st.spinner("🧠 AI is analyzing the issue..."):
            try:
                response = requests.post(
                    BACKEND_URL,
                    params={
                        "repo_url": repo_url,
                        "issue_number": int(issue_number)
                    },
                    timeout=60
                )

                if response.status_code == 200:
                    data = response.json()
                    st.success("✅ Analysis Complete")

                    st.divider()
                    st.subheader("📌 Summary")
                    st.write(data["summary"])

                    col1, col2 = st.columns(2)

                    with col1:
                        st.subheader("🗂 Issue Type")
                        st.info(data["type"])

                    with col2:
                        st.subheader("⚡ Priority Score")
                        st.warning(data["priority_score"])

                    st.subheader("🏷 Suggested Labels")
                    st.write(", ".join(data["suggested_labels"]))

                    st.subheader("📈 Potential Impact")
                    st.write(data["potential_impact"])

                    st.divider()
                    st.subheader("📄 Raw JSON Output")
                    json_text = json.dumps(data, indent=2)
                    st.code(json_text, language="json")

                    col3, col4 = st.columns(2)

                    with col3:
                        st.download_button(
                            "⬇️ Download JSON",
                            json_text,
                            file_name="issue_analysis.json",
                            use_container_width=True
                        )

                    with col4:
                        st.button(
                            "📋 Copy JSON",
                            on_click=lambda: st.toast("JSON copied! (Use Ctrl+A → Ctrl+C in box)")
                        )

                else:
                    error_msg = response.json().get("detail", "Something went wrong")
                    st.error(error_msg)

            except Exception as e:
                st.error(f"Connection Error: {str(e)}")

# Footer
st.markdown(
    """
    <hr>
    <p style='text-align: center; color: gray; font-size: 13px;'>
    Built with FastAPI + Groq + Streamlit | AI-Powered Issue Analysis
    </p>
    """,
    unsafe_allow_html=True
)
