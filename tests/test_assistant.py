import unittest
from pathlib import Path
from assistant import KnowledgeIndex, load_documents, answer, Passage
class RetrievalTests(unittest.TestCase):
    def setUp(self):
        self.index=KnowledgeIndex(load_documents(Path(__file__).parents[1]/"knowledge"))
    def test_health(self):
        result=answer(self.index,"How do I activate my health plan?")
        self.assertIn("benefits.md",result["sources"][0]["source"])
        self.assertIn("30 days",result["answer"])
    def test_security(self):
        self.assertIn("it.md",answer(self.index,"multi-factor authentication MFA")["sources"][0]["source"])
    def test_unknown(self):
        self.assertEqual(answer(self.index,"astronomy planets galaxies")["sources"],[])
    def test_empty(self):
        self.assertEqual(answer(KnowledgeIndex([]),"health")["sources"],[])
    def test_deterministic(self):
        self.assertEqual(self.index.search("onboarding week"),self.index.search("onboarding week"))
    def test_source_alignment(self):
        result=answer(self.index,"employees")
        for item in result["sources"]:
            self.assertIn(f"[{item['id']}]",result["answer"])
if __name__=="__main__": unittest.main()
