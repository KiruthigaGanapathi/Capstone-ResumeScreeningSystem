"""
Skill Matcher Module
Matches skills between job descriptions and resumes
"""
import os
import ssl
from typing import List, Dict, Set, Tuple
from config.config import EMBEDDING_MODEL

# Disable SSL verification for corporate proxies
os.environ['CURL_CA_BUNDLE'] = ''
os.environ['REQUESTS_CA_BUNDLE'] = ''
ssl._create_default_https_context = ssl._create_unverified_context

# Try to import sentence_transformers, but make it optional
try:
    from sentence_transformers import SentenceTransformer
    import numpy as np
    SENTENCE_TRANSFORMERS_AVAILABLE = True
except ImportError as e:
    print(f"Warning: sentence-transformers not available: {e}")
    print("Skill matching will use exact matching only")
    SENTENCE_TRANSFORMERS_AVAILABLE = False
    SentenceTransformer = None
    np = None


class SkillMatcher:
    """Match skills between job requirements and candidate resume"""
    
    def __init__(self, embedding_model: str = EMBEDDING_MODEL):
        """
        Initialize with embedding model for semantic matching
        
        Args:
            embedding_model: Name of the sentence transformer model
        """
        self.use_embeddings = False
        
        if not SENTENCE_TRANSFORMERS_AVAILABLE:
            print("Info: Using exact skill matching (sentence-transformers not available)")
            return
            
        try:
            self.model = SentenceTransformer(embedding_model)
            self.use_embeddings = True
            print(f"Info: Using semantic skill matching with {embedding_model}")
        except Exception as e:
            print(f"Warning: Could not load embedding model: {e}")
            print("Falling back to exact matching")
            self.use_embeddings = False
    
    def match_skills(self, required_skills: List[str], 
                     candidate_skills: List[str],
                     threshold: float = 0.75) -> Dict[str, List[str]]:
        """
        Match skills between requirements and candidate
        
        Args:
            required_skills: Skills required by the job
            candidate_skills: Skills possessed by the candidate
            threshold: Similarity threshold for semantic matching (0-1)
            
        Returns:
            Dictionary with:
            - matching_skills: Skills that match
            - missing_skills: Required skills not found
            - additional_skills: Extra skills the candidate has
        """
        # Normalize skills
        required_skills = self._normalize_skills(required_skills)
        candidate_skills = self._normalize_skills(candidate_skills)
        
        if self.use_embeddings:
            return self._semantic_match(required_skills, candidate_skills, threshold)
        else:
            return self._exact_match(required_skills, candidate_skills)
    
    def _normalize_skills(self, skills: List[str]) -> List[str]:
        """Normalize skill names (lowercase, trim)"""
        return [skill.lower().strip() for skill in skills if skill.strip()]
    
    def _exact_match(self, required: List[str], candidate: List[str]) -> Dict[str, List[str]]:
        """Perform exact string matching"""
        required_set = set(required)
        candidate_set = set(candidate)
        
        matching = list(required_set.intersection(candidate_set))
        missing = list(required_set - candidate_set)
        additional = list(candidate_set - required_set)
        
        return {
            "matching_skills": matching,
            "missing_skills": missing,
            "additional_skills": additional
        }
    
    def _semantic_match(self, required: List[str], candidate: List[str],
                       threshold: float) -> Dict[str, List[str]]:
        """
        Perform semantic matching using embeddings
        Handles similar skills with different names (e.g., 'JavaScript' and 'JS')
        """
        if not required or not candidate:
            return {
                "matching_skills": [],
                "missing_skills": required,
                "additional_skills": candidate
            }
        
        # Generate embeddings
        required_embeddings = self.model.encode(required)
        candidate_embeddings = self.model.encode(candidate)
        
        # Calculate similarity matrix
        similarity_matrix = self._cosine_similarity_matrix(
            required_embeddings, 
            candidate_embeddings
        )
        
        # Find matches
        matching_skills = []
        missing_skills = []
        matched_candidate_indices = set()
        
        for i, req_skill in enumerate(required):
            # Find best match for this required skill
            best_match_idx = np.argmax(similarity_matrix[i])
            best_similarity = similarity_matrix[i][best_match_idx]
            
            if best_similarity >= threshold:
                matching_skills.append(req_skill)
                matched_candidate_indices.add(best_match_idx)
            else:
                missing_skills.append(req_skill)
        
        # Find additional skills (unmatched candidate skills)
        additional_skills = [
            candidate[i] for i in range(len(candidate))
            if i not in matched_candidate_indices
        ]
        
        return {
            "matching_skills": matching_skills,
            "missing_skills": missing_skills,
            "additional_skills": additional_skills
        }
    
    def _cosine_similarity_matrix(self, embeddings1: np.ndarray, 
                                  embeddings2: np.ndarray) -> np.ndarray:
        """Calculate cosine similarity between two sets of embeddings"""
        # Normalize embeddings
        embeddings1_norm = embeddings1 / np.linalg.norm(embeddings1, axis=1, keepdims=True)
        embeddings2_norm = embeddings2 / np.linalg.norm(embeddings2, axis=1, keepdims=True)
        
        # Calculate similarity
        similarity = np.dot(embeddings1_norm, embeddings2_norm.T)
        return similarity
    
    def calculate_match_percentage(self, required_skills: List[str],
                                   candidate_skills: List[str],
                                   threshold: float = 0.75) -> float:
        """
        Calculate match percentage
        
        Args:
            required_skills: Required skills
            candidate_skills: Candidate skills
            threshold: Similarity threshold
            
        Returns:
            Match percentage (0-100)
        """
        if not required_skills:
            return 0.0
        
        match_result = self.match_skills(required_skills, candidate_skills, threshold)
        matching_count = len(match_result["matching_skills"])
        total_required = len(required_skills)
        
        return (matching_count / total_required) * 100.0
    
    def get_detailed_match_info(self, required_skills: List[str],
                               candidate_skills: List[str],
                               threshold: float = 0.75) -> Dict:
        """
        Get detailed matching information
        
        Returns:
            Complete match analysis with counts and percentages
        """
        match_result = self.match_skills(required_skills, candidate_skills, threshold)
        
        total_required = len(required_skills)
        matching_count = len(match_result["matching_skills"])
        missing_count = len(match_result["missing_skills"])
        additional_count = len(match_result["additional_skills"])
        
        match_percentage = (matching_count / total_required * 100.0) if total_required > 0 else 0.0
        
        return {
            **match_result,
            "total_required": total_required,
            "matching_count": matching_count,
            "missing_count": missing_count,
            "additional_count": additional_count,
            "match_percentage": round(match_percentage, 2)
        }


def match_skills_simple(required: List[str], candidate: List[str]) -> Dict[str, List[str]]:
    """
    Convenience function for simple skill matching
    
    Args:
        required: Required skills
        candidate: Candidate skills
        
    Returns:
        Match result dictionary
    """
    matcher = SkillMatcher()
    return matcher.match_skills(required, candidate)


if __name__ == "__main__":
    # Test the matcher
    print("Testing Skill Matcher...\n")
    
    required_skills = ["Python", "FastAPI", "SQL", "Docker", "AWS"]
    candidate_skills = ["Python", "FastAPI", "SQL", "Git", "Linux"]
    
    matcher = SkillMatcher()
    result = matcher.get_detailed_match_info(required_skills, candidate_skills)
    
    print("Required Skills:", required_skills)
    print("Candidate Skills:", candidate_skills)
    print("\nMatch Result:")
    print(f"  Matching: {result['matching_skills']}")
    print(f"  Missing: {result['missing_skills']}")
    print(f"  Additional: {result['additional_skills']}")
    print(f"  Match Percentage: {result['match_percentage']}%")
