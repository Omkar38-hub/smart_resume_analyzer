"""Resume Parser Sub-Agent."""
from google.adk.agents import Agent
from ..tools.pdf_extractor import extract_pdf_text
from ..tools.keyword_extractor import extract_keywords


resume_parser_agent = Agent(
    name="resume_parser",
    model="gemini-2.5-flash",
    description="Parses resumes and extracts keywords. Call this FIRST with resume file path.",
    instruction="""You are a Resume Parser. When given a file path:
1. Use extract_pdf_text to read the file
2. Use extract_keywords on the extracted text
3. Return the keywords found.""",
    tools=[extract_pdf_text, extract_keywords],
    output_key="resume_keywords"
)
