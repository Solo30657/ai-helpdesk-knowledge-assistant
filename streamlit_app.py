import requests
import streamlit as st

API_URL = "http://127.0.0.1:8000/ask"

st.set_page_config(page_title="AI Helpdesk Knowledge Assistant", page_icon="💡", layout="centered")

st.title("AI Helpdesk Knowledge Assistant")
st.caption("Demo mode: grounded answers from local IT support documents")

st.markdown("### Sample Questions")
samples = [
    "How do I reset my VPN password?",
    "Outlook is not syncing on my laptop.",
    "I cannot access the shared drive from home.",
    "How do I unlock my account?",
    "The mapped drive is missing after restart."
]
for s in samples:
    st.write(f"- {s}")

question = st.text_area("Enter an IT support question", height=100)

if st.button("Get Answer"):
    if not question.strip():
        st.warning("Please enter a support question.")
    else:
        try:
            response = requests.post(API_URL, json={"question": question}, timeout=10)
            response.raise_for_status()
            data = response.json()

            st.subheader("Response")
            st.write(f"**Answer:** {data['answer']}")
            st.write(f"**Source:** {data['source']}")
            st.write(f"**Confidence:** {data['confidence']}")
            st.write(f"**Suggested Next Step:** {data['suggested_next_step']}")
        except requests.exceptions.ConnectionError:
            st.error("Could not connect to the FastAPI backend. Start it with: uvicorn app.main:app --reload")
        except Exception as e:
            st.error(f"Something went wrong: {e}")
