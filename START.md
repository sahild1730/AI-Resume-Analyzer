# 🚀 Quick Start Guide

## First Time Setup

### Step 1: Install Backend Dependencies
Open Command Prompt or PowerShell in the `backend` folder and run:
```bash
cd backend
pip install -r requirements.txt
```

### Step 2: Install Frontend Dependencies
Open a new terminal in the `frontend` folder and run:
```bash
cd frontend
npm install
```

## Running the Application

### Terminal 1 - Start Backend
```bash
cd backend
python app.py
```
**Backend will run on:** http://localhost:5000

### Terminal 2 - Start Frontend
```bash
cd frontend
npm run dev
```
**Frontend will open automatically at:** http://localhost:5173

## Testing

1. Open http://localhost:5173 in your browser
2. Click the upload box and select a PDF resume
3. Click "Analyze Resume" button
4. View your results!

## Troubleshooting

**Python command not found?**
- Try `python3 app.py` instead of `python app.py`
- Or `py app.py` on Windows

**npm command not found?**
- Install Node.js from https://nodejs.org/

**Port 5000 already in use?**
- Change the port in `backend/app.py` (line: `app.run(debug=True, port=5000)`)
- Update the API URL in `frontend/src/App.jsx` (line: `fetch('http://localhost:5000/analyze'`)

**Backend dependencies taking too long?**
- This is normal for first install (especially spacy)
- Wait for the installation to complete

## What's Included

✅ Complete backend API with resume analysis logic
✅ Modern React frontend with beautiful UI
✅ PDF text extraction and parsing
✅ Skills, experience, and education detection
✅ ATS compatibility scoring
✅ Personalized improvement suggestions
✅ Responsive design for all screen sizes

## Need Help?

Check the main README.md for detailed documentation!
