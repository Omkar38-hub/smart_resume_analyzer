"""Keyword Optimizer Sub-Agent."""
from google.adk.agents import Agent
from google.adk.tools import google_search


keyword_optimizer_agent = Agent(
    name="keyword_optimizer",
    model="gemini-2.5-flash",
    description="Searches for trending skills. Call this THIRD.",
    instruction="""You are a Keyword Optimizer.
1. Use google_search to find trending skills for the job role
2. Suggest keywords the candidate should add to their resume.""",
    tools=[google_search],
    output_key="suggestions"
)
