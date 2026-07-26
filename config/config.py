"""
Configuration settings for the Resume Screening System
"""
import os
import ssl
from pathlib import Path

# Disable SSL verification for corporate proxies with self-signed certificates
# This MUST be set before any huggingface/transformers imports
os.environ['CURL_CA_BUNDLE'] = ''
os.environ['REQUESTS_CA_BUNDLE'] = ''
os.environ['HF_HUB_DISABLE_SSL_VERIFY'] = '1'
ssl._create_default_https_context = ssl._create_unverified_context

# Base Directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Hugging Face Model Configuration (Local Inference)
HF_MODEL = "google/flan-t5-base"  # Options: google/flan-t5-base, google/flan-t5-large, facebook/opt-350m

# Detect if CUDA is available
try:
    import torch
    HF_DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
except ImportError:
    HF_DEVICE = "cpu"

HF_MAX_LENGTH = 512
HF_TIMEOUT = 120  # seconds

# Legacy Ollama Configuration (kept for backwards compatibility)
OLLAMA_BASE_URL = "http://localhost:11434"
OLLAMA_MODEL = "phi3"  # Not used anymore
OLLAMA_TIMEOUT = 120  # seconds

# Embedding Model Configuration
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
# Alternative: "BAAI/bge-small-en-v1.5"

# File Upload Configuration
UPLOAD_DIR = BASE_DIR / "data" / "uploads"
SAMPLE_DIR = BASE_DIR / "data" / "samples"
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB
ALLOWED_EXTENSIONS = {".pdf", ".docx", ".txt"}

# Scoring Thresholds
SCORE_SELECTED = 80
SCORE_CONSIDER = 60
SCORE_NOT_SELECTED = 0

# API Configuration
API_HOST = "0.0.0.0"
API_PORT = 8000
API_RELOAD = True

# Streamlit Configuration
STREAMLIT_PORT = 8501
STREAMLIT_THEME = "light"

# Create directories if they don't exist
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
SAMPLE_DIR.mkdir(parents=True, exist_ok=True)

# Prompts for AI
SKILL_EXTRACTION_PROMPT = """
Extract all technical skills, soft skills, certifications, and qualifications from the following text.
Return the results as a structured list.

Text:
{text}

Please extract:
1. Technical Skills (programming languages, frameworks, tools)
2. Soft Skills (communication, leadership, etc.)
3. Certifications
4. Education/Qualifications
5. Years of Experience (if mentioned)

Format your response as JSON with these categories.
"""

SUMMARY_GENERATION_PROMPT = """
Generate a professional candidate summary based on the following information:

Matching Skills: {matching_skills}
Missing Skills: {missing_skills}
Additional Skills: {additional_skills}
Match Score: {match_score}%

Provide a 2-3 sentence summary highlighting:
1. The candidate's strengths
2. Critical missing skills (if any)
3. Overall fit for the role
"""

RECOMMENDATION_PROMPT = """
Based on the match score of {match_score}% and the following skill analysis:

Matching Skills: {matching_skills}
Missing Skills: {missing_skills}
Required Skills: {required_skills}

Provide a final recommendation:
- "Selected" if the candidate meets most requirements (80%+)
- "Consider" if the candidate partially meets requirements (60-79%)
- "Not Selected" if the candidate lacks critical skills (<60%)

Also provide a brief justification.
"""
