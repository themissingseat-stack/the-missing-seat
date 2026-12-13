# Contact form worker

Receives the form on `contact.html`, checks it, verifies Cloudflare Turnstile and sends the message as an email to `jansen@themissingseat.org`.
Nothing is stored. Not part of the static site build: deploy separately (see below).

Settings:
- Secret `TURNSTILE_SECRET` (from the Turnstile widget).
- Binding `SEND_EMAIL` (Email Routing, destination `jansen@themissingseat.org` must be a verified destination address).
- Custom domain `contact.themissingseat.org`.
- Site key goes into `contact.html` in place of `__TURNSTILE_SITE_KEY__`.

Tests: `node --test test.mjs`
