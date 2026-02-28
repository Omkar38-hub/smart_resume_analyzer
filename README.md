# Smart Resume Analyzer

A multi-agent system built with Google ADK that analyzes resumes against job descriptions and provides actionable improvement suggestions.

## Project Structure

```
smart_resume_analyzer/
├── agent.py                    # Root agent (orchestrator)
├── __init__.py
├── sub_agents/
│   ├── __init__.py
│   ├── resume_parser.py        # Extracts keywords from resume
│   ├── job_matcher.py          # Compares resume vs job requirements
│   └── keyword_optimizer.py    # Searches trending skills (google_search)
├── tools/
│   ├── __init__.py
│   ├── pdf_extractor.py        # extract_pdf_text()
│   ├── keyword_extractor.py    # extract_keywords()
│   ├── match_calculator.py     # calculate_match_score()
│   └── report_generator.py     # generate_markdown_report()
├── .env
├── problem_statement.md
├── README.md
└── requirements.txt
```

## Architecture

```
Root Agent (Orchestrator)
├── resume_parser       → output_key="resume_keywords"
├── job_matcher         → output_key="match_result"  
└── keyword_optimizer   → output_key="suggestions"
```

**Orchestration Pattern:** Sequential - agents run one after another, each building on previous results via `output_key`.

## Flow Diagram

```
┌─────────────────────────────────────────────────────────────────────┐
│                         USER INPUT                                  │
│            (Resume PDF + Job Description)                           │
└─────────────────────────────────────────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────────┐
│                      ROOT AGENT (Orchestrator)                      │
└─────────────────────────────────────────────────────────────────────┘
                                │
            ┌───────────────────┼───────────────────┐
            ▼                   ▼                   ▼
   ┌─────────────────┐ ┌─────────────────┐ ┌─────────────────┐
   │  resume_parser  │ │   job_matcher   │ │keyword_optimizer│
   │                 │ │                 │ │                 │
   │ extract_pdf_text│ │calculate_match_ │ │  google_search  │
   │ extract_keywords│ │     score       │ │   (built-in)    │
   └────────┬────────┘ └────────┬────────┘ └────────┬────────┘
            │                   │                   │
            ▼                   ▼                   ▼
   ┌─────────────────┐ ┌─────────────────┐ ┌─────────────────┐
   │ resume_keywords │ │  match_result   │ │   suggestions   │
   │   (state)       │ │    (state)      │ │    (state)      │
   └─────────────────┘ └─────────────────┘ └─────────────────┘
            │                   │                   │
            └───────────────────┼───────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────────┐
│                  generate_markdown_report()                         │
└─────────────────────────────────────────────────────────────────────┘
                                │
                                ▼
┌─────────────────────────────────────────────────────────────────────┐
│                 resume_analysis_report.md                           │
└─────────────────────────────────────────────────────────────────────┘
```

## Custom Tools (4)

| Tool | Description |
|------|-------------|
| `extract_pdf_text` | Extracts text from PDF/text files |
| `extract_keywords` | Identifies technical skills and keywords |
| `calculate_match_score` | Computes match percentage |
| `generate_markdown_report` | Creates formatted analysis report |

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env  # Add your GOOGLE_API_KEY
```

## Running

From parent directory of `smart_resume_analyzer`:

```bash
adk run smart_resume_analyzer   # CLI mode
adk web                         # Web UI mode (auto-detects agent)
```

## Usage

```
Analyze my resume at /path/to/resume.pdf against job description at /path/to/job.txt
```

## Output

Generates `resume_analysis_report.md` with match score, matched/missing keywords, and improvement suggestions.
