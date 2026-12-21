# Kisan Leaf Doctor

A lightweight, non-AI plant leaf disease detector built with Streamlit and OpenCV. Farmers select a crop, upload a leaf photo, and get spot count, lesion size, edge-vs-center location, color breakdown, and both natural and scientific treatment guidance.

## Run Locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy

### Streamlit Community Cloud
1. Push this folder to a GitHub repository.
2. Go to [share.streamlit.io](https://share.streamlit.io) and select your repository with main file `app.py`.

### Docker
```bash
docker build -t kisan-leaf-doctor .
docker run -p 8501:8501 kisan-leaf-doctor
```

### Render / Railway / PaaS
Uses `Procfile` and `requirements.txt` automatically.
