"""
Modules Package
Contains core functionality for resume screening system
"""
from .document_parser import DocumentParser, parse_document
from .ai_service import OllamaService, get_ollama_service, generate_text
from .skill_extractor import SkillExtractor, extract_skills_from_text
from .skill_matcher import SkillMatcher, match_skills_simple
from .scoring_engine import ScoringEngine, calculate_match_score, get_recommendation
from .recommender import CandidateRecommender, generate_candidate_summary

__all__ = [
    'DocumentParser',
    'parse_document',
    'OllamaService',
    'get_ollama_service',
    'generate_text',
    'SkillExtractor',
    'extract_skills_from_text',
    'SkillMatcher',
    'match_skills_simple',
    'ScoringEngine',
    'calculate_match_score',
    'get_recommendation',
    'CandidateRecommender',
    'generate_candidate_summary',
]
