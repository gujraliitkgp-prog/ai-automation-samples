# Support chat agent with guard rails

A support bot for a made-up shop. The point is the rules, which carry over to any AI model:

1. Answer only from the shop's own documents (`kb.json`).
2. If the documents do not cover the question, say "I do not have that information" instead of guessing.
3. Hand risky topics (legal threats, allergies and health, chargebacks) to a person.

`test.py` runs 12 questions and checks each result type (ANSWER, DONT_KNOW, HANDOFF): 12 of 12 pass.

This sample uses keyword matching to show the rules; a real build uses the AI model you choose, restricted to your documents, with the same test sheet.
