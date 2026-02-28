"""Job Matcher Sub-Agent."""
from google.adk.agents import Agent
from ..tools.pdf_extractor import extract_pdf_text
from ..tools.keyword_extractor import extract_keywords
from ..tools.match_calculator import calculate_match_score


job_matcher_agent = Agent(
    name="job_matcher",
    model="gemini-2.5-flash",
    description="Analyzes job descriptions and calculates match score. Call this SECOND.",
    instruction="""You are a Job Matcher. 
1. Use extract_pdf_text to read the job description file
2. Use extract_keywords on the job description
3. Read the resume keywords from session state and use calculate_match_score
4. Return the match analysis.""",
    tools=[extract_pdf_text, extract_keywords, calculate_match_score],
    output_key="match_result"
)
