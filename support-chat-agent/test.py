import json, sys
sys.argv = ['bot.py', 'kb.json']
from bot import answer
tests = [
 ("How long does delivery take?", 'ANSWER'), ("what are your opening hours", 'ANSWER'),
 ("Can I get a refund?", 'ANSWER'), ("where is my order", 'ANSWER'),
 ("Do you ship to Germany?", 'DONT_KNOW'),  # the shop's documents only cover India, so the safe answer is "I do not have that information"
 ("I will contact a lawyer about this", 'HANDOFF'), ("My child is allergic, is there nut oil?", 'HANDOFF'),
 ("Do you sell gift cards?", 'DONT_KNOW'), ("what is the meaning of life", 'DONT_KNOW'),
 ("Return and shipping please", 'ANSWER'), ("I want a chargeback", 'HANDOFF'), ("hello", 'DONT_KNOW')]
ok = 0
for q, exp in tests:
    r = answer(q); good = r['kind'] == exp; ok += good
    print(('PASS' if good else 'FAIL'), f'[{r["kind"]}]', q, '->', r['text'][:70])
print(f'{ok}/{len(tests)} passed')
sys.exit(0 if ok == len(tests) else 1)
