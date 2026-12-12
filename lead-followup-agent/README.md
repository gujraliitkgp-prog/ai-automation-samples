# Lead follow-up agent (n8n)

A follow-up workflow for leads you already have (a sheet or CRM export). It never buys, scrapes or mass-mails.

- `followup.js`: the decision logic (also pasted into the n8n Code node). For each lead: skip if no valid email, opted out, already replied or the 3-step sequence is finished; otherwise, if the next step is due (day 2, 5, 10 after last contact), write a draft and mark it `HELD_FOR_APPROVAL`. Every draft ends with a STOP line.
- `workflow.json`: the n8n export (schedule trigger, read leads, Code node, write drafts for approval).
- `leads.sample.json`: 7 invented leads. `run-output.json`: the output for a run date of 14 Dec 2026 (fixed in the code and test): 2 drafts, 5 skipped with reasons.
- `test.js`: checks the counts, the approval hold and the STOP line.

Sample on invented data; the logic was run in Node and the n8n export passed a structure check, not a live n8n run.
