# 🚀 Getting Started with AI Resume Analyzer

## 📋 Prerequisites Check

Before starting, verify you have:

- [ ] **Node.js** installed (v16 or higher)
  ```bash
  node --version
  ```
  
- [ ] **Python** installed (v3.8 or higher)
  ```bash
  python --version
  ```
  
- [ ] **pip** (comes with Python)
  ```bash
  pip --version
  ```

If any are missing, install them first!

## ⚡ Quick Start (5 Minutes)

### Step 1: Open Two Terminals

You'll need TWO separate terminal windows:
- Terminal 1: Backend (Flask)
- Terminal 2: Frontend (React)

### Step 2: Start the Backend

**Terminal 1:**
```bash
cd backend
pip install -r requirements.txt
python app.py
```

You should see:
```
 * Running on http://127.0.0.1:5000
 * Debugger is active!
```

✅ Keep this terminal running!

### Step 3: Start the Frontend

**Terminal 2:**
```bash
cd frontend
npm install
npm run dev
```

You should see:
```
  VITE v5.0.0  ready in 500 ms

  ➜  Local:   http://localhost:5173/
  ➜  press h to show help
```

✅ Your browser should open automatically!

### Step 4: Test It Out

1. The app opens at http://localhost:5173
2. Click the upload box or drag a PDF resume
3. Click "Analyze Resume"
4. View your results!

## 🎯 First-Time Setup (Detailed)

### Backend Setup (5-10 minutes)

1. **Navigate to backend folder:**
   ```bash
   cd c:\Users\Admin\Downloads\AI-Resume-Analyzer\AI-Resume-Analyzer\backend
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
   
   This installs:
   - Flask (web framework)
   - Flask-CORS (API security)
   - pdfplumber (PDF parsing)
   - nltk (NLP toolkit)
   - spacy (advanced NLP)
   - scikit-learn (ML library)
   
   **Note:** This may take 5-10 minutes, especially spacy!

3. **Start the server:**
   ```bash
   python app.py
   ```

4. **Verify it's running:**
   Open http://localhost:5000 in your browser.
   You should see JSON with API info.

### Frontend Setup (2-3 minutes)

1. **Navigate to frontend folder:**
   ```bash
   cd c:\Users\Admin\Downloads\AI-Resume-Analyzer\AI-Resume-Analyzer\frontend
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```
   
   This installs:
   - React 18
   - React-DOM
   - Vite
   - React plugin for Vite
   
   **Note:** This takes 2-3 minutes.

3. **Start the dev server:**
   ```bash
   npm run dev
   ```

4. **Verify it's running:**
   Your browser should open http://localhost:5173 automatically.

## 🔧 What Each Command Does

### Backend Commands

**`pip install -r requirements.txt`**
- Reads the requirements.txt file
- Downloads and installs all Python packages
- Only needs to be run once

**`python app.py`**
- Starts the Flask development server
- Runs on port 5000
- Enables debug mode (shows errors)
- Needs to stay running while you use the app

### Frontend Commands

**`npm install`**
- Reads package.json
- Downloads all npm packages to node_modules/
- Only needs to be run once

**`npm run dev`**
- Starts the Vite development server
- Runs on port 5173
- Enables hot module replacement (auto-refresh)
- Opens browser automatically
- Needs to stay running while you use the app

## 🎨 What You'll See

### 1. Landing Page
```
┌─────────────────────────────────────────┐
│    🎯 AI Resume Analyzer                │
│    Upload your resume and get instant   │
│    AI-powered feedback                  │
│                                         │
│    ┌─────────────────────────────────┐ │
│    │          📄                      │ │
│    │   Click to select PDF resume    │ │
│    │   Maximum file size: 10MB       │ │
│    └─────────────────────────────────┘ │
│                                         │
│    ┌─────────────────────────────────┐ │
│    │      Analyze Resume             │ │
│    └─────────────────────────────────┘ │
└─────────────────────────────────────────┘
```

### 2. After Upload
```
┌─────────────────────────────────────────┐
│    ┌─────────────────────────────────┐ │
│    │   📄 my_resume.pdf              │ │
│    └─────────────────────────────────┘ │
│                                         │
│    ┌─────────────────────────────────┐ │
│    │      Analyze Resume             │ │ ← Click this!
│    └─────────────────────────────────┘ │
└─────────────────────────────────────────┘
```

### 3. Results
```
┌─────────────────────────────────────────┐
│         Analysis Results                │
│                                         │
│  ┌──────────┐      ┌──────────┐       │
│  │ Overall  │      │   ATS    │       │
│  │   85%    │      │   78%    │       │
│  │ ████░░░  │      │ ████░░░  │       │
│  └──────────┘      └──────────┘       │
│                                         │
│  ┌─────────┐  ┌─────────┐            │
│  │ Contact │  │ Skills  │            │
│  │ ✓ Email │  │ Python  │            │
│  │ ✓ Phone │  │ React   │            │
│  └─────────┘  └─────────┘            │
│                                         │
│  💡 Suggestions                        │
│  • Add more quantifiable achievements  │
│  • Use stronger action verbs          │
└─────────────────────────────────────────┘
```

## 🐛 Common Issues & Fixes

### Backend Issues

**"python: command not found"**
```bash
# Try these alternatives:
python3 app.py
py app.py
```

**"No module named 'flask'"**
```bash
# Make sure you ran:
pip install -r requirements.txt

# If still not working, try:
python -m pip install -r requirements.txt
```

**"Port 5000 already in use"**
- Another application is using port 5000
- Close that application, or
- Change port in app.py (last line: `app.run(debug=True, port=5001)`)

### Frontend Issues

**"npm: command not found"**
- Node.js not installed
- Download from: https://nodejs.org/

**"Cannot find module 'react'"**
```bash
# Delete node_modules and reinstall:
rmdir /s /q node_modules
npm install
```

**"CORS error" in browser console**
- Backend not running
- Make sure Flask is running on port 5000
- Check that flask-cors is installed

### Upload Issues

**"Could not extract text from PDF"**
- PDF might be image-based (scanned document)
- PDF might be password-protected
- Try a different PDF with selectable text

**"No file provided"**
- File wasn't selected properly
- Try clicking the upload box again
- Make sure file is PDF format

## ✅ Success Indicators

### Backend Running Successfully
```
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
 * Restarting with stat
 * Debugger is active!
```

### Frontend Running Successfully
```
  VITE v5.0.0  ready in 500 ms

  ➜  Local:   http://localhost:5173/
  ➜  Network: use --host to expose
  ➜  press h to show help
```

### Analysis Working
- Upload completes without error
- "Analyzing..." button shows
- Results display after 1-3 seconds
- Scores, skills, and suggestions visible

## 📚 Next Steps

Once everything is running:

1. ✅ **Test with a sample resume** - Try different PDFs
2. ✅ **Explore the code** - Check out App.jsx and app.py
3. ✅ **Read the docs** - Check README.md and FEATURES.md
4. ✅ **Customize** - Change colors, add features
5. ✅ **Deploy** - Follow deployment guides online

## 🎓 Understanding the Flow

```
User uploads PDF
      ↓
Frontend validates file
      ↓
POST request to http://localhost:5000/analyze
      ↓
Backend receives file
      ↓
PDF text extracted
      ↓
AI analysis runs
      ↓
JSON response sent
      ↓
Frontend displays results
      ↓
User sees scores and suggestions
```

## 🔗 Useful Links

- **Backend URL**: http://localhost:5000
- **Frontend URL**: http://localhost:5173
- **API Docs**: See README.md
- **Code**: See PROJECT_OVERVIEW.md

## 💡 Pro Tips

1. **Keep terminals visible** - Watch for errors in real-time
2. **Use two monitors** - One for code, one for browser
3. **Check browser console** - F12 to see errors
4. **Test multiple PDFs** - See how different formats work
5. **Read the suggestions** - They're tailored to each resume

## 🎉 You're Ready!

If you can:
- [x] Start both servers
- [x] Upload a PDF
- [x] See results display

**Congratulations! Your AI Resume Analyzer is working!** 🚀

---

**Questions? Check the other documentation files or the code comments!**
