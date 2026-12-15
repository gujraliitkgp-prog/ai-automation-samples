# n8n workflow audit and fix

`check_n8n.py` statically checks an n8n workflow export for common faults:
connections to missing steps, duplicate or orphan steps, no trigger, tokens typed into a step, HTTP steps without error handling, and no error workflow (failures stay silent). Exit code 1 if anything is found.

- `before.json`: a workflow we built with 6 seeded faults. The checker finds all 6.
- `after.json`: the fixed version. The broken link is fixed, the orphan steps are gone, the token is out of the file (the Slack webhook URL is pasted in n8n), the message is built in a Set step and sent as JSON, the sheet row is built from the order (order id and message) and not from Slack's reply, and the Slack step tries 3 times in all (2 retries) and then stops the run, so it shows as failed in the Executions list and no row is written for that order. The checker finds 0 faults and lists 1 setup step: an error workflow is an id inside your own n8n, so the file cannot carry one (`python3 check_n8n.py --error-workflow-at-setup after.json`). A placeholder error workflow id counts as not set.
- Before it runs you set: the Slack webhook URL, your sheet id and Google credential, an `Orders` tab with the headers `order_id | message`, and your error workflow.

The token in `before.json` is a fake placeholder (`EXAMPLE…`). `check_n8n.py` is a static check. `after.json` was also imported, published and run on self-hosted n8n 2.49.9 (15 Dec 2026) with local stand-ins for Slack and the Google Sheets API: three test orders each gave one Slack message `New order <id>` and one row `<id> | New order <id>`, in order; when the Slack stand-in returned an error, the step tried 3 times, the run ended as failed and no row was written. An order with no id still posts "New order " and writes a row with an empty id: add a filter step if your source can send that. Not run against a real Slack workspace, a real Google account or n8n Cloud.
