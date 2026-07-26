"""
Data Models for Resume Screening API
"""
from pydantic import BaseModel, Field
from typing import List, Optional, Dict
from datetime import datetime


class AnalysisRequest(BaseModel):
    """Request model for resume analysis"""
    job_description_id: str = Field(..., description="ID of uploaded job description")
    resume_id: str = Field(..., description="ID of uploaded resume")


class SkillAnalysis(BaseModel):
    """Model for skill analysis results"""
    matching_skills: List[str] = Field(default_factory=list)
    missing_skills: List[str] = Field(default_factory=list)
    additional_skills: List[str] = Field(default_factory=list)
    match_percentage: float = Field(..., ge=0, le=100)


class AnalysisResult(BaseModel):
    """Complete analysis result"""
    analysis_id: str = Field(..., description="Unique analysis ID")
    candidate_summary: str = Field(..., description="AI-generated summary")
    matching_skills: List[str] = Field(default_factory=list)
    missing_skills: List[str] = Field(default_factory=list)
    additional_skills: List[str] = Field(default_factory=list)
    match_score: float = Field(..., ge=0, le=100, description="Match percentage")
    recommendation: str = Field(..., description="Selected/Consider/Not Selected")
    justification: Optional[str] = Field(None, description="Recommendation justification")
    timestamp: datetime = Field(default_factory=datetime.now)


class UploadResponse(BaseModel):
    """Response for file upload"""
    file_id: str = Field(..., description="Unique file ID")
    filename: str = Field(..., description="Original filename")
    file_type: str = Field(..., description="File type (job_description/resume)")
    upload_time: datetime = Field(default_factory=datetime.now)
    message: str = Field(default="File uploaded successfully")


class ErrorResponse(BaseModel):
    """Error response model"""
    error: str = Field(..., description="Error message")
    detail: Optional[str] = Field(None, description="Detailed error information")


class HealthCheck(BaseModel):
    """Health check response"""
    status: str = Field(default="healthy")
    ollama_connected: bool = Field(..., description="Ollama connection status")
    timestamp: datetime = Field(default_factory=datetime.now)
