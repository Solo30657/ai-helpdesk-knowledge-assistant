# AI Helpdesk Knowledge Assistant

A retrieval-based AI support assistant that answers common IT helpdesk questions using approved internal support documents.

## Business Problem
Helpdesk teams spend time answering repeated support questions that are already documented in internal guides. This project demonstrates how an AI knowledge assistant can retrieve the most relevant support document and return a grounded answer with source attribution and next-step guidance.

## Features
- Answers common IT support questions from local support documents
- Returns structured output:
  - answer
  - source
  - confidence
  - suggested_next_step
- Zero-cost demo mode using keyword retrieval and rule-based answer generation
- FastAPI backend
- Streamlit UI for simple local testing
- Designed for future integration with ITSM and knowledge systems

## Demo Screenshots

### Example 1: VPN Password Reset

![VPN Question](screenshots/question_1.png)
![VPN Answer](screenshots/answer_1.png)

---

### Example 2: Outlook Sync Issue

![Outlook Question](screenshots/question_2.png)
![Outlook Answer](screenshots/answer_2.png)

## Project Structure
```text
ai-helpdesk-knowledge-assistant/
│
├── app/
│   ├── main.py
│   ├── retrieval.py
│   ├── generator.py
│   ├── models.py
│   └── demo_data.py
│
├── docs/
│   ├── vpn_access_guide.txt
│   ├── password_reset_guide.txt
│   ├── outlook_sync_guide.txt
│   └── shared_drive_access_guide.txt
│
├── streamlit_app.py
├── requirements.txt
├── run_demo.bat
└── README.md
```

## Example Questions
- How do I reset my VPN password?
- I forgot my password. What should I do?
- Outlook is not syncing on my laptop.
- I cannot access the shared drive from home.
- My VPN is connected but I still cannot reach internal files.
- How do I unlock my account?
- Outlook keeps asking for my password.
- The shared drive disappeared after I restarted my computer.
- I am remote and need to reconnect the mapped drive.
- What should I do if password reset does not work?

## Demo Mode
Demo mode runs entirely on local support documents with no API key required. It retrieves the best matching support guide using keyword scoring and generates a grounded answer from the matched document.

## Run Locally

### 1. Create and activate a virtual environment
```bash
python -m venv .venv
.venv\Scripts\activate
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Start the FastAPI backend
```bash
uvicorn app.main:app --reload
```

### 4. Start the Streamlit UI
```bash
streamlit run streamlit_app.py
```

## API Example
POST `/ask`
```json
{
  "question": "How do I reset my VPN password?"
}
```

Example response:
```json
{
  "answer": "1. Open the company VPN portal or launch the approved VPN client. 2. Sign in with your company username and current password. 3. If you forgot your VPN password, select Forgot Password in the portal and follow the reset instructions sent to your email.",
  "source": "VPN Access Guide",
  "confidence": "High",
  "suggested_next_step": "Contact the network team if the reset email does not arrive within 10 minutes or the VPN client still fails after reconnecting."
}
```

## Future Improvements
- Add PDF ingestion
- Add vector search / embeddings
- Add Azure AI Search
- Add source excerpts and citations
- Add ServiceNow knowledge base integration
- Add OpenAI or Azure OpenAI response mode
