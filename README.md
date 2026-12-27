# Job Application Copilot

A team of AI agents that helps one person with their job search. It finds jobs, scores them against your resume, drafts a tailored resume and cover letter, and tracks every application.

**It drafts. You review and submit.** It never applies to anything for you.

I built it with [Claude Code](https://claude.com/claude-code) as a personal project.

## Why I built it

This was my first AI project. I was applying for jobs, so it was the first idea I had: build something I would use myself.

## How it works

```mermaid
flowchart TD
    Ad[You paste a job ad] --> M[Manager: /apply]
    M --> A[Job analyst: score and gaps]
    A --> D{Good enough?}
    D -->|Skip or dealbreaker| Ask[Asks you first]
    D -->|Yes| R[Resume writer]
    D -->|Yes| C[Cover letter writer]
    R --> P[Drafts and PDFs]
    C --> P
    P --> T[Tracker updated]
    T --> You[You review and apply]
```

| Agent | Job |
|---|---|
| **Job finder** | Searches the Adzuna jobs API and skips jobs you've already tracked |
| **Job analyst** | Scores a job out of 100 and quotes the resume line behind each match |
| **Resume writer** | Rewords and reorders your resume for the job |
| **Cover letter writer** | Drafts a letter under 300 words |

## Commands

| Command | What it does |
|---|---|
| `/digest` | Finds new jobs, scores them and shows the top 5 |
| `/analyze` | Scores one job ad you paste in |
| `/apply` | Analyses the job, writes the drafts, makes the PDFs and updates the tracker |
| `/draft` | Writes the drafts for a job you've already analysed |
| `/log` | Updates a job's status |
| `/tracker` | Shows your numbers and which follow-ups are due |
| `/cleanup` | Archives low-scoring jobs, and asks before moving anything |

## Guardrails

- **No invented facts.** Every claim must come from your resume. Anything missing is listed as a gap.
- **You decide.** If a job is a poor fit, it asks before writing anything.
- **Nothing is sent.** It doesn't submit applications or send emails.
- **Private by default.** Your resume, jobs, tracker and API key are kept out of Git.
- **Each agent has one job** and only the tools it needs. The writers can't search the web, for example.

## What went wrong, and what I changed

| Problem | Fix |
|---|---|
| Bullets in the PDFs didn't copy properly into online application forms | Used real bullet characters and embedded the font |
| Excel locks the tracker while it's open, so updates couldn't be saved | `/apply` now checks for this before it starts |

## Limits

- Scores are a guide. They come from an AI and can change a little between runs.
- Jobs found through Adzuna only come with a short snippet, so paste the full ad before trusting a score.
- The PDF script uses Arial from Windows, so it needs a small change on Mac or Linux.

## Try it yourself

You need Python and [Claude Code](https://claude.com/claude-code).

1. Install the PDF tools: `pip install -r requirements.txt`
2. Make a folder called `profile` and copy `examples/profile.md` and `examples/resume.md` into it. Replace them with your own later.
3. Make a folder called `tracker` and copy `examples/applications.csv` into it.
4. Open the project in Claude Code, type `/analyze` and paste a job ad.

For `/digest`, get a free key from [Adzuna](https://developer.adzuna.com/), copy `.env.example` to `.env` and add your key.

Everyone and every company in `examples/` is made up.
