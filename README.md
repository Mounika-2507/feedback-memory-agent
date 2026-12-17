# Feedback Memory Agent (Hindsight + Groq)

Connects customer feedback across channels and time, remembers which fixes engineering
shipped, and flags a REGRESSION when a fixed problem comes back.

## Setup
1. `pip install -r requirements.txt`
2. Copy `.env.example` to `.env` and fill in HINDSIGHT_BASE_URL, HINDSIGHT_API_KEY, GROQ_API_KEY
3. `python seed.py`
4. `streamlit run app.py`

## How Hindsight memory is used
- `retain` (agent.py: retain_feedback, retain_fix; seed.py): feedback items and shipped fixes
  are stored with channel, product area, sentiment and date
- `recall` (agent.py: recall_related): each new complaint is checked against all past
  feedback and fixes by meaning, across channels
- Verdicts: NEW_ISSUE, RECURRING, REGRESSION (the same problem returned after a fix date)
- The UI has a memory ON/OFF toggle and a "Recalled from Hindsight" panel

## Tools used while building
- Band desktop: [WRITE HONESTLY HOW YOU USED IT]
- Groq for the reasoning model, Hindsight Cloud for memory
