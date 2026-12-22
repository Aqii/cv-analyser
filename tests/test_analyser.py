import sys, pathlib, unittest
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent))
from analyser import analyse
from providers import summarise, ProviderError

class AnalyseTests(unittest.TestCase):
    def test_full_match(self):
        r = analyse("Python AWS PostgreSQL Docker", "Need Python, AWS and Docker")
        self.assertEqual(r["score_percent"], 100)
        self.assertEqual(r["missing_skills"], [])
    def test_partial_match_reports_gaps(self):
        r = analyse("Python and SQL", "Python, Kubernetes and Terraform required")
        self.assertEqual(r["matched_skills"], ["python"])
        self.assertEqual(r["missing_skills"], ["kubernetes", "terraform"])
        self.assertEqual(r["score_percent"], 33)
    def test_no_skills_in_job(self):
        self.assertEqual(analyse("Python", "Great communicator")["score_percent"], 0)

class ProviderTests(unittest.TestCase):
    def test_groq_primary_used(self):
        r = summarise("hi", primary=lambda p: "from groq",
                      fallback=lambda p: "from gemini")
        self.assertEqual(r, {"provider": "groq", "text": "from groq"})
    def test_falls_back_to_gemini(self):
        def boom(p): raise ProviderError("down")
        r = summarise("hi", primary=boom, fallback=lambda p: "from gemini")
        self.assertEqual(r["provider"], "gemini")

if __name__ == "__main__":
    unittest.main()
