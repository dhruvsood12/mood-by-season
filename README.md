# Mood by Season

## Overview

This project investigates whether the emotional character of popular music shifts with the seasons. Using the Spotify Global Charts dataset (2017–2023) and Spotify's Audio Features API, it tracks two key mood proxies — **valence** (musical positiveness) and **energy** — across all 12 months to see if listeners gravitate toward brighter or more intense music at particular times of year.

## Data Sources

- **Kaggle — Spotify Charts**: Historical daily Top 200 chart data from 2017–2023, including track title, artist, region, chart type, and Spotify track URL. ([spotify-charts on Kaggle](https://www.kaggle.com/datasets/dhruvildave/spotify-charts))
- **Kaggle — Spotify Tracks Dataset**: Pre-computed audio features (valence, energy, tempo, danceability) joined to chart entries by track name, used as an offline alternative to the Spotify Audio Features API.

## Setup

### 1. Clone the repo

```bash
git clone <repo-url>
cd mood-by-season
```

### 2. Create a virtual environment and install dependencies

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 3. Add Spotify credentials

Create a `.env` file in the project root (or update the existing one):

```
SPOTIFY_CLIENT_ID=your_client_id_here
SPOTIFY_CLIENT_SECRET=your_client_secret_here
```

Get credentials by creating an app at [developer.spotify.com/dashboard](https://developer.spotify.com/dashboard).

### 4. Add the charts data

Download the Spotify Charts CSV from Kaggle and place it at:

```
data/raw/charts.csv
```

### 5. Run the pipeline

```bash
# Step 1: Fetch audio features and build tracks.csv
venv/bin/python src/fetch_features.py

# Step 2: Compute monthly averages
venv/bin/python src/analyze.py

# Step 3: Generate visualizations
venv/bin/python src/visualize.py
```

Output charts are saved to `visuals/`.

## Project Structure

```
mood-by-season/
├── data/raw/           # Raw data (gitignored)
├── notebooks/          # Exploratory Jupyter notebooks
├── src/
│   ├── fetch_features.py   # Pulls audio features from Spotify API
│   ├── analyze.py          # Computes monthly averages
│   └── visualize.py        # Generates plots
├── visuals/            # Output charts
├── requirements.txt
└── .env                # Spotify credentials (gitignored)
```

## Key Findings

Analysis is based on 224,968 Global Top 200 chart entries from 2017–2023, joined with per-track audio features.

- **December anomaly**: December has the highest average valence (0.51) but the lowest average energy (0.59) — popular music in winter is more emotionally positive but noticeably calmer.
- **Valence dip in winter**: Valence is slightly lower in January and February compared to the rest of the year, suggesting a post-holiday mood shift in listening habits.
- **Energy is stable year-round**: Energy stays in a narrow band (~0.61) across most months, with the only meaningful drop occurring in December.
