# Agentic Travel Planner (Flask + LangChain + Gemini)

A fully **agentic**, end-to-end travel planning demo using Flask, LangChain, and Google Gemini.
It can:
- parse a free-form travel prompt (e.g., "Plan a 3-day trip to Manali under ₹15,000 with adventure sports and good cafes nearby"),
- call multiple specialized agents (intent/budget, flights, hotels, activities),
- fetch data from external APIs (pluggable; includes mocks if no key is set),
- "book" flights/hotels/activities (mock or real depending on your provider),
- generate a day-by-day itinerary,
- and email the itinerary via SMTP (e.g., Gmail).

## Quickstart

1) **Python setup**
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

2) **Environment variables**  
Copy `.env.sample` to `.env` and fill values:
- `GEMINI_API_KEY` (from Google AI Studio)
- `SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASS` (use App Passwords for Gmail)
- Optional: provider keys like `FLIGHT_API_KEY`, `HOTEL_API_KEY`, `ACTIVITIES_API_KEY`

3) **Run app**
```bash
flask --app app run --debug
```
Open http://127.0.0.1:5000

## Notes

- By default, services fall back to **mock data** if provider keys are missing.
- Booking endpoints are **sandboxed**; they simulate confirmations for demos.
- Replace service functions with your actual provider API calls (Amadeus, Skyscanner, RapidAPI, SerpAPI, etc.).

## Architecture

- `agents/`     : LangChain-powered specialized agents
- `services/`   : API client wrappers (flights, hotels, activities, booking, email)
- `orchestrator/`: The multi-agent planner that coordinates tasks end-to-end
- `templates/`  : Flask Jinja templates
- `static/`     : Front-end assets
- `data/`       : Local cache / mock JSON

## Security

Do **not** commit `.env` with real secrets. Use app passwords for Gmail SMTP,
and secure your Gemini key as per Google guidelines.