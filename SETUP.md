# SETUP GUIDE - AI-Powered Resume Screening System

## Prerequisites

### 1. Install Python 3.9+
Download from: https://www.python.org/downloads/
Verify installation:
```powershell
python --version
```

## Installation Steps

### Step 1: Navigate to Project Directory
```powershell
cd "d:\AI Training\Capstone"
```

### Step 2: Install Dependencies
```powershell
python -m pip install -r requirements.txt
```

This will install:
- FastAPI & Uvicorn (Backend)
- Streamlit (Frontend)
- Document processing libraries (PyPDF2, python-docx)
- AI libraries (transformers, torch, sentence-transformers)
- Other utilities

**Note**: This may take 5-10 minutes as PyTorch is a large package (~120MB).

### Step 3: Configure the Application (Optional)
Edit `config/config.py` to:
- Change the Hugging Face model (default: `google/flan-t5-base`)
- Adjust scoring thresholds
- Modify file upload limits

Available models:
```python
# Fast & lightweight (~120MB)
HF_MODEL = "google/flan-t5-small"

# Balanced - Default (~250MB)
HF_MODEL = "google/flan-t5-base"

# Better quality (~780MB)
HF_MODEL = "google/flan-t5-large"

# Alternative (~350MB)
HF_MODEL = "facebook/opt-350m"
```

## Running the Application

### Method 1: Using Startup Scripts (Recommended)

#### Terminal 1 - Start Backend:
```powershell
.\start_backend.ps1
```

**First Run**: The AI model will automatically download (~250MB for flan-t5-base). This happens once.

**Expected output:**
```
Loading model: google/flan-t5-base...
Downloading model files...
Model loaded successfully on cpu!
Uvicorn running on http://0.0.0.0:8000
```

Backend will be available at: http://localhost:8000
API Docs: http://localhost:8000/docs

#### Terminal 2 - Start Frontend:
```powershell
.\start_frontend.ps1
```
Frontend will be available at: http://localhost:8501

### Method 2: Manual Start

#### Terminal 1 - Backend:
```powershell
.\venv\Scripts\Activate.ps1
cd backend
python -m uvicorn app:app --reload --host 0.0.0.0 --port 8000
```

#### Terminal 2 - Frontend:
```powershell
.\venv\Scripts\Activate.ps1
cd frontend
streamlit run app.py --server.port 8501
```

## Using the Application

1. **Open the frontend** in your browser: http://localhost:8501

2. **Upload documents**:
   - Job Description (PDF, DOCX, or TXT)
   - Candidate Resume (PDF or DOCX)

3. **Click "Analyze Resume"**

4. **View results**:
   - Candidate Summary
   - Match Score
   - Matching Skills
   - Missing Skills
   - Additional Skills
   - Recommendation (Selected/Consider/Not Selected)

5. **Download results** as JSON

## Testing with Sample Files

Sample files are provided in `data/samples/`:
- `job_description_sample.txt` - Python Backend Developer JD
- `resume_sample.txt` - Sample candidate resume

Use these to test the system before uploading your own documents.

## Troubleshooting

### Issue: Model download is slow or blocked
**Solution**: 
The model downloads from Hugging Face servers. If blocked by corporate firewall:
1. Download on a different network (home/mobile hotspot)
2. Once downloaded, the model is cached locally at:
   - Windows: `C:\Users\<username>\.cache\huggingface\`
3. Copy the cached model folder to your work machine if needed

### Issue: "Out of memory" error
**Solution**:
Switch to a smaller model in `config/config.py`:
```python
HF_MODEL = "google/flan-t5-small"  # Only 120MB
```

### Issue: Backend startup is slow
**Solution**:
- First run: Model is downloading (~250MB), be patient
- Subsequent runs: Model loads from cache in 10-30 seconds
- CPU mode is normal, GPU would be faster but not required

### Issue: Import errors after installation
**Solution**:
```powershell
# Reinstall dependencies
python -m pip install -r requirements.txt --upgrade
```
```

### Issue: Backend API not running
**Solution**:
```powershell
# Check if anything is using port 8000
netstat -ano | findstr :8000

# Kill the process if needed
taskkill /PID <process_id> /F

# Restart backend
.\start_backend.ps1
```

### Issue: Module not found errors
**Solution**:
```powershell
# Make sure virtual environment is activated
.\venv\Scripts\Activate.ps1

# Reinstall requirements
pip install -r requirements.txt
```

### Issue: Slow AI processing
**Reasons**:
- First run downloads the embedding model (~80MB)
- AI inference takes 30-60 seconds on CPU
- Larger documents take longer to process

**Solution**:
- Use smaller documents for testing
- Be patient on first run
- Consider using a smaller model (gemma:2b)

### Issue: PDF parsing errors
**Solution**:
- Ensure PDF is not encrypted or password-protected
- Try converting to DOCX or TXT
- Use PDFs with selectable text (not scanned images)

## API Endpoints

### Upload Document
```
POST http://localhost:8000/api/upload
Form Data:
  - file: [file]
  - file_type: "job_description" or "resume"
```

### Analyze Resume
```
POST http://localhost:8000/api/analyze
JSON Body:
{
  "job_description_id": "uuid",
  "resume_id": "uuid"
}
```

### Get Results
```
GET http://localhost:8000/api/results/{analysis_id}
```

### Check Health
```
GET http://localhost:8000/api/health
```

## Project Structure

```
Capstone/
├── backend/           # FastAPI backend
│   ├── app.py        # Main application
│   ├── routes/       # API endpoints
│   └── models/       # Data models
├── frontend/         # Streamlit frontend
│   └── app.py        # UI application
├── modules/          # Core functionality
│   ├── document_parser.py
│   ├── ai_service.py
│   ├── skill_extractor.py
│   ├── skill_matcher.py
│   ├── scoring_engine.py
│   └── recommender.py
├── config/           # Configuration
├── data/
│   ├── uploads/      # Uploaded files
│   └── samples/      # Sample files
└── requirements.txt  # Dependencies
```

## Development Tips

### Testing Modules Individually
```powershell
# Test document parser
python modules/document_parser.py "path/to/file.pdf"

# Test AI service
python modules/ai_service.py

# Test skill extractor
python modules/skill_extractor.py
```

### Viewing API Documentation
Visit: http://localhost:8000/docs
- Interactive API documentation
- Test endpoints directly
- View request/response schemas

### Debugging
- Check backend logs in the terminal
- Check browser console for frontend errors
- Review uploaded files in `data/uploads/`

## Next Steps

1. **Test with sample files** in `data/samples/`
2. **Upload your own documents**
3. **Experiment with different models** in `config/config.py`
4. **Adjust scoring thresholds** for your use case
5. **Extend functionality** with new features

## Support

For issues or questions:
1. Check the troubleshooting section
2. Review API documentation at /docs
3. Check Ollama status
4. Verify all dependencies are installed

## Future Enhancements

- [ ] Batch processing of multiple resumes
- [ ] Candidate ranking and comparison
- [ ] Experience years matching
- [ ] Interview question generation
- [ ] Export to PDF reports
- [ ] Database integration
- [ ] User authentication

---

**Version**: 1.0.0
**Last Updated**: 2024
