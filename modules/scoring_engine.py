"""
Scoring Engine Module
Calculates match scores and generates recommendations
"""
from typing import Dict, List, Tuple
from config.config import SCORE_SELECTED, SCORE_CONSIDER, SCORE_NOT_SELECTED


class ScoringEngine:
    """Calculate match scores and generate recommendations"""
    
    def __init__(self, 
                 selected_threshold: int = SCORE_SELECTED,
                 consider_threshold: int = SCORE_CONSIDER):
        """
        Initialize scoring engine
        
        Args:
            selected_threshold: Minimum score for "Selected" (default: 80)
            consider_threshold: Minimum score for "Consider" (default: 60)
        """
        self.selected_threshold = selected_threshold
        self.consider_threshold = consider_threshold
    
    def calculate_score(self, matching_skills: List[str],
                       required_skills: List[str],
                       weights: Dict[str, float] = None) -> float:
        """
        Calculate match score based on skill matching
        
        Args:
            matching_skills: List of matching skills
            required_skills: List of required skills
            weights: Optional weights for different skill categories
            
        Returns:
            Match score (0-100)
        """
        if not required_skills:
            return 0.0
        
        # Basic calculation: percentage of required skills matched
        basic_score = (len(matching_skills) / len(required_skills)) * 100.0
        
        # Apply weights if provided
        if weights:
            # This can be extended for weighted scoring
            pass
        
        return round(basic_score, 2)
    
    def get_recommendation(self, score: float) -> str:
        """
        Get hiring recommendation based on score
        
        Args:
            score: Match score (0-100)
            
        Returns:
            Recommendation: "Selected", "Consider", or "Not Selected"
        """
        if score >= self.selected_threshold:
            return "Selected"
        elif score >= self.consider_threshold:
            return "Consider"
        else:
            return "Not Selected"
    
    def get_recommendation_with_reason(self, score: float,
                                      matching_count: int,
                                      missing_count: int,
                                      total_required: int) -> Dict[str, str]:
        """
        Get recommendation with detailed reasoning
        
        Args:
            score: Match score
            matching_count: Number of matching skills
            missing_count: Number of missing skills
            total_required: Total required skills
            
        Returns:
            Dictionary with recommendation and reason
        """
        recommendation = self.get_recommendation(score)
        
        if recommendation == "Selected":
            reason = (f"Candidate meets {matching_count}/{total_required} required skills "
                     f"({score:.0f}%). Strong match for the position.")
        elif recommendation == "Consider":
            reason = (f"Candidate meets {matching_count}/{total_required} required skills "
                     f"({score:.0f}%). Missing {missing_count} key skill(s). "
                     f"May require additional evaluation or training.")
        else:
            reason = (f"Candidate meets only {matching_count}/{total_required} required skills "
                     f"({score:.0f}%). Missing {missing_count} critical skill(s). "
                     f"Not recommended for this position.")
        
        return {
            "recommendation": recommendation,
            "reason": reason,
            "score": score
        }
    
    def calculate_comprehensive_score(self, match_data: Dict) -> Dict:
        """
        Calculate comprehensive score from match data
        
        Args:
            match_data: Dictionary with matching_skills, missing_skills, etc.
            
        Returns:
            Complete scoring analysis
        """
        matching_skills = match_data.get("matching_skills", [])
        missing_skills = match_data.get("missing_skills", [])
        additional_skills = match_data.get("additional_skills", [])
        
        # Get total required from the sum of matching and missing
        total_required = len(matching_skills) + len(missing_skills)
        
        if total_required == 0:
            return {
                "score": 0.0,
                "recommendation": "Not Selected",
                "reason": "No skills data available"
            }
        
        # Calculate base score
        score = self.calculate_score(matching_skills, 
                                     matching_skills + missing_skills)
        
        # Get recommendation with reason
        result = self.get_recommendation_with_reason(
            score,
            len(matching_skills),
            len(missing_skills),
            total_required
        )
        
        # Add additional context
        result["matching_count"] = len(matching_skills)
        result["missing_count"] = len(missing_skills)
        result["additional_count"] = len(additional_skills)
        result["total_required"] = total_required
        
        return result
    
    def compare_candidates(self, candidates_data: List[Dict]) -> List[Dict]:
        """
        Compare multiple candidates and rank them
        
        Args:
            candidates_data: List of candidate match data dictionaries
            
        Returns:
            Sorted list of candidates with scores and rankings
        """
        scored_candidates = []
        
        for idx, candidate_data in enumerate(candidates_data):
            score_data = self.calculate_comprehensive_score(candidate_data)
            score_data["candidate_index"] = idx
            scored_candidates.append(score_data)
        
        # Sort by score (descending)
        scored_candidates.sort(key=lambda x: x["score"], reverse=True)
        
        # Add rankings
        for rank, candidate in enumerate(scored_candidates, 1):
            candidate["rank"] = rank
        
        return scored_candidates
    
    def get_score_category(self, score: float) -> Tuple[str, str]:
        """
        Get score category and color for UI display
        
        Args:
            score: Match score
            
        Returns:
            Tuple of (category, color_code)
        """
        if score >= self.selected_threshold:
            return ("Excellent Match", "green")
        elif score >= self.consider_threshold:
            return ("Good Match", "orange")
        elif score >= 40:
            return ("Fair Match", "yellow")
        else:
            return ("Poor Match", "red")


def calculate_match_score(matching_skills: List[str], 
                         required_skills: List[str]) -> float:
    """
    Convenience function to calculate match score
    
    Args:
        matching_skills: Matching skills
        required_skills: Required skills
        
    Returns:
        Match score (0-100)
    """
    engine = ScoringEngine()
    return engine.calculate_score(matching_skills, required_skills)


def get_recommendation(score: float) -> str:
    """
    Convenience function to get recommendation
    
    Args:
        score: Match score
        
    Returns:
        Recommendation string
    """
    engine = ScoringEngine()
    return engine.get_recommendation(score)


if __name__ == "__main__":
    # Test the scoring engine
    print("Testing Scoring Engine...\n")
    
    engine = ScoringEngine()
    
    # Test case 1: Strong match
    test_data_1 = {
        "matching_skills": ["Python", "FastAPI", "SQL", "Docker"],
        "missing_skills": ["AWS"],
        "additional_skills": ["Git", "Linux"]
    }
    
    result_1 = engine.calculate_comprehensive_score(test_data_1)
    print("Test Case 1 - Strong Match:")
    print(f"  Score: {result_1['score']}%")
    print(f"  Recommendation: {result_1['recommendation']}")
    print(f"  Reason: {result_1['reason']}\n")
    
    # Test case 2: Moderate match
    test_data_2 = {
        "matching_skills": ["Python", "SQL"],
        "missing_skills": ["FastAPI", "Docker", "AWS"],
        "additional_skills": ["Django", "PostgreSQL"]
    }
    
    result_2 = engine.calculate_comprehensive_score(test_data_2)
    print("Test Case 2 - Moderate Match:")
    print(f"  Score: {result_2['score']}%")
    print(f"  Recommendation: {result_2['recommendation']}")
    print(f"  Reason: {result_2['reason']}\n")
    
    # Test case 3: Poor match
    test_data_3 = {
        "matching_skills": ["Python"],
        "missing_skills": ["FastAPI", "SQL", "Docker", "AWS"],
        "additional_skills": ["Java", "Spring"]
    }
    
    result_3 = engine.calculate_comprehensive_score(test_data_3)
    print("Test Case 3 - Poor Match:")
    print(f"  Score: {result_3['score']}%")
    print(f"  Recommendation: {result_3['recommendation']}")
    print(f"  Reason: {result_3['reason']}")
