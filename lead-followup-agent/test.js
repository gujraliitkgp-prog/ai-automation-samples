// Expected behaviour on the 7 invented sample leads: 2 drafts held for approval, 5 skipped with a reason.
const assert = require('assert');
const { plan } = require('./followup');
const r = plan(require('./leads.sample.json'), '2026-12-14');
assert.strictEqual(r.drafts.length, 2);
assert.strictEqual(r.skipped.length, 5);
for (const d of r.drafts) {
  assert.strictEqual(d.status, 'HELD_FOR_APPROVAL');          // nothing is sent without a human yes
  assert.ok(/reply STOP/.test(d.body));                         // every draft carries an opt-out line
}
console.log('lead-followup-agent: 2 drafts held for approval, 5 skipped: PASS');
