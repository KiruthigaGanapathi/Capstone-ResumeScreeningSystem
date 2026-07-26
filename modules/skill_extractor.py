"""
Skill Extractor Module
Extracts skills, certifications, and qualifications from text using AI
"""
import json
from typing import Dict, List, Set
from modules.ai_service import get_ollama_service
from config.config import SKILL_EXTRACTION_PROMPT


class SkillExtractor:
    """Extract skills and qualifications from documents"""
    
    def __init__(self):
        self.ai_service = get_ollama_service()
    
    def extract_skills(self, text: str) -> Dict[str, List[str]]:
        """
        Extract skills from text using AI
        
        Args:
            text: Document text to analyze
            
        Returns:
            Dictionary with categorized skills:
            - technical_skills
            - soft_skills
            - certifications
            - education
            - experience_years
        """
        # Prepare prompt
        prompt = SKILL_EXTRACTION_PROMPT.format(text=text[:4000])  # Limit text length
        
        # Add instruction for JSON output
        prompt += "\n\nReturn ONLY a valid JSON object with no additional text."
        
        try:
            # Generate with low temperature for consistency
            response = self.ai_service.generate(
                prompt=prompt,
                temperature=0.3
            )
            
            # Extract JSON from response
            extracted_data = self.ai_service.extract_json_from_response(response)
            
            if extracted_data:
                return self._normalize_extracted_data(extracted_data)
            else:
                # Fallback to rule-based extraction if AI fails
                print("AI extraction failed, using fallback method")
                return self._fallback_extraction(text)
        
        except Exception as e:
            print(f"Error in AI extraction: {e}")
            return self._fallback_extraction(text)
    
    def _normalize_extracted_data(self, data: Dict) -> Dict[str, List[str]]:
        """Normalize extracted data to standard format"""
        normalized = {
            "technical_skills": [],
            "soft_skills": [],
            "certifications": [],
            "education": [],
            "experience_years": None
        }
        
        # Handle various possible response formats
        for key in normalized.keys():
            # Try different key variations
            variations = [
                key,
                key.replace("_", " ").title(),
                key.replace("_", "").lower(),
                key.split("_")[0]  # e.g., "technical" from "technical_skills"
            ]
            
            for variation in variations:
                if variation in data:
                    value = data[variation]
                    if isinstance(value, list):
                        normalized[key] = [str(v).strip() for v in value if v]
                    elif isinstance(value, str):
                        normalized[key] = [v.strip() for v in value.split(',') if v.strip()]
                    break
        
        # Handle experience years specially
        if "experience" in data or "years" in data or "experience_years" in data:
            for key in ["experience", "years", "experience_years", "Years of Experience"]:
                if key in data:
                    try:
                        normalized["experience_years"] = str(data[key])
                    except:
                        pass
                    break
        
        return normalized
    
    def _fallback_extraction(self, text: str) -> Dict[str, List[str]]:
        """
        Rule-based fallback extraction when AI fails
        Uses keyword matching for common skills
        """
        text_lower = text.lower()
        
        # Common technical skills
        tech_keywords = {
            'python', 'java', 'javascript', 'typescript', 'c++', 'c#', 'ruby', 'go', 'rust',
            'react', 'angular', 'vue', 'node.js', 'django', 'flask', 'fastapi', 'spring',
            'sql', 'mysql', 'postgresql', 'mongodb', 'redis', 'elasticsearch',
            'aws', 'azure', 'gcp', 'docker', 'kubernetes', 'jenkins', 'git',
            'machine learning', 'deep learning', 'nlp', 'computer vision',
            'tensorflow', 'pytorch', 'scikit-learn', 'pandas', 'numpy',
            'html', 'css', 'sass', 'webpack', 'babel'
        }
        
        # Common soft skills
        soft_keywords = {
            'leadership', 'communication', 'teamwork', 'problem solving',
            'analytical', 'creative', 'adaptable', 'organized', 'detail-oriented'
        }
        
        # Find matching skills
        technical_skills = [skill for skill in tech_keywords if skill in text_lower]
        soft_skills = [skill for skill in soft_keywords if skill in text_lower]
        
        return {
            "technical_skills": technical_skills,
            "soft_skills": soft_skills,
            "certifications": [],
            "education": [],
            "experience_years": None
        }
    
    def extract_all_skills_flat(self, text: str) -> List[str]:
        """
        Extract all skills as a flat list
        
        Args:
            text: Document text
            
        Returns:
            List of all extracted skills
        """
        skills_dict = self.extract_skills(text)
        
        all_skills = []
        all_skills.extend(skills_dict.get("technical_skills", []))
        all_skills.extend(skills_dict.get("soft_skills", []))
        all_skills.extend(skills_dict.get("certifications", []))
        
        return list(set(all_skills))  # Remove duplicates


def extract_skills_from_text(text: str) -> Dict[str, List[str]]:
    """
    Convenience function to extract skills from text
    
    Args:
        text: Document text
        
    Returns:
        Dictionary with categorized skills
    """
    extractor = SkillExtractor()
    return extractor.extract_skills(text)


def get_technical_skills(text: str) -> List[str]:
    """
    Extract only technical skills
    
    Args:
        text: Document text
        
    Returns:
        List of technical skills
    """
    extractor = SkillExtractor()
    skills = extractor.extract_skills(text)
    return skills.get("technical_skills", [])


if __name__ == "__main__":
    # Test the extractor
    sample_text = """
    Senior Software Engineer with 5 years of experience in Python, FastAPI, and React.
    Proficient in AWS, Docker, and Kubernetes. Strong communication and leadership skills.
    Certified AWS Solutions Architect. Bachelor's degree in Computer Science.
    """
    
    print("Testing Skill Extractor...\n")
    extractor = SkillExtractor()
    skills = extractor.extract_skills(sample_text)
    
    print(json.dumps(skills, indent=2))
