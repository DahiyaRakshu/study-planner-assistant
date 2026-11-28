# StudyPlan Assistant

A small Streamlit assistant for students organizing revision. It remembers subjects and goals in the current chat, can count days to an exam and evenly divide revision hours, and shows the exact tools used under each response.

## Run locally

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

Paste your own Gemini API key in the sidebar. The app uses it for the current session and does not write it or chat messages to a file. There is no key in this repository.

## Tools I wrote

- `days_until_exam(exam_date)`: calculates calendar days from today to a date in `YYYY-MM-DD` format; invalid and past dates receive a helpful response.
- `split_revision_hours(total_hours, subjects)`: evenly allocates a positive number of hours across comma-separated subjects; invalid inputs receive a helpful response.

Both tools run as local Python functions without their own API key or internet access. The model chooses them through LangChain tool calling. The app sends each tool result back to the model and displays the result in a **Tools used** panel.

## Limits

This assistant supports study planning and general study habits. It does not provide medical, legal, or financial advice. Chat history is bounded and held in the Streamlit session only; using **Clear chat** resets it.

## Test evidence

See [`tests.md`](tests.md). The scenarios are prepared, but live Gemini results remain pending until run with a visitor's key. Do not report pending scenarios as passes.

## Builder reflection

**Why use a Python tool to count days instead of asking the model to do it?**
A date calculation needs exact arithmetic and depends on today's date. The tool applies Python's date handling consistently and returns a result the assistant can explain, instead of relying on a guessed calculation.

**How does the assistant remember details without a database?**
The app keeps recent user and assistant messages in Streamlit session state and sends a bounded slice with each new question. The history lasts for that browser session and Clear chat removes it; it is not intended as permanent storage.
