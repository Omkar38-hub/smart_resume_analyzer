"""
Smart Resume Analyzer - Root Agent

A multi-agent system using Google ADK that analyzes resumes against 
job descriptions and provides actionable improvement suggestions.
"""

from google.adk.agents import Agent
from .tools.report_generator import generate_markdown_report
from .sub_agents.resume_parser import resume_parser_agent
from .sub_agents.job_matcher import job_matcher_agent
from .sub_agents.keyword_optimizer import keyword_optimizer_agent


root_agent = Agent(
    name="smart_resume_analyzer",
    model="gemini-2.5-flash",
    description="Orchestrates resume analysis using specialized sub-agents.",
    instruction="""You are the Smart Resume Analyzer orchestrator.

When user provides resume and job description file paths:

STEP 1: Transfer to resume_parser - give it the resume file path to extract keywords
STEP 2: Transfer to job_matcher - give it the job description file path AND the resume keywords from step 1
STEP 3: Transfer to keyword_optimizer - ask it to search for trending skills for this role
STEP 4: ALWAYS call generate_markdown_report tool to save the final report - this is REQUIRED

You MUST complete all 4 steps. Never stop before generating the report.""",
    tools=[generate_markdown_report],
    sub_agents=[resume_parser_agent, job_matcher_agent, keyword_optimizer_agent]
)
