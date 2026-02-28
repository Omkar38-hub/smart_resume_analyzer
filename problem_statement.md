# Problem Statement: Smart Resume Analyzer

## Overview
Build a multi-agent system that analyzes resumes against job descriptions and provides actionable improvement suggestions.

## Problem
Job seekers often struggle to optimize their resumes for specific positions. They miss critical keywords, fail to highlight relevant skills, and don't align their experience with job requirements.

## Solution
A Smart Resume Analyzer multi-agent system that:
1. **Parses resumes** - Extracts text and identifies technical keywords
2. **Analyzes job descriptions** - Identifies required skills and qualifications
3. **Calculates match score** - Compares resume keywords against job requirements
4. **Suggests improvements** - Searches for trending industry skills to add
5. **Generates report** - Creates a comprehensive markdown analysis report

## Architecture

```
Root Agent (Orchestrator)
    ├── resume_parser (extracts keywords from resume)
    ├── job_matcher (compares and calculates match score)
    └── keyword_optimizer (searches trending skills via google_search)
```

## Input
- Resume file path (PDF or text)
- Job description file path (text)

## Output
- Match score percentage
- Matched keywords
- Missing keywords
- Improvement suggestions
- Markdown report file

## Technical Stack
- Framework: Google ADK
- Model: gemini-2.5-flash
- Tools: google_search (built-in) + 4 custom tools
