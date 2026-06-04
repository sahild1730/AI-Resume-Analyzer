# 🏗️ System Architecture

## 📊 High-Level Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                         USER                                │
│                    (Web Browser)                            │
└────────────────────────┬────────────────────────────────────┘
                         │
                         │ HTTP Requests
                         │
        ┌────────────────┴─────────────────┐
        │                                   │
        ▼                                   ▼
┌──────────────────┐              ┌──────────────────┐
│     FRONTEND     │              │     BACKEND      │
│   React + Vite   │◄────────────►│  Flask API       │
│  Port: 5173      │   CORS       │  Port: 5000      │
└──────────────────┘              └──────────────────┘
        │                                   │
        │                                   │
        │                                   ▼
        │                         ┌──────────────────┐
        │                         │   PDF Parser     │
        │                         │   (pdfplumber)   │
        │                         └──────────────────┘
        │                                   │
        │                                   ▼
        │                         ┌──────────────────┐
        │                         │  Analysis Engine │
        │                         │   (Python NLP)   │
        │                         └──────────────────┘
        │                                   │
        │◄──────────────────────────────────┘
        │          JSON Response
        │
        ▼
┌──────────────────┐
│   UI Display     │
│  Scores, Cards   │
│   Suggestions    │
└──────────────────┘
```

## 🔄 Request Flow

### 1. Upload Phase
```
User selects PDF
    ↓
File validation (frontend)
    ↓
FormData creation
    ↓
POST request to /analyze
    ↓
Backend receives file
```

### 2. Processing Phase
```
Save PDF temporarily
    ↓
Extract text (pdfplumber)
    ↓
Parse contact info (regex)
    ↓
Extract skills (keyword matching)
    ↓
Parse experience (pattern matching)
    ↓
Extract education (regex patterns)
    ↓
Calculate scores (algorithms)
    ↓
Generate suggestions (rules engine)
    ↓
Delete temporary file
```

### 3. Response Phase
```
Package data as JSON
    ↓
Send to frontend
    ↓
Update React state
    ↓
Render results UI
    ↓
Display to user
```

## 🎯 Component Architecture

### Frontend Components

```
App.jsx (Main Component)
│
├── Header Section
│   ├── Title
│   └── Description
│
├── Upload Section
│   ├── File Input
│   ├── Upload Box
│   └── Analyze Button
│
├── Error Display
│   └── Error Box (conditional)
│
└── Results Section (conditional)
    ├── Scores Grid
    │   ├── Overall Score Card
    │   └── ATS Score Card
    │
    ├── Info Grid
    │   ├── Contact Card
    │   ├── Skills Card
    │   ├── Experience Card
    │   └── Education Card
    │
    └── Suggestions Card
```

### Backend Modules

```
app.py
│
├── Configuration
│   ├── Flask setup
│   ├── CORS config
│   └── Upload folder
│
├── Utility Functions
│   ├── allowed_file()
│   ├── extract_text_from_pdf()
│   ├── extract_email()
│   ├── extract_phone()
│   ├── extract_skills()
│   ├── extract_experience()
│   ├── extract_education()
│   ├── calculate_ats_score()
│   └── generate_suggestions()
│
├── Analysis Function
│   └── analyze_resume()
│
└── API Routes
    ├── GET /
    └── POST /analyze
```

## 🔐 Security Architecture

```
User Input
    ↓
┌─────────────────────┐
│  File Validation    │ → Only PDF allowed
└─────────────────────┘
    ↓
┌─────────────────────┐
│  Size Check         │ → 10MB limit
└─────────────────────┘
    ↓
┌─────────────────────┐
│  Temp Storage       │ → uploads/ folder
└─────────────────────┘
    ↓
Processing
    ↓
┌─────────────────────┐
│  Auto Cleanup       │ → File deleted
└─────────────────────┘
    ↓
No permanent storage
```

## 📦 Data Flow

### Request Data
```javascript
FormData {
  file: PDF_FILE
}
```

### Response Data
```javascript
{
  success: boolean,
  analysis: {
    overall_score: number,      // 0-100
    ats_score: number,          // 0-100
    contact: {
      email: string | null,
      phone: string | null
    },
    skills: string[],           // Array of skills
    skills_count: number,
    experience: Array<{
      title: string,
      duration: string
    }>,
    experience_count: number,
    education: Array<{
      degree: string,
      field: string
    }>,
    suggestions: string[]       // Array of suggestions
  }
}
```

## 🎨 UI State Management

### React State Variables
```javascript
const [file, setFile] = useState(null);          // Selected PDF file
const [loading, setLoading] = useState(false);   // Analysis in progress
const [analysis, setAnalysis] = useState(null);  // Analysis results
const [error, setError] = useState(null);        // Error message
```

### State Transitions
```
Initial State
    ↓
User selects file → file = PDF, error = null
    ↓
User clicks analyze → loading = true
    ↓
Success → loading = false, analysis = data
    ↓
Error → loading = false, error = message
```

## 🔌 API Architecture

### Endpoints

**GET /**
```
Purpose: Health check and API info
Response: JSON with API details
```

**POST /analyze**
```
Purpose: Analyze resume PDF
Request: multipart/form-data with file
Response: JSON with analysis results
Errors:
  - 400: No file / Invalid file
  - 500: Processing error
```

### CORS Configuration
```python
CORS(app)  # Allows requests from frontend (localhost:5173)
```

## 🧠 Analysis Engine Architecture

### Parsing Pipeline
```
Raw Text Input
    ↓
┌─────────────────────┐
│  Email Extractor    │ → Regex pattern matching
└─────────────────────┘
    ↓
┌─────────────────────┐
│  Phone Extractor    │ → Regex pattern matching
└─────────────────────┘
    ↓
┌─────────────────────┐
│  Skills Matcher     │ → Keyword dictionary lookup
└─────────────────────┘
    ↓
┌─────────────────────┐
│  Experience Parser  │ → Pattern matching + context
└─────────────────────┘
    ↓
┌─────────────────────┐
│  Education Parser   │ → Regex degree patterns
└─────────────────────┘
    ↓
Structured Data Output
```

### Scoring Pipeline
```
Extracted Data
    ↓
┌─────────────────────┐
│  ATS Score Calc     │ → Presence checks
└─────────────────────┘
    ↓
┌─────────────────────┐
│  Overall Score Calc │ → Weighted formula
└─────────────────────┘
    ↓
┌─────────────────────┐
│  Suggestion Engine  │ → Rule-based system
└─────────────────────┘
    ↓
Complete Analysis
```

## 🎛️ Configuration Architecture

### Frontend Config (vite.config.js)
```javascript
{
  plugins: [react()],
  server: {
    port: 5173,
    open: true
  }
}
```

### Backend Config (app.py)
```python
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'pdf'}
DEBUG = True
PORT = 5000
```

## 📊 Performance Architecture

### Frontend Performance
```
Vite Dev Server
    ↓
Hot Module Replacement (HMR)
    ↓
Fast refresh on changes
    ↓
Optimized build output
```

### Backend Performance
```
Flask Development Server
    ↓
Single-threaded (sufficient for demo)
    ↓
Async-ready architecture
    ↓
Can scale with Gunicorn/uWSGI
```

## 🔄 Error Handling Architecture

### Frontend Error Handling
```
Try-Catch Block
    ↓
Network Error → "Server connection failed"
    ↓
API Error → Display error from backend
    ↓
Validation Error → "Please select PDF"
    ↓
All errors → Display in error box
```

### Backend Error Handling
```
Try-Catch Block
    ↓
No file → 400 error
    ↓
Wrong file type → 400 error
    ↓
Text extraction fails → 400 error
    ↓
Processing error → 500 error
    ↓
All errors → JSON response with error field
```

## 🗂️ File System Architecture

```
Project Root
│
├── backend/
│   ├── app.py               (Main application)
│   ├── requirements.txt     (Dependencies)
│   ├── test_api.py          (Testing)
│   └── uploads/             (Temporary storage)
│       └── resume_*.pdf     (Auto-deleted)
│
├── frontend/
│   ├── node_modules/        (npm packages)
│   ├── src/
│   │   ├── App.jsx          (Logic)
│   │   ├── App.css          (Styles)
│   │   ├── main.jsx         (Entry)
│   │   └── index.css        (Global)
│   ├── index.html           (Template)
│   ├── vite.config.js       (Config)
│   └── package.json         (Dependencies)
│
└── docs/
    ├── README.md
    ├── START.md
    ├── PROJECT_OVERVIEW.md
    ├── FEATURES.md
    ├── SUMMARY.md
    └── ARCHITECTURE.md
```

## 🚀 Deployment Architecture (Future)

### Development (Current)
```
Frontend: localhost:5173 (Vite dev server)
Backend: localhost:5000 (Flask dev server)
```

### Production (Future)
```
Frontend: Static hosting (Netlify/Vercel)
    ↓
CDN for assets
    ↓
HTTPS enabled

Backend: WSGI server (Gunicorn)
    ↓
Reverse proxy (Nginx)
    ↓
HTTPS enabled
    ↓
Load balancing (optional)
```

## 📈 Scalability Architecture

### Current Limitations
- Single-threaded Flask
- In-memory processing
- No caching
- No database

### Scale-Ready Features
- Stateless API design
- RESTful architecture
- Modular code structure
- Clean separation of concerns

### Future Scaling Options
```
Load Balancer
    ↓
┌─────────┬─────────┬─────────┐
│ Server 1│ Server 2│ Server 3│
└─────────┴─────────┴─────────┘
    ↓
Redis Cache (for results)
    ↓
Database (for history)
    ↓
S3 (for PDF storage)
```

---

**Architecture designed for clarity, maintainability, and future growth** 🏗️
