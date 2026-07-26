# USAGE GUIDE - Resume Screening System

## Quick Start

### 1. Start the Application

**Terminal 1 - Backend:**
```powershell
.\start_backend.ps1
```
Wait for: "Application startup complete"

**Terminal 2 - Frontend:**
```powershell
.\start_frontend.ps1
```
Browser will open automatically at: http://localhost:8501

### 2. Upload Documents

1. Click "Browse files" under **Job Description**
2. Select a JD file (PDF, DOCX, or TXT)
3. Click "Browse files" under **Resume**
4. Select a resume file (PDF or DOCX)

### 3. Analyze

Click the **"🔍 Analyze Resume"** button

The system will:
- Upload both documents
- Extract text from files
- Use AI to identify skills
- Match candidate skills with requirements
- Calculate match score
- Generate recommendation

### 4. Review Results

The results show:
- **Match Score**: Percentage of requirements met
- **Recommendation**: Selected / Consider / Not Selected
- **Candidate Summary**: AI-generated overview
- **Matching Skills**: Skills that match requirements
- **Missing Skills**: Required skills not found
- **Additional Skills**: Extra skills the candidate has

### 5. Export Results

Click **"Download as JSON"** to save the analysis results

## Understanding the Results

### Match Score Interpretation

| Score Range | Recommendation | Meaning |
|------------|----------------|---------|
| 80-100% | **Selected** | Strong match, candidate meets most requirements |
| 60-79% | **Consider** | Good match, some gaps but worth interviewing |
| 0-59% | **Not Selected** | Weak match, missing critical skills |

### Example Output

```json
{
  "analysis_id": "abc-123",
  "match_score": 75.0,
  "recommendation": "Consider",
  "candidate_summary": "The candidate demonstrates strong proficiency in Python, FastAPI, and SQL. However, lacks experience in AWS and Docker, which are mandatory requirements.",
  "matching_skills": ["Python", "FastAPI", "SQL", "Git"],
  "missing_skills": ["AWS", "Docker"],
  "additional_skills": ["Linux", "Redis", "MongoDB"]
}
```

## Use Cases

### Use Case 1: Initial Screening

**Goal**: Quickly filter hundreds of resumes

**Process**:
1. Upload standard JD once
2. Upload each resume
3. Analyze
4. Keep only "Selected" and "Consider" candidates

**Time Saved**: 5-10 minutes per resume → 30 seconds per resume

### Use Case 2: Skill Gap Analysis

**Goal**: Identify what training a candidate needs

**Process**:
1. Analyze resume against JD
2. Review "Missing Skills" section
3. Create training plan for those skills

**Benefit**: Clear roadmap for candidate development

### Use Case 3: Multiple Candidates Comparison

**Goal**: Compare several candidates for one position

**Process**:
1. Upload JD once
2. Analyze multiple resumes
3. Compare match scores
4. Review skill breakdowns

**Benefit**: Objective comparison metrics

### Use Case 4: Job Description Optimization

**Goal**: Improve JD to attract right candidates

**Process**:
1. Test JD with known good resumes
2. If scores are too low, JD might be too demanding
3. Adjust requirements
4. Re-test

**Benefit**: Balanced, realistic job requirements

## Advanced Features

### Using Different AI Models

Edit `config/config.py`:

```python
# Lightweight and fast
OLLAMA_MODEL = "gemma:2b"

# Balanced (recommended)
OLLAMA_MODEL = "phi3"

# Better language understanding
OLLAMA_MODEL = "qwen2.5:3b"
```

Restart backend after changing.

### Adjusting Scoring Thresholds

Edit `config/config.py`:

```python
# Default thresholds
SCORE_SELECTED = 80    # 80% match → Selected
SCORE_CONSIDER = 60    # 60% match → Consider

# More lenient (consider more candidates)
SCORE_SELECTED = 75
SCORE_CONSIDER = 50

# More strict (only top candidates)
SCORE_SELECTED = 90
SCORE_CONSIDER = 75
```

### Customizing Prompts

Edit the AI prompts in `config/config.py`:

- `SKILL_EXTRACTION_PROMPT`: How skills are extracted
- `SUMMARY_GENERATION_PROMPT`: How summaries are written
- `RECOMMENDATION_PROMPT`: How recommendations are made

## API Usage

### Python Example

```python
import requests

# Upload JD
with open("job_description.pdf", "rb") as f:
    response = requests.post(
        "http://localhost:8000/api/upload",
        files={"file": f},
        params={"file_type": "job_description"}
    )
    jd_id = response.json()["file_id"]

# Upload Resume
with open("resume.pdf", "rb") as f:
    response = requests.post(
        "http://localhost:8000/api/upload",
        files={"file": f},
        params={"file_type": "resume"}
    )
    resume_id = response.json()["file_id"]

# Analyze
response = requests.post(
    "http://localhost:8000/api/analyze",
    json={
        "job_description_id": jd_id,
        "resume_id": resume_id
    }
)
results = response.json()

print(f"Match Score: {results['match_score']}%")
print(f"Recommendation: {results['recommendation']}")
```

### cURL Example

```bash
# Upload JD
curl -X POST "http://localhost:8000/api/upload" \
  -F "file=@job_description.pdf" \
  -F "file_type=job_description"

# Upload Resume
curl -X POST "http://localhost:8000/api/upload" \
  -F "file=@resume.pdf" \
  -F "file_type=resume"

# Analyze
curl -X POST "http://localhost:8000/api/analyze" \
  -H "Content-Type: application/json" \
  -d '{"job_description_id":"JD_ID","resume_id":"RESUME_ID"}'
```

## Best Practices

### For Best Results

1. **Use Clear JDs**: Well-structured JDs with clear skill lists
2. **Standard Resume Formats**: Avoid heavily formatted or image-based PDFs
3. **Consistent Skill Names**: Use standard terms (e.g., "JavaScript" not "JS")
4. **Comprehensive JDs**: Include all required skills explicitly
5. **Quality PDFs**: Use PDFs with selectable text, not scanned images

### What to Include in Job Descriptions

✅ **Good:**
- Clear section titles (Required Skills, Responsibilities)
- Bulleted lists of skills
- Specific technologies and tools
- Years of experience required
- Educational requirements

❌ **Avoid:**
- Vague requirements ("strong technical background")
- Marketing fluff
- Excessive formatting
- Images instead of text

### What Makes a Good Resume for Analysis

✅ **Good:**
- Clear skills section
- Specific technologies listed
- Project descriptions with tech stack
- Certifications and education
- Years of experience

❌ **Avoid:**
- Overly designed layouts
- Skills only in graphics/charts
- Vague descriptions
- Scanned images

## Troubleshooting Common Issues

### Low Match Scores for Good Candidates

**Possible Causes:**
- Different terminology (e.g., "ML" vs "Machine Learning")
- Skills described in paragraphs vs lists
- JD too broad or vague

**Solutions:**
- Use semantic matching (enabled by default)
- Review and standardize skill names
- Adjust thresholds in config

### Slow Processing

**Normal Processing Time:**
- First run: 60-90 seconds (downloads embedding model)
- Subsequent runs: 30-60 seconds

**If Slower:**
- Check CPU usage
- Try smaller model (gemma:2b)
- Reduce document size
- Ensure no other AI tasks running

### Inaccurate Skill Extraction

**Causes:**
- Poorly formatted documents
- Skills embedded in paragraphs
- Unusual terminology

**Solutions:**
- Restructure documents with clear sections
- Use bullet points for skills
- Review config prompts

### Connection Errors

**Backend Not Running:**
```
Error: Failed to connect to backend
Solution: Start backend with .\start_backend.ps1
```

**Ollama Not Running:**
```
Error: Failed to connect to Ollama
Solution: Check if Ollama service is running
```

## Tips and Tricks

### Batch Processing

Process multiple resumes quickly:
1. Keep browser tab open
2. Upload new resume for each candidate
3. Keep same JD
4. Download all results as JSON
5. Compare in spreadsheet

### Skill Synonym Handling

The system uses semantic matching to handle:
- "ML" ↔ "Machine Learning"
- "JS" ↔ "JavaScript"
- "DB" ↔ "Database"
- "AWS" ↔ "Amazon Web Services"

### Testing the System

Use provided samples:
```powershell
# Samples in data/samples/
- job_description_sample.txt
- resume_sample.txt
```

Expected result: ~65% match, "Consider" recommendation

## Getting Help

1. **Check SETUP.md** for installation issues
2. **Review API docs** at http://localhost:8000/docs
3. **Check logs** in terminal windows
4. **Test with samples** to verify system works

## Performance Metrics

Typical processing times (on modern CPU):

| Stage | Time |
|-------|------|
| File upload | < 1 second |
| Text extraction | 1-2 seconds |
| Skill extraction | 20-30 seconds |
| Skill matching | 2-3 seconds |
| Summary generation | 10-20 seconds |
| **Total** | **30-60 seconds** |

First run adds 30-60 seconds for model download.

---

**Happy Screening! 🎯**
