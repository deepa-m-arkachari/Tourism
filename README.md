# Multi-Agent Tourism System (Tourism AI Agent) — v2

This is an improved, fully working Python project for the multi-agent tourism system assignment.
It includes:
- Parent Agent (TourismAgent) as orchestrator
- WeatherAgent using Open-Meteo (current weather + nearest precipitation probability)
- PlacesAgent using Nominatim (geocoding) + Overpass (tourism/historic/park/museum)
- CLI interface (`main.py`) and a minimal Flask web demo (`app.py`)
- Simple test script (`run_examples.py`) that demonstrates calls without a web server

**Important:** These scripts perform live HTTP calls to public APIs. Respect rate limits.

## Quick start
1. Create & activate a virtualenv
2. `pip install -r requirements.txt`
3. `python run_examples.py`  # runs sample queries
4. `python main.py`          # interactive CLI
5. `python app.py`           # optional: runs a tiny Flask demo on http://localhost:5000/

## Files
- `agents.py` — core agents and API helpers
- `utils.py` — improved intent detection & place extraction
- `main.py` — interactive CLI
- `app.py`  — minimal Flask web demo (optional)
- `run_examples.py` — scripted examples to validate functionality
- `requirements.txt` — dependencies
- `.env.example` — env file example
- `Inkle_Assignment_AI_Intern.pdf` — your uploaded assignment (copied here)
- `README.md` — this file

## Notes
- No API keys required for Nominatim / Overpass / Open-Meteo.
- If you hit rate limits, wait or add caching.
- The project aims to be robust but keep network error-handling in mind for production.
