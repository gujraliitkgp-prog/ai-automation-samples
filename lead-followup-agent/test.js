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

// Messy sheet cells: text numbers, text booleans, missing dates.
const messy = plan([
  { id: 'M1', firstName: 'A', email: 'a@example.com', topic: 't', lastContact: '2026-12-01', followUpsSent: '1' },
  { id: 'M2', firstName: 'B', email: 'b@example.com', topic: 't', lastContact: '', followUpsSent: 0 },
  { id: 'M3', firstName: 'C', email: 'c@example.com', topic: 't', lastContact: '2026-12-01', followUpsSent: 0, optOut: 'FALSE', replied: 'no' },
  { id: 'M4', firstName: 'D', email: 'd@example.com', topic: 't', lastContact: '2026-12-01', followUpsSent: 0, optOut: 'TRUE' },
  { id: 'M5', firstName: 'E', email: 'e@example.com', topic: 't', lastContact: '2026-12-01', followUpsSent: 'two' },
], '2026-12-14');
const ids = messy.drafts.map(d => d.id);
assert.deepStrictEqual(ids, ['M1', 'M3']);
assert.strictEqual(messy.drafts[0].step, 2);                    // "1" in a text cell is 1 follow-up sent, so this is step 2
const why = Object.fromEntries(messy.skipped.map(s => [s.id, s.reason]));
assert.strictEqual(why.M2, 'no last contact date');
assert.strictEqual(why.M4, 'opted out');
assert.strictEqual(why.M5, 'follow-up count is not a number');
console.log('lead-followup-agent: messy cells (text numbers, text yes/no, missing date): PASS');
