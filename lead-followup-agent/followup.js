// Follow-up scheduler: the same logic goes into the n8n "Code" node (see workflow.json).
// Input: lead rows the buyer owns. Output: drafts (held for approval) + skipped list with the reason.
// Sheet cells often arrive as text ("TRUE", "1"), so yes/no and counts are read explicitly.
const yes = v => v === true || /^(true|yes|y|1)$/i.test(String(v ?? '').trim());
function plan(leads, today) {
  const out = [], skipped = [];
  const day = 86400000;
  for (const l of leads) {
    if (!l.email || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(l.email)) { skipped.push({id:l.id, reason:'no valid email'}); continue; }
    if (yes(l.optOut)) { skipped.push({id:l.id, reason:'opted out'}); continue; }
    if (yes(l.replied)) { skipped.push({id:l.id, reason:'already replied'}); continue; }
    const steps = [2, 5, 10];
    const raw = String(l.followUpsSent ?? '').trim();
    const sent = raw === '' ? 0 : Number(raw);
    if (!Number.isInteger(sent) || sent < 0) { skipped.push({id:l.id, reason:'follow-up count is not a number'}); continue; }
    if (sent >= steps.length) { skipped.push({id:l.id, reason:'sequence finished'}); continue; }
    const last = new Date(l.lastContact).getTime();
    if (!l.lastContact || Number.isNaN(last)) { skipped.push({id:l.id, reason:'no last contact date'}); continue; }
    const due = new Date(last + steps[sent]*day);
    if (due > new Date(today)) { skipped.push({id:l.id, reason:'not due until '+due.toISOString().slice(0,10)}); continue; }
    out.push({ id:l.id, to:l.email, status:'HELD_FOR_APPROVAL', step:sent+1,
      subject: sent===0 ? `Following up: ${l.topic}` : `Re: ${l.topic}`,
      body: `Hi ${l.firstName},\n\n` + (sent===0 ? `Thanks for your interest in ${l.topic}. Do you want a short call this week?` : `Just checking whether ${l.topic} is still on your list.`) + `\n\nIf you do not want more messages, reply STOP and I will not write again.\n` });
  }
  return { drafts: out, skipped };
}
module.exports = { plan };
if (require.main === module) {
  const leads = require('./leads.sample.json');
  console.log(JSON.stringify(plan(leads, '2026-12-14'), null, 1));
}
