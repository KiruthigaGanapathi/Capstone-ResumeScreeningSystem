# AI-Powered Resume Screening and Candidate Shortlisting System

## Overview
An AI-powered system that automatically compares candidate resumes against job descriptions, identifies matching and missing skills, calculates compatibility scores, and provides hiring recommendations.

## Features
- 📄 Upload Job Descriptions (PDF/DOCX/TXT)
- 📋 Upload Candidate Resumes (PDF/DOCX)
- 🤖 AI-based skill extraction using local LLMs (Ollama)
- 🎯 Intelligent skill matching and gap analysis
- 📊 Automated scoring and recommendations
- 🌐 Web-based interface using Streamlit

## Technology Stack
- **Frontend**: Streamlit
- **Backend**: FastAPI
- **AI Models**: Hugging Face Transformers (FLAN-T5, OPT, etc.)
- **Embedding Models**: sentence-transformers
- **Document Processing**: PyPDF2, python-docx
- **Language**: Python 3.9+

## Project Structure
```
Capstone/
├── backend/
│   ├── app.py              # FastAPI application
│   ├── routes/             # API endpoints
│   └── models/             # Data models
├── frontend/
│   └── app.py              # Streamlit application
├── modules/
│   ├── document_parser.py  # PDF/DOCX text extraction
│   ├── ai_service.py       # Ollama integration
│   ├── skill_extractor.py  # AI skill extraction
│   ├── skill_matcher.py    # Skill matching logic
│   ├── scoring_engine.py   # Score calculation
│   └── recommender.py      # Recommendation logic
├── config/
│   └── config.py           # Configuration settings
├── data/
│   ├── uploads/            # Uploaded documents
│   └── samples/            # Sample JDs and resumes
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## Prerequisites
- Python 3.9 or higher
- 8GB+ RAM recommended
- Internet connection (first run only, to download AI model)

## Installation

### 1. Install Dependencies
```bash
cd "d:\AI Training\Capstone"
python -m pip install -r requirements.txt
```

### 2. First Run (Model Download)
The AI model (~250MB) will download automatically on first backend startup.
This happens once and is cached locally.

### 3. Configure (Optional)
Edit `config/config.py` to change the AI model or settings.

## Usage

### Start Backend (FastAPI)
```bash
cd backend
uvicorn app:app --reload --port 8000
```

### Start Frontend (Streamlit)
```bash
cd frontend
streamlit run app.py
```

### Access Application
Open your browser to: http://localhost:8501

## API Endpoints

### Upload Documents
```
POST /api/upload
Content-Type: multipart/form-data
Files: job_description, resume
```

### Analyze Resume
```
POST /api/analyze
Body: {job_id: string, resume_id: string}
```

### Get Results
```
GET /api/results/{analysis_id}
```

## Scoring Logic
- **Match Score** = (Matching Skills / Total Required Skills) × 100
- **80-100%**: Selected
- **60-79%**: Consider
- **Below 60%**: Not Selected

## Example Output
```json
{
  "candidate_summary": "Strong backend development experience...",
  "matching_skills": ["Python", "FastAPI", "SQL"],
  "missing_skills": ["Docker", "AWS"],
  "additional_skills": ["Git", "Linux"],
  "match_score": 60,
  "recommendation": "Consider"
}
```

## Development Notes

### Ollama Models Recommended
1. **phi3**: Best balance of size and performance
2. **qwen2.5:3b**: Excellent language understanding
3. **gemma:2b**: Lightweight, fast inference

### Embedding Models
- `all-MiniLM-L6-v2`: Lightweight, fast
- `BAAI/bge-small-en-v1.5`: Better accuracy

## Future Enhancements
- [ ] Multi-resume batch processing
- [ ] Candidate ranking dashboard
- [ ] Experience matching (years)
- [ ] Interview question generation
- [ ] ATS system integration
- [ ] Analytics dashboard

## License
MIT License - Academic Project

## Authors
AI Academy & Learning and Development Team

## Contact
For questions or support, please contact the project team.
