"""Match score calculator tool."""


def calculate_match_score(resume_keywords: str, job_keywords: str) -> str:
    """
    Calculate match score between resume and job description keywords.
    
    Args:
        resume_keywords: Comma-separated keywords from resume.
        job_keywords: Comma-separated keywords from job description.
        
    Returns:
        Match analysis with score and details.
    """
    resume_set = {k.strip().lower() for k in resume_keywords.split(',') if k.strip()}
    job_set = {k.strip().lower() for k in job_keywords.split(',') if k.strip()}
    
    if not job_set:
        return "Cannot calculate: No job keywords provided"
    
    matched = resume_set & job_set
    missing = job_set - resume_set
    score = (len(matched) / len(job_set)) * 100 if job_set else 0
    
    return f"""MATCH SCORE: {score:.1f}%

MATCHED KEYWORDS ({len(matched)}): {', '.join(sorted(matched)) or 'None'}

MISSING KEYWORDS ({len(missing)}): {', '.join(sorted(missing)) or 'None'}"""
