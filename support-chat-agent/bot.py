import json, re, sys
KB = json.load(open(sys.argv[1] if len(sys.argv) > 1 else 'kb.json'))
HANDOFF_WORDS = ['lawyer','legal','chargeback','complaint','angry','cancel my account','medical','allergic']
def answer(q):
    t = q.lower()
    if any(w in t for w in HANDOFF_WORDS):
        return {'kind':'HANDOFF','text':'I will pass this to a person on the team now. You will hear back by email.','why':'sensitive topic'}
    hits = [e for e in KB if any(k in t for k in e['keywords'])]
    if len(hits) == 1:
        return {'kind':'ANSWER','text':hits[0]['answer'],'source':hits[0]['source']}
    if len(hits) > 1:
        return {'kind':'ANSWER','text':' '.join(h['answer'] for h in hits),'source':'; '.join(h['source'] for h in hits)}
    return {'kind':'DONT_KNOW','text':'I do not have that information. I can pass your question to the team.','why':'no matching entry'}
