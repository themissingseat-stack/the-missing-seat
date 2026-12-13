import { EmailMessage } from 'cloudflare:email';

// Contact form handler for themissingseat.org. Pure logic, no Cloudflare imports, so it can be tested in Node.
// Flow: HTML form POST -> checks -> Turnstile verification -> email to the editor -> 303 redirect back to the site.

const SITE = 'https://themissingseat.org';
const MAX = { name: 120, email: 254, message: 5000 };

function redirect(code) {
  return new Response(null, { status: 303, headers: { Location: `${SITE}/contact.html?${code}#form-status` } });
}

function clean(v) { return typeof v === 'string' ? v.replace(/\r\n?/g, '\n').trim() : ''; }
function singleLine(v) { return clean(v).replace(/\s+/g, ' '); }
function validEmail(v) { return v.length <= MAX.email && /^[^\s@<>()",;:\\]+@[^\s@<>()",;:\\]+\.[^\s@<>()",;:\\]{2,}$/.test(v); }

function b64utf8(str) {
  const bytes = new TextEncoder().encode(str);
  let bin = ''; for (const b of bytes) bin += String.fromCharCode(b);
  return btoa(bin);
}
function wrap76(s) { return s.match(/.{1,76}/g)?.join('\r\n') ?? ''; }
function encodedWord(str) { return /^[\x20-\x7e]*$/.test(str) ? str : `=?UTF-8?B?${b64utf8(str)}?=`; }

function buildMime({ from, to, replyTo, name, message, now = new Date(), id = crypto.randomUUID() }) {
  const subject = encodedWord(`Contact form: ${name || 'no name given'}`.slice(0, 150));
  const body = `Message from the contact form on themissingseat.org\n\nName: ${name || '(not given)'}\nEmail: ${replyTo}\nReceived: ${now.toISOString()}\n\n${message}\n`;
  return [
    `From: The Missing Seat Contact Form <${from}>`,
    `To: ${to}`,
    `Reply-To: ${replyTo}`,
    `Subject: ${subject}`,
    `Date: ${now.toUTCString()}`,
    `Message-ID: <${id}@themissingseat.org>`,
    'MIME-Version: 1.0',
    'Content-Type: text/plain; charset=UTF-8',
    'Content-Transfer-Encoding: base64',
    '',
    wrap76(b64utf8(body)),
    ''
  ].join('\r\n');
}

async function verifyTurnstile(token, secret, fetchFn) {
  if (!token) return false;
  const r = await fetchFn('https://challenges.cloudflare.com/turnstile/v0/siteverify', {
    method: 'POST',
    body: new URLSearchParams({ secret, response: token })
  });
  if (!r.ok) return false;
  const j = await r.json();
  return j.success === true;
}

function makeHandler({ EmailMessage, fetchFn = fetch }) {
  return async function handle(request, env) {
    if (request.method !== 'POST') return new Response('Method not allowed', { status: 405, headers: { Allow: 'POST' } });

    const allowed = (env.ALLOWED_ORIGINS || SITE + ',https://www.themissingseat.org').split(',').map(s => s.trim());
    const origin = request.headers.get('Origin') || '';
    if (!allowed.includes(origin)) return new Response('Forbidden', { status: 403 });

    let form;
    try { form = await request.formData(); } catch { return redirect('error=1'); }

    // Honeypot: real visitors never see or fill this field. Pretend success so bots learn nothing.
    if (clean(form.get('company_url'))) return redirect('sent=1');

    const name = singleLine(form.get('name') || '');
    const email = singleLine(form.get('email') || '');
    const message = clean(form.get('message') || '');
    const consent = form.get('consent');

    if (!validEmail(email) || !message || name.length > MAX.name || message.length > MAX.message) return redirect('error=1');
    if (!consent) return redirect('error=consent');

    const ok = await verifyTurnstile(form.get('cf-turnstile-response'), env.TURNSTILE_SECRET, fetchFn);
    if (!ok) return redirect('error=captcha');

    const raw = buildMime({ from: env.FROM_ADDRESS || 'forms@themissingseat.org', to: env.TO_ADDRESS || 'jansen@themissingseat.org', replyTo: email, name, message });
    try {
      await env.SEND_EMAIL.send(new EmailMessage(env.FROM_ADDRESS || 'forms@themissingseat.org', env.TO_ADDRESS || 'jansen@themissingseat.org', raw));
    } catch {
      return redirect('error=send');
    }
    return redirect('sent=1');
  };
}

const handle = makeHandler({ EmailMessage });
export default { fetch: (request, env) => handle(request, env) };
