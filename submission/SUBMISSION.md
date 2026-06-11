# HackerEarth Submission Checklist

**Deadline:** June 14, 2026, 11:59 PM IST  
**Portal:** [Microsoft Build AI on HackerEarth](https://www.hackerearth.com/lp/challenges/microsoft-build-ai)

## Deliverables

| # | Item | File / Link | Status |
|---|------|-------------|--------|
| 1 | Project Deck (PDF, ≤10 slides, ≤20 MB) | `submission/Aegis_Deck.pdf` (export from `deck.html`) | ☐ |
| 2 | Demo Video (MP4, ≤3 min, 720p+) | YouTube unlisted link | ☐ |
| 3 | Public GitHub Repo | https://github.com/ravirps/aegis | ☐ |
| 4 | Live Prototype URL | Streamlit Cloud URL | ☐ |

## How to Export the Deck PDF

1. Open `submission/deck.html` in Chrome
2. File → Print → Save as PDF
3. Rename to `Aegis_Deck.pdf` (or `TeamName_Deck.pdf` per rules)
4. Verify ≤ 10 slides, ≤ 20 MB

## How to Deploy Live URL

1. Push repo to GitHub (public)
2. [share.streamlit.io](https://share.streamlit.io) → New app → **`streamlit_app.py`**
3. Add Azure secrets in Streamlit Settings
4. Copy the `.streamlit.app` URL into submission

## Submission Portal Fields

```
GitHub URL:     https://github.com/ravirps/aegis
Live Demo URL:  https://<your-app>.streamlit.app
Video URL:      https://youtube.com/watch?v=...
Deck:           Upload Aegis_Deck.pdf
```

## Pre-Submit Smoke Test

```bash
git clone https://github.com/ravirps/aegis.git /tmp/aegis-test
cd /tmp/aegis-test
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # add your keys
python scripts/smoke_test.py
streamlit run streamlit_app.py
```

## Rules Reminder

- Must use Microsoft AI stack ✓
- No secrets in GitHub ✓ (.env gitignored)
- Disclose AI tools used in README ✓
- Original work built during hackathon period
