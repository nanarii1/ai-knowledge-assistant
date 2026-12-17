"""Reproducible retrieval evaluation on a small fictional labeled set."""
import json
from pathlib import Path
from assistant import KnowledgeIndex, load_documents
ROOT=Path(__file__).parent
def evaluate(index, examples):
    items=[]
    for case in examples:
        hits=[p.source for p,score in index.search(case["question"])]
        expected=case["expected"]
        items.append({**case,"retrieved":hits,
            "top1_correct": (hits[0] if hits else None)==expected,
            "recall_at_3_correct":expected in hits if expected is not None else not hits})
    known=[r for r in items if r["expected"] is not None]
    unknown=[r for r in items if r["expected"] is None]
    def rate(rows,key):
        return round(sum(r[key] for r in rows)/len(rows),3) if rows else None
    return {"questions":len(items),"top1_accuracy":rate(items,"top1_correct"),
            "known_recall_at_3":rate(known,"recall_at_3_correct"),
            "unknown_abstention_rate":rate(unknown,"top1_correct"),"items":items}
if __name__=="__main__":
    result=evaluate(KnowledgeIndex(load_documents(ROOT/"knowledge")),json.loads((ROOT/"knowledge/evaluation.json").read_text()))
    (ROOT/"evaluation.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({k:v for k,v in result.items() if k!="items"},indent=2))
