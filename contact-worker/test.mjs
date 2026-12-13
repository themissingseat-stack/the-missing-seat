import { test } from 'node:test';
import assert from 'node:assert/strict';
import { makeHandler, buildMime, validEmail } from './src/handler.js';

class EmailMessage { constructor(from, to, raw) { this.from = from; this.to = to; this.raw = raw; } }
const sent = [];
const env = { SEND_EMAIL: { send: async m => { sent.push(m); } }, TURNSTILE_SECRET: 's' };
const okFetch = async () => ({ ok: true, json: async () => ({ success: true }) });
const badFetch = async () => ({ ok: true, json: async () => ({ success: false }) });
const post = (fields, origin = 'https://themissingseat.org') => {
  const fd = new FormData(); for (const [k, v] of Object.entries(fields)) fd.set(k, v);
  return new Request('https://contact.themissingseat.org/', { method: 'POST', headers: { Origin: origin }, body: fd });
};
const good = { name: 'Ada', email: 'ada@example.org', message: 'Hello there', consent: 'on', 'cf-turnstile-response': 'tok' };
const loc = r => r.headers.get('Location');

test('valid submission sends mail and redirects', async () => {
  sent.length = 0;
  const r = await makeHandler({ EmailMessage, fetchFn: okFetch })(post(good), env);
  assert.equal(r.status, 303); assert.match(loc(r), /sent=1/); assert.equal(sent.length, 1);
  assert.equal(sent[0].to, 'jansen@themissingseat.org');
  assert.match(sent[0].raw, /Reply-To: ada@example\.org/);
});
test('wrong origin is rejected', async () => {
  const r = await makeHandler({ EmailMessage, fetchFn: okFetch })(post(good, 'https://evil.example'), env);
  assert.equal(r.status, 403);
});
test('GET is rejected', async () => {
  const r = await makeHandler({ EmailMessage, fetchFn: okFetch })(new Request('https://x/', { method: 'GET' }), env);
  assert.equal(r.status, 405);
});
test('honeypot looks successful but sends nothing', async () => {
  sent.length = 0;
  const r = await makeHandler({ EmailMessage, fetchFn: okFetch })(post({ ...good, company_url: 'http://spam' }), env);
  assert.match(loc(r), /sent=1/); assert.equal(sent.length, 0);
});
test('failed captcha sends nothing', async () => {
  sent.length = 0;
  const r = await makeHandler({ EmailMessage, fetchFn: badFetch })(post(good), env);
  assert.match(loc(r), /error=captcha/); assert.equal(sent.length, 0);
});
test('missing consent, bad email, empty and oversized message are rejected', async () => {
  sent.length = 0; const h = makeHandler({ EmailMessage, fetchFn: okFetch });
  assert.match(loc(await h(post({ ...good, consent: '' }), env)), /error=consent/);
  assert.match(loc(await h(post({ ...good, email: 'nope' }), env)), /error=1/);
  assert.match(loc(await h(post({ ...good, message: '  ' }), env)), /error=1/);
  assert.match(loc(await h(post({ ...good, message: 'x'.repeat(5001) }), env)), /error=1/);
  assert.equal(sent.length, 0);
});
test('header injection is not possible', async () => {
  sent.length = 0;
  const r = await makeHandler({ EmailMessage, fetchFn: okFetch })(post({ ...good, name: 'Eve\r\nBcc: x@y.z', email: 'a@b.co\r\nBcc: x@y.z' }), env);
  assert.match(loc(r), /error=1/); assert.equal(sent.length, 0);
  const raw = buildMime({ from: 'a@b.co', to: 'c@d.co', replyTo: 'a@b.co', name: 'Eve Bcc: x@y.z', message: 'hi' });
  assert.ok(!/^Bcc:/m.test(raw));
});
test('umlauts survive in subject and body', async () => {
  sent.length = 0;
  await makeHandler({ EmailMessage, fetchFn: okFetch })(post({ ...good, name: 'Jürgen Müller', message: 'Grüße aus Köln' }), env);
  const raw = sent[0].raw; assert.match(raw, /Subject: =\?UTF-8\?B\?/);
  const body = Buffer.from(raw.split('\r\n\r\n')[1].replace(/\r\n/g, ''), 'base64').toString('utf8');
  assert.match(body, /Grüße aus Köln/);
});
test('send failure redirects with error', async () => {
  const bad = { SEND_EMAIL: { send: async () => { throw new Error('x'); } }, TURNSTILE_SECRET: 's' };
  const r = await makeHandler({ EmailMessage, fetchFn: okFetch })(post(good), bad);
  assert.match(loc(r), /error=send/);
});
test('validEmail', () => { assert.ok(validEmail('a@b.co')); assert.ok(!validEmail('a b@c.co')); assert.ok(!validEmail('a@b')); });
