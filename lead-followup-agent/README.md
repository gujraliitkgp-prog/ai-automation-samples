# Lead follow-up agent (n8n)

A follow-up workflow for leads you already have (a sheet or CRM export). It never buys, scrapes or mass-mails.

- `followup.js`: the decision logic (also pasted into the n8n Code node). For each lead: skip if no valid email, opted out, already replied or the 3-step sequence is finished; otherwise, if the next step is due (day 2, 5, 10 after last contact), write a draft and mark it `HELD_FOR_APPROVAL`. Every draft ends with a STOP line.
- `workflow.json`: the n8n export (daily 09:00 schedule, read the Leads tab, Code node, append drafts to a Drafts tab). Before it runs you set your sheet id and your Google credential in the two Sheets steps; the Drafts tab needs the headers `id | to | status | step | subject | body`.
- `leads.sample.json`: 7 invented leads. `run-output.json`: the output for a run date of 14 Dec 2026 (fixed in the code and test): 2 drafts, 5 skipped with reasons.
- `test.js`: checks the counts, the approval hold and the STOP line.

Sample on invented data. The logic was run in Node (`test.js`). The n8n export was imported and run on self-hosted n8n 2.49.9 (15 Dec 2026) against a local stand-in for the Google Sheets API, started by hand because a CLI run cannot fire the schedule: it wrote one held draft per due lead in the same order as `followup.js`, and nothing for an empty sheet. Not run against a real Google account or n8n Cloud, and the 09:00 schedule itself was not tested.
