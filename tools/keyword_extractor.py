"""Keyword extraction tool."""
import re


def extract_keywords(text: str) -> str:
    """
    Extract important technical keywords from text.
    
    Args:
        text: The text content to extract keywords from.
        
    Returns:
        Comma-separated list of extracted keywords.
    """
    tech_patterns = [
        r'\b(python|java|javascript|typescript|c\+\+|c#|ruby|go|rust|swift|kotlin)\b',
        r'\b(react|angular|vue|node\.?js|django|flask|spring|express)\b',
        r'\b(aws|azure|gcp|docker|kubernetes|terraform|jenkins|ci/cd)\b',
        r'\b(sql|mysql|postgresql|mongodb|redis|elasticsearch)\b',
        r'\b(machine learning|deep learning|nlp|ai|data science)\b',
        r'\b(agile|scrum|devops|microservices|rest|api|graphql)\b',
        r'\b(git|linux|unix|bash|html|css)\b',
        r'\b(android|ios|flutter|react native|xcode)\b',
    ]
    
    text_lower = text.lower()
    found = set()
    for pattern in tech_patterns:
        found.update(re.findall(pattern, text_lower, re.IGNORECASE))
    
    return ", ".join(sorted(found)) if found else "No specific keywords found"
