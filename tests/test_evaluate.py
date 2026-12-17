import unittest
from evaluate import evaluate
from assistant import KnowledgeIndex,Passage
class EvaluationTests(unittest.TestCase):
    def test_known_and_unknown(self):
        index=KnowledgeIndex([Passage("a","apple fruit"),Passage("b","orange fruit")])
        result=evaluate(index,[{"question":"apple","expected":"a"},{"question":"galaxy","expected":None}])
        self.assertEqual(result["top1_accuracy"],1)
        self.assertEqual(result["known_recall_at_3"],1)
        self.assertEqual(result["unknown_abstention_rate"],1)
    def test_empty_examples(self):
        self.assertIsNone(evaluate(KnowledgeIndex([]),[])["top1_accuracy"])
if __name__=="__main__": unittest.main()
