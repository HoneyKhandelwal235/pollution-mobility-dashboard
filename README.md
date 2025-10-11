# Enviro‑Traffic Dashboard

A full‑stack project that visualizes Bengaluru's air quality and traffic congestion. The backend is a Django REST API; the frontend is a Flask app serving modern UI pages that fetch data from the Django API.

## Folder Structure
```
backend/                 # Django project (DRF API)
  enviro_traffic/        # Django settings and entry points
  traffic_api/           # App exposing /api endpoints
frontend/                # Flask app serving HTML/CSS/JS
  templates/             # home.html, dashboard.html
  static/                # CSS/JS assets
```

## Prerequisites
- Python 3.11+
- Pip (or pipenv/poetry)

## Backend (Django + DRF)
1. Open a terminal in `backend/`.
2. Create and activate a virtual environment (optional but recommended).
3. Install requirements:
```bash
pip install -r requirements.txt
```
4. Apply migrations and run the server:
```bash
python manage.py migrate
python manage.py runserver
```
The API will be live at `http://127.0.0.1:8000/`.

### API Endpoints
- `GET /api/pollution/` → Latest pollution readings (fields include `timestamp`, `city`, `value` as AQI)
- `GET /api/traffic/` → Latest traffic readings (fields include `timestamp`, `location_name`, `jam_factor`)

## Frontend (Flask)
1. Open another terminal in `frontend/`.
2. Install Flask:
```bash
pip install flask
```
3. Run the Flask app:
```bash
python app.py
```
The UI will be available at `http://127.0.0.1:5000/`.

## Features
- Modern, responsive UI using the Inter font and a clean dark theme.
- Dashboard with:
  - KPI cards (Average AQI, Peak Congestion, Locations count)
  - Single chart area with tabs to toggle between Pollution and Traffic
  - Interactive Leaflet map with markers colored by `jam_factor` and AQI overlays
- Home page with quick metrics and overview map.

## Configuration
- Frontend expects the backend at `http://127.0.0.1:8000/api`. If your backend runs elsewhere, update `API_BASE` in `frontend/static/home.js` and `frontend/static/dashboard.js`.
- Hardcoded coordinates for common Bengaluru areas are defined in JS; extend as needed.

## Notes
- Ensure CORS is permitted if accessing from a different host/port. In development on localhost, DRF typically serves without CORS issues; if needed, add `django-cors-headers`.
- Sample models are in `backend/traffic_api/models.py`. 