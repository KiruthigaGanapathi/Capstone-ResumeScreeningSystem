"""
API Routes for Resume Screening System
"""
import os
import uuid
from pathlib import Path
from typing import Dict
from fastapi import APIRouter, UploadFile, File, HTTPException
from datetime import datetime

from backend.models.schemas import (
    AnalysisRequest, AnalysisResult, UploadResponse, 
    ErrorResponse, HealthCheck
)
from modules import (
    parse_document, extract_skills_from_text,
    SkillMatcher, ScoringEngine, CandidateRecommender,
    get_ollama_service
)
from config.config import UPLOAD_DIR, ALLOWED_EXTENSIONS, MAX_FILE_SIZE

router = APIRouter()

# In-memory storage for uploaded files and analysis results
uploaded_files: Dict[str, Dict] = {}
analysis_results: Dict[str, AnalysisResult] = {}


@router.get("/health", response_model=HealthCheck)
async def health_check():
    """Check API and AI service health"""
    ai_service = get_ollama_service()
    ai_available = getattr(ai_service, 'model_loaded', False)
    
    return HealthCheck(
        status="healthy",  # API is healthy even if AI model isn't loaded
        ollama_connected=ai_available
    )


@router.post("/upload", response_model=UploadResponse)
async def upload_document(
    file: UploadFile = File(...),
    file_type: str = "resume"  # "job_description" or "resume"
):
    """
    Upload a job description or resume
    
    Args:
        file: Document file (PDF/DOCX/TXT)
        file_type: Type of document ("job_description" or "resume")
    """
    # Validate file type
    if file_type not in ["job_description", "resume"]:
        raise HTTPException(status_code=400, detail="Invalid file_type. Must be 'job_description' or 'resume'")
    
    # Check file extension
    file_extension = Path(file.filename).suffix.lower()
    if file_extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid file type. Allowed: {', '.join(ALLOWED_EXTENSIONS)}"
        )
    
    # Read file content
    content = await file.read()
    
    # Check file size
    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=400,
            detail=f"File too large. Max size: {MAX_FILE_SIZE / (1024*1024):.0f}MB"
        )
    
    # Generate unique file ID
    file_id = str(uuid.uuid4())
    
    # Save file
    file_path = UPLOAD_DIR / f"{file_id}{file_extension}"
    with open(file_path, "wb") as f:
        f.write(content)
    
    # Store metadata
    uploaded_files[file_id] = {
        "file_id": file_id,
        "filename": file.filename,
        "file_type": file_type,
        "file_path": str(file_path),
        "upload_time": datetime.now()
    }
    
    return UploadResponse(
        file_id=file_id,
        filename=file.filename,
        file_type=file_type
    )


@router.post("/analyze", response_model=AnalysisResult)
async def analyze_resume(request: AnalysisRequest):
    """
    Analyze a resume against a job description
    
    Args:
        request: Analysis request with job_description_id and resume_id
    """
    # Validate file IDs
    if request.job_description_id not in uploaded_files:
        raise HTTPException(status_code=404, detail="Job description not found")
    
    if request.resume_id not in uploaded_files:
        raise HTTPException(status_code=404, detail="Resume not found")
    
    jd_file = uploaded_files[request.job_description_id]
    resume_file = uploaded_files[request.resume_id]
    
    try:
        # Step 1: Extract text from documents
        jd_text = parse_document(jd_file["file_path"])
        resume_text = parse_document(resume_file["file_path"])
        
        # Step 2: Extract skills
        jd_skills_data = extract_skills_from_text(jd_text)
        resume_skills_data = extract_skills_from_text(resume_text)
        
        # Combine all JD skills as required skills
        required_skills = jd_skills_data.get("technical_skills", [])
        required_skills.extend(jd_skills_data.get("soft_skills", []))
        
        # Combine all resume skills as candidate skills
        candidate_skills = resume_skills_data.get("technical_skills", [])
        candidate_skills.extend(resume_skills_data.get("soft_skills", []))
        
        # Step 3: Match skills
        matcher = SkillMatcher()
        match_data = matcher.get_detailed_match_info(required_skills, candidate_skills)
        
        # Step 4: Calculate score
        scorer = ScoringEngine()
        score_data = scorer.calculate_comprehensive_score(match_data)
        
        # Step 5: Generate summary and recommendation
        recommender = CandidateRecommender()
        analysis = recommender.generate_complete_analysis(match_data)
        
        # Create analysis ID
        analysis_id = str(uuid.uuid4())
        
        # Create result
        result = AnalysisResult(
            analysis_id=analysis_id,
            candidate_summary=analysis["candidate_summary"],
            matching_skills=analysis["matching_skills"],
            missing_skills=analysis["missing_skills"],
            additional_skills=analysis["additional_skills"],
            match_score=analysis["match_score"],
            recommendation=analysis["recommendation"],
            justification=analysis.get("justification")
        )
        
        # Store result
        analysis_results[analysis_id] = result
        
        return result
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")


@router.get("/results/{analysis_id}", response_model=AnalysisResult)
async def get_analysis_result(analysis_id: str):
    """
    Retrieve analysis results by ID
    
    Args:
        analysis_id: Unique analysis ID
    """
    if analysis_id not in analysis_results:
        raise HTTPException(status_code=404, detail="Analysis not found")
    
    return analysis_results[analysis_id]


@router.get("/files")
async def list_uploaded_files():
    """List all uploaded files"""
    return {
        "files": [
            {
                "file_id": file_data["file_id"],
                "filename": file_data["filename"],
                "file_type": file_data["file_type"],
                "upload_time": file_data["upload_time"].isoformat()
            }
            for file_data in uploaded_files.values()
        ]
    }


@router.delete("/files/{file_id}")
async def delete_file(file_id: str):
    """Delete an uploaded file"""
    if file_id not in uploaded_files:
        raise HTTPException(status_code=404, detail="File not found")
    
    file_data = uploaded_files[file_id]
    file_path = Path(file_data["file_path"])
    
    # Delete physical file
    if file_path.exists():
        file_path.unlink()
    
    # Remove from storage
    del uploaded_files[file_id]
    
    return {"message": "File deleted successfully"}
