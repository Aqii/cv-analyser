"""Deterministic CV vs job-description skill matching (no API key required)."""
import re

SKILLS = ["python","javascript","typescript","node.js","nestjs","react","django",
"aws","postgresql","postgres","sql","docker","kubernetes","terraform","rest api",
"graphql","redis","kafka","ci/cd","git","linux","mongodb","mysql","java","c#",
".net","go","rust","azure","gcp","s3","lambda","dynamodb","microservices",
"testing","agile","machine learning","data analysis","excel","power bi"]

def _find(text):
    t = " " + re.sub(r"[^a-z0-9#+./ ]", " ", text.lower()) + " "
    return {s for s in SKILLS if f" {s} " in t or f" {s}," in t or t.strip().startswith(s)}

def analyse(cv_text, job_text):
    required = _find(job_text)
    have = _find(cv_text)
    matched = sorted(required & have)
    missing = sorted(required - have)
    score = round(100 * len(matched) / len(required)) if required else 0
    return {"score_percent": score, "matched_skills": matched,
            "missing_skills": missing, "required_skills": sorted(required)}
