# Kisan Leaf Doctor

A lightweight, non-AI plant leaf disease detector built with FastAPI and OpenCV, deployed on Vercel. Farmers select from 101 crops, upload or capture a leaf photo, and get spot count, lesion size, edge-vs-center location, color breakdown, and natural and scientific treatment guidance.

## Run Locally

```bash
pip install -r requirements.txt
uvicorn app:app --reload
```

Open `http://127.0.0.1:8000`.

## Project Structure

- `app.py` — FastAPI backend and OpenCV leaf/spot analyzer
- `diseases.py` — 101-crop disease and treatment database
- `static/index.html` — Responsive web UI (mobile camera + desktop upload)
- `static/background.jpg` — Background image
- `vercel.json` — Vercel Python Function configuration
