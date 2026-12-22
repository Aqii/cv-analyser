import argparse, json, pathlib
from analyser import analyse
from providers import summarise

def main():
    p = argparse.ArgumentParser(description="Score a CV against a job description")
    p.add_argument("--cv", required=True); p.add_argument("--job", required=True)
    p.add_argument("--ai", action="store_true", help="add an AI summary (Groq, Gemini fallback)")
    a = p.parse_args()
    result = analyse(pathlib.Path(a.cv).read_text(), pathlib.Path(a.job).read_text())
    print(json.dumps(result, indent=2))
    if a.ai:
        prompt = ("In 3 short bullet points, advise how to close these CV gaps "
                  f"honestly: {result['missing_skills']}")
        print(summarise(prompt)["text"])

if __name__ == "__main__":
    main()
