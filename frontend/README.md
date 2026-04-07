# Flask Calo Frontend

## Overview
Static HTML frontend for Flask Calo AI application.

## Local Development
Open `calo_web.html` directly in browser or use live server.

## Deployment on Vercel
1. Push this folder to GitHub repository
2. Go to Vercel.com dashboard
3. Click "New Project"
4. Import your GitHub repository
5. Vercel will auto-detect static site
6. Deploy

## Configuration
The frontend is configured to call the production backend at:
`https://flask-calo-backend.onrender.com`

For local testing, change the API_BASE_URL in calo_web.html to:
`http://127.0.0.1:5000`

## Files
- `calo_web.html` - Main application interface
- `vercel.json` - Vercel deployment configuration
