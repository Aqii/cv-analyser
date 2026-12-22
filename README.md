# CV Analyser

A small Python tool that scores a CV against a job description and explains the
keyword gaps, with an optional AI summary. Published as a public showcase on
22 December 2026; this is the version I am actively building.

## How it works
- `analyser.py` — deterministic keyword/skill matching (no API key needed):
  extracts required skills from the job text, checks them against the CV, and
  returns a match score plus matched/missing skills.
- `providers.py` — optional AI summary with **Groq as primary and Gemini as
  fallback**. If Groq errors or times out, the same prompt is retried on Gemini.
  Keys are read from environment variables only (`GROQ_API_KEY`,
  `GEMINI_API_KEY`); no keys are committed. Copy `.env.example` to `.env`.
- `cli.py` — command-line entry point.

## Run
```bash
python3 cli.py --cv cv.txt --job job.txt          # score only, no key needed
python3 cli.py --cv cv.txt --job job.txt --ai     # + AI summary (needs a key)
python3 -m unittest discover -s tests -v           # tests
```
Python 3.10+, standard library only.
