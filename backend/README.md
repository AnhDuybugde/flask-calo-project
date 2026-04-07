# Flask Calo Backend

## Overview
Flask API backend for food calorie estimation.

## Local Development
```bash
pip install -r requirements.txt
python flask_app.py
```

## Deployment on Render.com
1. Push this folder to GitHub repository
2. Go to Render.com dashboard
3. Click "New +" -> "Web Service"
4. Connect your GitHub repository
5. Runtime: Python 3
6. Build Command: `pip install -r requirements.txt`
7. Start Command: `gunicorn flask_app:app`

## API Endpoint
- `POST /api/estimate-calories`
  - Request: `{"food_name": "string", "ingredients": ["string"]}`
  - Response: `{"food": "string", "estimated_calories": "number"}`

## CORS
Enabled for all origins to allow frontend access.
