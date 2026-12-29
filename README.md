# AI Debate Arena

AI Debate Arena is a Streamlit app that uses Gemini to run a short debate between two AI agents. One agent argues for the topic, one argues against it, and an optional AI judge scores the debate.

## Setup

1. Create and activate a virtual environment.
2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Create a `.env` file in the project root:

```text
GEMINI_API_KEY=your_api_key_here
```

## Run the App

```powershell
streamlit run streamlit_app.py
```

## Run Tests

```powershell
python -m unittest discover
```

## Project Layout

- `streamlit_app.py` - Streamlit user interface.
- `app/debate_engine.py` - Gemini client setup, debate prompts, debate orchestration, and judge logic.
- `app/debate.py`, `app/main.py`, `app/con_agent.py`, `app/judge.py` - older prototype scripts kept for reference.

## Notes

The Streamlit app supports one or two debate rounds. The judge can be enabled or disabled from the sidebar.
