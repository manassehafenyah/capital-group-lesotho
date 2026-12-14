/**
 * Cloudflare Pages Function: POST /api/enquiry
 * Emails website enquiries to the team via Resend (https://resend.com).
 *
 * Environment variables (Pages project → Settings → Variables and secrets):
 *   RESEND_API_KEY       required (secret)
 *   ENQUIRY_FROM         required, a sender on a domain verified in Resend,
 *                        e.g. "Capital Group Website <website@capitalgroupls.net>"
 *   ENQUIRY_TO           optional, default wisdom.adjah@capitalgroupls.com (comma-separate for several)
 *   ENQUIRY_CC           optional, default manassehafenyah@gmail.com
 *   SEND_CONFIRMATION    optional, "true" to email the customer a copy (enable Turnstile too, so
 *                        the form cannot be abused to send mail to arbitrary addresses)
 *   TURNSTILE_SECRET_KEY optional; if set, a valid Turnstile token is required
 */

const DEFAULT_TO = 'wisdom.adjah@capitalgroupls.com';
const DEFAULT_CC = 'manassehafenyah@gmail.com';
const MAX = { name: 120, organisation: 160, email: 200, phone: 30, goal: 2000, location: 160, budget: 80, size: 40, timing: 40 };

const json = (body, status = 200) =>
  new Response(JSON.stringify(body), { status, headers: { 'Content-Type': 'application/json', 'Cache-Control': 'no-store' } });

const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const clean = (v, n) => String(v ?? '').replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F]/g, '').trim().slice(0, n);
const list = (v, n = 20) => (Array.isArray(v) ? v : []).slice(0, n).map(x => clean(x, 120)).filter(Boolean);

function reference() {
  const d = new Date(), p = x => String(x).padStart(2, '0');
  const rnd = crypto.getRandomValues(new Uint32Array(1))[0].toString(36).toUpperCase().slice(0, 4).padStart(4, '0');
  return `CG-${d.getUTCFullYear()}${p(d.getUTCMonth() + 1)}${p(d.getUTCDate())}-${rnd}`;
}

async function sendMail(env, msg) {
  const r = await fetch('https://api.resend.com/emails', {
    method: 'POST',
    headers: { Authorization: `Bearer ${env.RESEND_API_KEY}`, 'Content-Type': 'application/json' },
    body: JSON.stringify(msg),
  });
  if (!r.ok) throw new Error(`Resend ${r.status}: ${(await r.text()).slice(0, 300)}`);
}

export async function onRequestPost({ request, env }) {
  const ct = request.headers.get('content-type') || '';
  if (!ct.includes('application/json')) return json({ ok: false, error: 'Unsupported request.' }, 415);
  if (Number(request.headers.get('content-length') || 0) > 20000) return json({ ok: false, error: 'Enquiry is too long.' }, 413);

  let b;
  try { b = await request.json(); } catch { return json({ ok: false, error: 'Invalid request.' }, 400); }

  // Spam traps: honeypot field, and forms completed implausibly fast. Pretend success.
  if (b.website || Number(b.elapsed_ms) < 4000) return json({ ok: true, reference: reference(), copy: false });

  if (env.TURNSTILE_SECRET_KEY) {
    const fd = new FormData();
    fd.append('secret', env.TURNSTILE_SECRET_KEY);
    fd.append('response', String(b.turnstile || ''));
    fd.append('remoteip', request.headers.get('CF-Connecting-IP') || '');
    const v = await fetch('https://challenges.cloudflare.com/turnstile/v0/siteverify', { method: 'POST', body: fd }).then(r => r.json()).catch(() => ({}));
    if (!v.success) return json({ ok: false, error: 'Please complete the verification check and try again.' }, 400);
  }

  const d = {};
  for (const k of Object.keys(MAX)) d[k] = clean(b[k], MAX[k]);
  d.areas = list(b.areas, 12);
  d.starting_points = list(b.starting_points, 30);

  const errors = [];
  if (d.name.length < 2) errors.push('name');
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(d.email)) errors.push('email');
  if (!/^\+?[\d\s().-]{7,}$/.test(d.phone)) errors.push('phone');
  if (!d.areas.length) errors.push('areas');
  if (errors.length) return json({ ok: false, error: 'Please check: ' + errors.join(', ') + '.' }, 400);

  if (!env.RESEND_API_KEY || !env.ENQUIRY_FROM) {
    console.error('Enquiry form is not configured: set RESEND_API_KEY and ENQUIRY_FROM.');
    return json({ ok: false, error: 'Online sending is not available right now.' }, 503);
  }

  const ref = reference();
  const rows = [
    ['Reference', ref], ['Name', d.name], ['Organisation', d.organisation], ['Email', d.email], ['Phone', d.phone],
    ['Services', d.areas.join(', ')], ['Starting points', d.starting_points.join(', ')], ['Goal', d.goal],
    ['People / devices', d.size], ['Start', d.timing], ['Location', d.location], ['Budget', d.budget],
    ['Country (IP)', request.headers.get('CF-IPCountry') || ''],
  ].filter(([, v]) => v);

  const table = rows.map(([k, v]) =>
    `<tr><td style="padding:8px 14px 8px 0;color:#6E7E92;vertical-align:top;white-space:nowrap">${esc(k)}</td><td style="padding:8px 0;color:#0B1B2E;white-space:pre-wrap">${esc(v)}</td></tr>`).join('');
  const html = `<div style="font-family:Arial,sans-serif;font-size:15px;max-width:640px">
    <h2 style="color:#0A2A55;margin:0 0 4px">New website enquiry</h2>
    <p style="color:#46576D;margin:0 0 18px">${esc(d.name)}${d.organisation ? ' · ' + esc(d.organisation) : ''}</p>
    <table style="border-collapse:collapse">${table}</table>
    <p style="margin-top:22px"><a href="https://wa.me/${esc(d.phone.replace(/\D/g, ''))}" style="color:#067479">Reply on WhatsApp</a> · reply to this email to reach the customer.</p></div>`;
  const text = rows.map(([k, v]) => `${k}: ${v}`).join('\n');

  const to = (env.ENQUIRY_TO || DEFAULT_TO).split(',').map(s => s.trim()).filter(Boolean);
  const cc = (env.ENQUIRY_CC ?? DEFAULT_CC).split(',').map(s => s.trim()).filter(Boolean);

  try {
    await sendMail(env, {
      from: env.ENQUIRY_FROM, to, cc: cc.length ? cc : undefined, reply_to: d.email,
      subject: `Website enquiry ${ref}: ${d.name}${d.organisation ? ' (' + d.organisation + ')' : ''}`,
      html, text,
    });
  } catch (e) {
    console.error('Enquiry send failed', e.message);
    return json({ ok: false, error: '' }, 502);
  }

  let copy = false;
  if (env.SEND_CONFIRMATION === 'true') {
    try {
      await sendMail(env, {
        from: env.ENQUIRY_FROM, to: [d.email], reply_to: to[0],
        subject: `We've received your enquiry (${ref})`,
        html: `<div style="font-family:Arial,sans-serif;font-size:15px;max-width:640px;color:#0B1B2E">
          <p>Hello ${esc(d.name.split(' ')[0])},</p>
          <p>Thank you for contacting Capital Group Lesotho. We've received your enquiry and will reply within one working day.</p>
          <p>Your reference is <strong>${ref}</strong>. Here is what you sent us:</p>
          <table style="border-collapse:collapse">${table}</table>
          <p style="margin-top:22px">Capital Group of Companies Lesotho<br><a href="https://capitalgroupls.net" style="color:#067479">capitalgroupls.net</a></p></div>`,
        text: `Hello ${d.name.split(' ')[0]},\n\nThank you for contacting Capital Group Lesotho. We've received your enquiry and will reply within one working day.\n\nReference: ${ref}\n\n${text}\n\nCapital Group of Companies Lesotho\nhttps://capitalgroupls.net`,
      });
      copy = true;
    } catch (e) { console.error('Confirmation send failed', e.message); }
  }

  return json({ ok: true, reference: ref, copy });
}
