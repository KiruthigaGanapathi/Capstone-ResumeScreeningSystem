# PROJECT OVERVIEW

## AI-Powered Resume Screening and Candidate Shortlisting System

### 📋 Project Summary

A complete, production-ready system that uses local AI (Ollama) to automatically screen resumes against job descriptions, providing intelligent recommendations for hiring decisions.

### 🎯 Key Features

✅ **Document Processing**: PDF, DOCX, TXT support  
✅ **AI-Powered Skill Extraction**: Using local LLMs via Ollama  
✅ **Semantic Skill Matching**: Understands skill synonyms  
✅ **Automated Scoring**: Objective match percentage calculation  
✅ **Intelligent Recommendations**: Selected/Consider/Not Selected  
✅ **Professional UI**: Clean Streamlit interface  
✅ **RESTful API**: FastAPI backend with full documentation  
✅ **Privacy-First**: All processing happens locally  

### 🏗️ Architecture

```
┌─────────────────┐
│   Streamlit UI  │  ← User Interface (Port 8501)
└────────┬────────┘
         │ HTTP
         ↓
┌─────────────────┐
│   FastAPI API   │  ← Backend Service (Port 8000)
└────────┬────────┘
         │
    ┌────┴────┬──────────┬──────────┐
    ↓         ↓          ↓          ↓
┌────────┐ ┌──────┐ ┌────────┐ ┌────────┐
│Document│ │ AI   │ │Skill   │ │Scoring │
│Parser  │ │Service│ │Matcher │ │Engine  │
└────────┘ └───┬──┘ └────────┘ └────────┘
               │
               ↓
         ┌──────────┐
         │  Ollama  │  ← Local LLM (Port 11434)
         └──────────┘
```

### 📁 Project Structure

```
Capstone/
├── README.md              # Project overview
├── SETUP.md               # Installation guide
├── USAGE.md               # Usage instructions
├── requirements.txt       # Python dependencies
├── setup.ps1             # Automated setup script
├── start_backend.ps1     # Backend startup script
├── start_frontend.ps1    # Frontend startup script
│
├── backend/              # FastAPI Backend
│   ├── app.py           # Main application
│   ├── models/          # Pydantic models
│   │   └── schemas.py
│   └── routes/          # API endpoints
│       └── api.py
│
├── frontend/             # Streamlit Frontend
│   └── app.py           # UI application
│
├── modules/              # Core Functionality
│   ├── document_parser.py   # PDF/DOCX/TXT extraction
│   ├── ai_service.py        # Ollama integration
│   ├── skill_extractor.py   # AI skill extraction
│   ├── skill_matcher.py     # Skill matching logic
│   ├── scoring_engine.py    # Score calculation
│   └── recommender.py       # AI recommendations
│
├── config/               # Configuration
│   └── config.py        # Settings and prompts
│
└── data/
    ├── uploads/         # Uploaded documents
    └── samples/         # Sample files for testing
        ├── job_description_sample.txt
        └── resume_sample.txt
```

### 🚀 Quick Start (3 Steps)

```powershell
# 1. Run automated setup
.\setup.ps1

# 2. Start backend (Terminal 1)
.\start_backend.ps1

# 3. Start frontend (Terminal 2)
.\start_frontend.ps1
```

Open browser: http://localhost:8501

### 🔧 Technology Stack

| Component | Technology | Purpose |
|-----------|-----------|---------|
| Frontend | Streamlit | Web UI |
| Backend | FastAPI | REST API |
| AI/LLM | Ollama | Skill extraction & analysis |
| Embeddings | sentence-transformers | Semantic matching |
| Doc Parsing | PyPDF2, python-docx | Text extraction |
| Language | Python 3.9+ | Everything |

### 🤖 Supported AI Models

1. **Phi-3 Mini** (Recommended)
   - Size: ~2.3GB
   - Speed: Medium
   - Quality: Good balance
   - Command: `ollama pull phi3`

2. **Qwen 2.5 3B**
   - Size: ~2.0GB
   - Speed: Fast
   - Quality: Excellent language understanding
   - Command: `ollama pull qwen2.5:3b`

3. **Gemma 2B**
   - Size: ~1.6GB
   - Speed: Very fast
   - Quality: Good for basic tasks
   - Command: `ollama pull gemma:2b`

### 📊 System Workflow

```
1. Upload Documents
   ├── Job Description (PDF/DOCX/TXT)
   └── Candidate Resume (PDF/DOCX)
         ↓
2. Text Extraction
   ├── Extract from PDF
   ├── Extract from DOCX
   └── Clean and normalize
         ↓
3. AI Skill Extraction
   ├── Identify technical skills
   ├── Identify soft skills
   ├── Find certifications
   └── Extract experience
         ↓
4. Skill Matching
   ├── Semantic similarity
   ├── Match required skills
   ├── Identify missing skills
   └── Find additional skills
         ↓
5. Scoring
   ├── Calculate match %
   ├── Apply thresholds
   └── Generate recommendation
         ↓
6. AI Summary
   ├── Generate candidate overview
   └── Provide justification
         ↓
7. Present Results
   └── Display in UI / Return via API
```

### 📈 Scoring Logic

```
Match Score = (Matching Skills / Total Required Skills) × 100

Recommendation:
├── 80-100% → Selected      (Strong match)
├── 60-79%  → Consider      (Good match with gaps)
└── 0-59%   → Not Selected  (Weak match)
```

### 🔌 API Endpoints

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/api/health` | GET | Check system health |
| `/api/upload` | POST | Upload JD or resume |
| `/api/analyze` | POST | Analyze resume |
| `/api/results/{id}` | GET | Get analysis results |
| `/api/files` | GET | List uploaded files |

**API Documentation**: http://localhost:8000/docs

### 🎓 Example Results

**Input:**
- Job requires: Python, FastAPI, SQL, Docker, AWS
- Candidate has: Python, FastAPI, SQL, Git, Linux

**Output:**
```json
{
  "match_score": 60.0,
  "recommendation": "Consider",
  "matching_skills": ["Python", "FastAPI", "SQL"],
  "missing_skills": ["Docker", "AWS"],
  "additional_skills": ["Git", "Linux"],
  "candidate_summary": "Strong backend development experience 
   with Python, FastAPI, and SQL. However, lacks experience in 
   Docker and AWS, which are required for this role."
}
```

### ⚡ Performance

- **Document Upload**: < 1 second
- **Text Extraction**: 1-2 seconds
- **AI Analysis**: 30-60 seconds
- **Total Processing**: ~1 minute per resume

First run adds 30-60s for model download.

### 🔒 Privacy & Security

- ✅ **100% Local**: All AI processing on your machine
- ✅ **No Cloud APIs**: No data sent to external services
- ✅ **No Internet Required**: (except for initial setup)
- ✅ **Your Data Stays Local**: Documents stored only in `data/uploads/`

### 📚 Documentation Files

| File | Purpose |
|------|---------|
| `README.md` | Project overview and quick start |
| `SETUP.md` | Detailed installation instructions |
| `USAGE.md` | How to use the system |
| `PROJECT_OVERVIEW.md` | This file - comprehensive reference |

### 🎯 Use Cases

1. **High-Volume Screening**
   - Process 100+ resumes in hours instead of days
   - Consistent evaluation criteria

2. **Skill Gap Analysis**
   - Identify training needs for candidates
   - Create development plans

3. **Candidate Comparison**
   - Objective metrics for multiple candidates
   - Side-by-side skill analysis

4. **JD Optimization**
   - Test job descriptions with sample resumes
   - Balance requirements

### 🛠️ Customization

All configurable in `config/config.py`:

- **AI Model**: Switch between phi3, qwen2.5, gemma
- **Scoring Thresholds**: Adjust Selected/Consider/Not Selected ranges
- **File Limits**: Change max upload size
- **AI Prompts**: Customize how AI extracts and analyzes
- **Embedding Model**: Change semantic matching model

### 🧪 Testing

**Sample Files Included:**
- `data/samples/job_description_sample.txt`
- `data/samples/resume_sample.txt`

**Expected Result**: 60-65% match, "Consider" recommendation

### 🚨 Troubleshooting Quick Reference

| Issue | Solution |
|-------|----------|
| Ollama not connected | `ollama serve` or restart computer |
| Backend not starting | Check if port 8000 is free |
| Slow processing | Normal for first run; be patient |
| Module errors | Reinstall: `pip install -r requirements.txt` |
| PDF parsing fails | Use text-based PDFs, not scanned images |

### 📊 System Requirements

**Minimum:**
- Python 3.9+
- 8GB RAM
- 5GB free disk space
- CPU: Any modern processor

**Recommended:**
- Python 3.10+
- 16GB RAM
- 10GB free disk space
- CPU: 4+ cores

### 🔄 Development Workflow

```powershell
# Make changes to code
# Test modules individually
python modules/skill_extractor.py

# Restart backend to apply changes
# (FastAPI auto-reloads in dev mode)

# Test via UI or API
```

### 📦 Dependencies Overview

| Package | Version | Purpose |
|---------|---------|---------|
| fastapi | 0.109.0 | Backend framework |
| streamlit | 1.31.0 | Frontend framework |
| ollama | 0.1.6 | LLM integration |
| sentence-transformers | 2.3.1 | Embeddings |
| PyPDF2 | 3.0.1 | PDF parsing |
| python-docx | 1.1.0 | DOCX parsing |

Full list in `requirements.txt`

### 🎨 Future Enhancements

**Potential Features:**
- [ ] Batch processing UI
- [ ] Candidate comparison dashboard
- [ ] Experience years matching
- [ ] Interview question generation
- [ ] Export to PDF reports
- [ ] Database integration (PostgreSQL)
- [ ] User authentication
- [ ] Role-based access control
- [ ] Email notifications
- [ ] ATS integration

### 📞 Support

**For Help:**
1. Check documentation files
2. Review API docs at `/docs`
3. Test with provided samples
4. Check terminal logs for errors

### 🏆 Project Highlights

✨ **Production-Ready**: Complete, working system  
✨ **Well-Documented**: Comprehensive guides  
✨ **Easy Setup**: Automated scripts  
✨ **Privacy-Focused**: Local AI processing  
✨ **Extensible**: Modular architecture  
✨ **Professional**: Clean code and UI  

### 📄 License

MIT License - Free for academic and commercial use

### 👥 Credits

**Developed for**: AI Training for Engineers Capstone Project  
**Prepared by**: AI Academy & Learning and Development Team  
**Tech Stack**: Python, FastAPI, Streamlit, Ollama  

---

**Version**: 1.0.0  
**Last Updated**: 2024  
**Status**: ✅ Production Ready

---

## Quick Command Reference

```powershell
# Setup
.\setup.ps1

# Start Backend
.\start_backend.ps1

# Start Frontend
.\start_frontend.ps1

# Install Dependencies
pip install -r requirements.txt

# Pull AI Model
ollama pull phi3

# Test Module
python modules/document_parser.py "file.pdf"

# Check Ollama
curl http://localhost:11434/api/tags

# View API Docs
# http://localhost:8000/docs
```

---

**🎉 Ready to screen some resumes!**
