"""
Recommender Module
Generates AI-powered candidate summaries and recommendations
"""
from typing import Dict, List
from modules.ai_service import get_ollama_service
from config.config import SUMMARY_GENERATION_PROMPT, RECOMMENDATION_PROMPT


class CandidateRecommender:
    """Generate AI-powered recommendations for candidates"""
    
    def __init__(self):
        self.ai_service = get_ollama_service()
    
    def generate_summary(self, matching_skills: List[str],
                        missing_skills: List[str],
                        additional_skills: List[str],
                        match_score: float) -> str:
        """
        Generate a professional candidate summary using AI
        
        Args:
            matching_skills: Skills that match requirements
            missing_skills: Required skills that are missing
            additional_skills: Extra skills the candidate has
            match_score: Overall match percentage
            
        Returns:
            AI-generated summary text
        """
        # Format skills for prompt
        matching_str = ", ".join(matching_skills) if matching_skills else "None"
        missing_str = ", ".join(missing_skills) if missing_skills else "None"
        additional_str = ", ".join(additional_skills) if additional_skills else "None"
        
        # Create prompt
        prompt = SUMMARY_GENERATION_PROMPT.format(
            matching_skills=matching_str,
            missing_skills=missing_str,
            additional_skills=additional_str,
            match_score=match_score
        )
        
        try:
            summary = self.ai_service.generate(
                prompt=prompt,
                temperature=0.7
            )
            return summary.strip()
        except Exception as e:
            print(f"Error generating summary: {e}")
            return self._fallback_summary(matching_skills, missing_skills, 
                                         additional_skills, match_score)
    
    def _fallback_summary(self, matching_skills: List[str],
                         missing_skills: List[str],
                         additional_skills: List[str],
                         match_score: float) -> str:
        """Generate a rule-based summary if AI fails"""
        summary_parts = []
        
        if match_score >= 80:
            summary_parts.append("The candidate demonstrates strong alignment with the position requirements.")
        elif match_score >= 60:
            summary_parts.append("The candidate shows reasonable alignment with the position requirements.")
        else:
            summary_parts.append("The candidate has limited alignment with the position requirements.")
        
        if matching_skills:
            skills_str = ", ".join(matching_skills[:5])  # Limit to first 5
            summary_parts.append(f"Proficient in {skills_str}.")
        
        if missing_skills:
            if len(missing_skills) <= 2:
                missing_str = " and ".join(missing_skills)
                summary_parts.append(f"However, lacks experience in {missing_str}.")
            else:
                summary_parts.append(f"However, lacks {len(missing_skills)} key required skills.")
        
        if additional_skills:
            summary_parts.append(f"Brings additional expertise in {len(additional_skills)} complementary areas.")
        
        return " ".join(summary_parts)
    
    def generate_recommendation_with_justification(
            self, 
            match_score: float,
            matching_skills: List[str],
            missing_skills: List[str],
            required_skills: List[str]) -> Dict[str, str]:
        """
        Generate detailed recommendation with AI justification
        
        Args:
            match_score: Match percentage
            matching_skills: Matching skills
            missing_skills: Missing skills
            required_skills: All required skills
            
        Returns:
            Dictionary with recommendation and justification
        """
        # Format for prompt
        matching_str = ", ".join(matching_skills) if matching_skills else "None"
        missing_str = ", ".join(missing_skills) if missing_skills else "None"
        required_str = ", ".join(required_skills) if required_skills else "None"
        
        prompt = RECOMMENDATION_PROMPT.format(
            match_score=match_score,
            matching_skills=matching_str,
            missing_skills=missing_str,
            required_skills=required_str
        )
        
        try:
            response = self.ai_service.generate(
                prompt=prompt,
                temperature=0.5
            )
            
            # Parse response for recommendation and justification
            recommendation, justification = self._parse_recommendation_response(
                response, match_score
            )
            
            return {
                "recommendation": recommendation,
                "justification": justification
            }
        except Exception as e:
            print(f"Error generating recommendation: {e}")
            return self._fallback_recommendation(match_score, len(matching_skills), 
                                                len(missing_skills))
    
    def _parse_recommendation_response(self, response: str, 
                                      match_score: float) -> tuple:
        """Parse AI response to extract recommendation and justification"""
        response_lower = response.lower()
        
        # Determine recommendation from response
        if "selected" in response_lower and "not selected" not in response_lower:
            recommendation = "Selected"
        elif "consider" in response_lower:
            recommendation = "Consider"
        else:
            recommendation = "Not Selected"
        
        # Use entire response as justification
        justification = response.strip()
        
        return recommendation, justification
    
    def _fallback_recommendation(self, match_score: float,
                                matching_count: int,
                                missing_count: int) -> Dict[str, str]:
        """Generate rule-based recommendation if AI fails"""
        if match_score >= 80:
            recommendation = "Selected"
            justification = (f"Candidate meets {matching_count} key requirements with a "
                           f"{match_score:.0f}% match score, indicating strong suitability.")
        elif match_score >= 60:
            recommendation = "Consider"
            justification = (f"Candidate meets {matching_count} requirements but is missing "
                           f"{missing_count} skills. Further evaluation recommended.")
        else:
            recommendation = "Not Selected"
            justification = (f"Candidate meets only {match_score:.0f}% of requirements, "
                           f"missing {missing_count} critical skills.")
        
        return {
            "recommendation": recommendation,
            "justification": justification
        }
    
    def generate_complete_analysis(self, match_data: Dict) -> Dict:
        """
        Generate complete analysis with summary and recommendation
        
        Args:
            match_data: Dictionary with match analysis results
            
        Returns:
            Complete analysis dictionary
        """
        matching_skills = match_data.get("matching_skills", [])
        missing_skills = match_data.get("missing_skills", [])
        additional_skills = match_data.get("additional_skills", [])
        match_score = match_data.get("match_percentage", 0.0)
        
        # Generate summary
        summary = self.generate_summary(
            matching_skills,
            missing_skills,
            additional_skills,
            match_score
        )
        
        # Generate recommendation
        required_skills = matching_skills + missing_skills
        recommendation_data = self.generate_recommendation_with_justification(
            match_score,
            matching_skills,
            missing_skills,
            required_skills
        )
        
        return {
            "candidate_summary": summary,
            "recommendation": recommendation_data["recommendation"],
            "justification": recommendation_data["justification"],
            "match_score": match_score,
            "matching_skills": matching_skills,
            "missing_skills": missing_skills,
            "additional_skills": additional_skills
        }


def generate_candidate_summary(match_data: Dict) -> str:
    """
    Convenience function to generate candidate summary
    
    Args:
        match_data: Match analysis data
        
    Returns:
        Summary text
    """
    recommender = CandidateRecommender()
    return recommender.generate_summary(
        match_data.get("matching_skills", []),
        match_data.get("missing_skills", []),
        match_data.get("additional_skills", []),
        match_data.get("match_percentage", 0.0)
    )


if __name__ == "__main__":
    # Test the recommender
    print("Testing Candidate Recommender...\n")
    
    test_data = {
        "matching_skills": ["Python", "FastAPI", "SQL"],
        "missing_skills": ["Docker", "AWS"],
        "additional_skills": ["Git", "Linux"],
        "match_percentage": 60.0
    }
    
    recommender = CandidateRecommender()
    analysis = recommender.generate_complete_analysis(test_data)
    
    print("Candidate Summary:")
    print(analysis["candidate_summary"])
    print(f"\nRecommendation: {analysis['recommendation']}")
    print(f"Justification: {analysis['justification']}")
    print(f"Match Score: {analysis['match_score']}%")
