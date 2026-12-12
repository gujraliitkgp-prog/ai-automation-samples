# n8n workflow audit and fix

`check_n8n.py` statically checks an n8n workflow export for common faults:
connections to missing steps, duplicate or orphan steps, no trigger, tokens typed into a step, HTTP steps without error handling, and no error workflow (failures stay silent). Exit code 1 if anything is found.

- `before.json`: a workflow we built with 6 seeded faults. The checker finds all 6.
- `after.json`: the fixed version (token moved to the credential store, error output on the HTTP step, broken link fixed, orphans removed, error workflow set). The checker finds 0.

The token in `before.json` is a fake placeholder (`EXAMPLE…`). A static check, not a live n8n run.
