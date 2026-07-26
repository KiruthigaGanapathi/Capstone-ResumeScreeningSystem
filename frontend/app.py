"""
Streamlit Frontend Application
User interface for Resume Screening System
"""
import streamlit as st
import requests
from pathlib import Path
import json
from datetime import datetime

# API Configuration
API_BASE_URL = "http://localhost:8000/api"

# Page Configuration
st.set_page_config(
    page_title="AI Resume Screening System",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
    }
    .success-box {
        background-color: #d4edda;
        border: 1px solid #c3e6cb;
        padding: 1rem;
        border-radius: 0.5rem;
        color: #155724;
    }
    .warning-box {
        background-color: #fff3cd;
        border: 1px solid #ffeaa7;
        padding: 1rem;
        border-radius: 0.5rem;
        color: #856404;
    }
    .danger-box {
        background-color: #f8d7da;
        border: 1px solid #f5c6cb;
        padding: 1rem;
        border-radius: 0.5rem;
        color: #721c24;
    }
    </style>
""", unsafe_allow_html=True)


def check_api_health():
    """Check if the API is running"""
    try:
        response = requests.get(f"{API_BASE_URL}/health", timeout=5)
        return response.status_code == 200
    except:
        return False


def upload_file(file, file_type):
    """Upload file to API"""
    try:
        files = {"file": (file.name, file, file.type)}
        data = {"file_type": file_type}
        response = requests.post(
            f"{API_BASE_URL}/upload",
            files=files,
            params=data,
            timeout=30
        )
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        st.error(f"Upload failed: {str(e)}")
        return None


def analyze_resume(jd_id, resume_id):
    """Send analysis request to API"""
    try:
        payload = {
            "job_description_id": jd_id,
            "resume_id": resume_id
        }
        response = requests.post(
            f"{API_BASE_URL}/analyze",
            json=payload,
            timeout=120
        )
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        st.error(f"Analysis failed: {str(e)}")
        return None


def display_results(results):
    """Display analysis results"""
    st.markdown("---")
    st.markdown("## 📊 Analysis Results")
    
    # Match Score
    score = results["match_score"]
    recommendation = results["recommendation"]
    
    # Color based on recommendation
    if recommendation == "Selected":
        color = "green"
        box_class = "success-box"
    elif recommendation == "Consider":
        color = "orange"
        box_class = "warning-box"
    else:
        color = "red"
        box_class = "danger-box"
    
    # Display score and recommendation
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Match Score", f"{score:.1f}%")
    
    with col2:
        st.metric("Recommendation", recommendation)
    
    with col3:
        st.metric("Matching Skills", len(results["matching_skills"]))
    
    # Candidate Summary
    st.markdown("### 📝 Candidate Summary")
    st.markdown(f'<div class="{box_class}">{results["candidate_summary"]}</div>', 
                unsafe_allow_html=True)
    
    # Skills Breakdown
    st.markdown("### 🎯 Skills Analysis")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("**✅ Matching Skills**")
        if results["matching_skills"]:
            for skill in results["matching_skills"]:
                st.markdown(f"- {skill}")
        else:
            st.info("No matching skills found")
    
    with col2:
        st.markdown("**❌ Missing Skills**")
        if results["missing_skills"]:
            for skill in results["missing_skills"]:
                st.markdown(f"- {skill}")
        else:
            st.success("All required skills present!")
    
    with col3:
        st.markdown("**➕ Additional Skills**")
        if results["additional_skills"]:
            for skill in results["additional_skills"]:
                st.markdown(f"- {skill}")
        else:
            st.info("No additional skills found")
    
    # Justification (if available)
    if results.get("justification"):
        st.markdown("### 💡 Recommendation Justification")
        st.info(results["justification"])
    
    # Download results
    st.markdown("### 📥 Export Results")
    results_json = json.dumps(results, indent=2, default=str)
    st.download_button(
        label="Download as JSON",
        data=results_json,
        file_name=f"analysis_{results['analysis_id']}.json",
        mime="application/json"
    )


def main():
    """Main application function"""
    
    # Header
    st.markdown('<h1 class="main-header">📄 AI-Powered Resume Screening System</h1>', 
                unsafe_allow_html=True)
    
    # Check API health
    if not check_api_health():
        st.error("⚠️ Backend API is not running. Please start the FastAPI server.")
        st.code("cd backend\nuvicorn app:app --reload", language="bash")
        return
    
    st.success("✅ Connected to backend API")
    
    # Sidebar
    with st.sidebar:
        st.header("About")
        st.info(
            "This AI-powered system automatically screens resumes against job descriptions "
            "using local LLMs via Ollama. It extracts skills, matches requirements, "
            "and provides intelligent recommendations."
        )
        
        st.header("How It Works")
        st.markdown("""
        1. **Upload** job description and resume
        2. **Extract** skills using AI
        3. **Match** candidate skills with requirements
        4. **Score** and generate recommendation
        5. **Review** detailed analysis
        """)
        
        st.header("Requirements")
        st.markdown("""
        - ✅ Ollama running locally
        - ✅ Backend API active
        - 📄 Job Description (PDF/DOCX/TXT)
        - 📋 Resume (PDF/DOCX)
        """)
    
    # Main content
    st.markdown("## 📤 Upload Documents")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### Job Description")
        jd_file = st.file_uploader(
            "Upload Job Description",
            type=["pdf", "docx", "txt"],
            key="jd_upload",
            help="Upload the job description document"
        )
        
        if jd_file:
            st.success(f"✅ {jd_file.name}")
    
    with col2:
        st.markdown("### Resume")
        resume_file = st.file_uploader(
            "Upload Candidate Resume",
            type=["pdf", "docx"],
            key="resume_upload",
            help="Upload the candidate's resume"
        )
        
        if resume_file:
            st.success(f"✅ {resume_file.name}")
    
    # Analysis button
    st.markdown("---")
    
    if st.button("🔍 Analyze Resume", type="primary", use_container_width=True):
        if not jd_file or not resume_file:
            st.warning("⚠️ Please upload both job description and resume")
            return
        
        with st.spinner("Processing documents..."):
            # Upload JD
            st.info("📤 Uploading job description...")
            jd_response = upload_file(jd_file, "job_description")
            
            if not jd_response:
                return
            
            # Upload Resume
            st.info("📤 Uploading resume...")
            resume_response = upload_file(resume_file, "resume")
            
            if not resume_response:
                return
            
            # Analyze
            st.info("🤖 Analyzing with AI... This may take a minute.")
            results = analyze_resume(
                jd_response["file_id"],
                resume_response["file_id"]
            )
            
            if results:
                st.success("✅ Analysis complete!")
                display_results(results)
    
    # Footer
    st.markdown("---")
    st.markdown(
        '<p style="text-align: center; color: gray;">AI Resume Screening System v1.0 | '
        'Powered by Ollama & Streamlit</p>',
        unsafe_allow_html=True
    )


if __name__ == "__main__":
    main()
