# 🎯 AI Resume Analyzer

A full-stack web application that uses AI to analyze resumes and provide actionable feedback. Upload a PDF resume and get instant insights on skills, experience, ATS compatibility, and improvement suggestions.

## ✨ Features

- **📄 PDF Resume Upload** - Easy drag-and-drop or click-to-upload interface
- **🤖 AI-Powered Analysis** - Intelligent text extraction and parsing
- **📊 Scoring System** - Overall score and ATS compatibility rating
- **🛠️ Skills Detection** - Automatically identifies technical skills
- **💼 Experience Parsing** - Extracts work history and job titles
- **🎓 Education Extraction** - Finds degrees and educational background
- **💡 Smart Suggestions** - Personalized recommendations for improvement
- **🎨 Modern UI** - Beautiful, responsive interface with real-time analysis

## 🛠️ Tech Stack

**Frontend:**
- React 18
- Vite
- Modern CSS with gradients and animations

**Backend:**
- Flask (Python web framework)
- pdfplumber (PDF text extraction)
- Flask-CORS (Cross-origin support)

## 📋 Prerequisites

- Node.js (v16 or higher)
- Python (v3.8 or higher)
- pip (Python package manager)

## 🚀 Installation & Setup

### 1. Clone the Repository
```bash
cd AI-Resume-Analyzer
```

### 2. Backend Setup

Navigate to the backend folder:
```bash
cd backend
```

Install Python dependencies:
```bash
pip install -r requirements.txt
```

Start the Flask server:
```bash
python app.py
```

The backend will run on **http://localhost:5000**

### 3. Frontend Setup

Open a new terminal and navigate to the frontend folder:
```bash
cd frontend
```

Install npm dependencies:
```bash
npm install
```

Start the development server:
```bash
npm run dev
```

The frontend will open automatically at **http://localhost:5173**

## 📖 Usage

1. **Open the Application** - Navigate to http://localhost:5173 in your browser
2. **Upload Resume** - Click the upload box and select a PDF resume file
3. **Analyze** - Click the "Analyze Resume" button
4. **View Results** - Review your scores, detected information, and suggestions

## 🎨 Features Breakdown

### Overall Score
- Comprehensive evaluation based on multiple factors
- Weighted calculation considering skills, experience, and education
- Visual score bar with color coding (green, yellow, red)

### ATS Compatibility Score
- Measures how well the resume works with Applicant Tracking Systems
- Checks for proper structure and formatting
- Evaluates presence of key sections

### Skills Detection
- Identifies 50+ technical skills and tools
- Covers programming languages, frameworks, databases, cloud platforms
- Displays skills as visual tags

### Experience Parsing
- Extracts job titles and roles
- Identifies employment duration
- Shows up to 5 most recent positions

### Smart Suggestions
- Personalized improvement recommendations
- Action items for missing sections
- Tips for better ATS performance
- Guidance on using action verbs and metrics

## 📁 Project Structure

```
AI-Resume-Analyzer/
├── backend/
│   ├── app.py              # Flask API with analysis logic
│   ├── requirements.txt    # Python dependencies
│   └── uploads/            # Temporary PDF storage
├── frontend/
│   ├── src/
│   │   ├── App.jsx         # Main React component
│   │   ├── App.css         # Styles
│   │   ├── main.jsx        # React entry point
│   │   └── index.css       # Global styles
│   ├── index.html          # HTML template
│   ├── vite.config.js      # Vite configuration
│   └── package.json        # npm dependencies
└── README.md               # This file
```

## 🔧 API Endpoints

### `GET /`
Returns API information and available endpoints

### `POST /analyze`
Analyzes a resume PDF file

**Request:**
- Method: POST
- Content-Type: multipart/form-data
- Body: file (PDF)

**Response:**
```json
{
  "success": true,
  "analysis": {
    "overall_score": 85,
    "ats_score": 78,
    "contact": {
      "email": "example@email.com",
      "phone": "123-456-7890"
    },
    "skills": ["Python", "React", "AWS"],
    "skills_count": 15,
    "experience": [...],
    "experience_count": 3,
    "education": [...],
    "suggestions": [...]
  }
}
```

## 🎯 Future Enhancements

- [ ] Job description matching and keyword optimization
- [ ] Multi-language support
- [ ] Resume templates and formatting suggestions
- [ ] Export analysis as PDF report
- [ ] User accounts and history tracking
- [ ] Integration with LinkedIn
- [ ] Advanced NLP with spaCy models
- [ ] Cover letter analysis

## 🐛 Troubleshooting

**Backend not starting:**
- Ensure Python 3.8+ is installed: `python --version`
- Install dependencies: `pip install -r requirements.txt`

**Frontend not loading:**
- Ensure Node.js is installed: `node --version`
- Delete `node_modules` and reinstall: `rm -rf node_modules && npm install`

**CORS errors:**
- Make sure backend is running on port 5000
- Check that flask-cors is installed

**PDF not parsing:**
- Ensure the PDF contains selectable text (not just images)
- Try a different PDF file

## 📄 License

This project is open source and available under the MIT License.

## 👨‍💻 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📧 Contact

For questions or feedback, please open an issue on GitHub.

---

Built with ❤️ using React and Flask
