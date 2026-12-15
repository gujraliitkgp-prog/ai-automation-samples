# AI automation samples

Three small, working samples of the kind of automation I build for clients: an AI-assisted lead follow-up workflow in n8n, a support chat agent that answers only from your own documents, and an audit-and-fix of a broken n8n workflow.

**These are samples built on invented data (example.com addresses, a made-up shop). They are not client projects.** Every sample has tests, and the tests run on every push (see the Actions tab).

| Folder | What it shows | Check |
|---|---|---|
| [`lead-followup-agent/`](lead-followup-agent/) | Reads your lead list, decides who is due, drafts the follow-up and **holds it for your approval**. Skips leads that opted out, replied, have no valid email or finished the sequence, and says why. | Logic test on 7 sample leads (run date fixed at 14 Dec 2026): 2 drafts, 5 skipped with a reason. The n8n export was imported and run on self-hosted n8n 2.49.9 with a local stand-in for the Google Sheets API (15 Dec 2026): every Drafts row matched the logic field for field and in order, and an empty sheet gave 0 drafts. |
| [`support-chat-agent/`](support-chat-agent/) | Answers only from the shop's own FAQ, says "I do not have that information" when the FAQ does not cover it, and hands legal, allergy and chargeback questions to a person. | 12 of 12 behaviour tests pass. |
| [`automation-audit/`](automation-audit/) | A static checker for n8n workflow exports, and a before/after fix of a workflow with 6 seeded faults (a broken link, a token typed into a step, no error handling, orphan steps, no error alert). | `before.json`: 6 faults found. `after.json`: 0 faults; 1 setup step left for you (point it at your own error workflow). `after.json` was also run on self-hosted n8n 2.49.9 with local stand-ins for Slack and Google Sheets (15 Dec 2026): each order posted one Slack message and wrote one row with its order id and message, in order. |

## Run it yourself
```bash
node lead-followup-agent/test.js
(cd support-chat-agent && python3 test.py)
(cd automation-audit && python3 check_n8n.py before.json; python3 check_n8n.py --error-workflow-at-setup after.json)
```
Needs Node 18+ and Python 3.10+. No API keys, no network, no accounts.

## Honest limits
- The n8n runs used a local self-hosted n8n 2.49.9 and local stand-ins for the Google Sheets API and the Slack webhook. They were not run against a real Google account, a real Slack workspace or n8n Cloud.
- Both workflows need your setup before they run: your sheet id, your Google credential, your Slack webhook URL and your error workflow. As shipped, with the placeholders, they do not run.
- The support agent uses keyword matching to show the guard rules. A real build uses the AI model you choose, with the same rules and tests.
- `check_n8n.py` is a static check of the exported JSON; it does not run the workflow.

## How I work
A team of AI agents does the build work; I set the direction, review every delivery and sign it off. You never send passwords or API keys: share an export with secrets removed, or invite me as a limited user. You own everything we make.

License: MIT (see `LICENSE`).
