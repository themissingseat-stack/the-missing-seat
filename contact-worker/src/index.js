import { EmailMessage } from 'cloudflare:email';
import { makeHandler } from './handler.js';

const handle = makeHandler({ EmailMessage });
export default { fetch: (request, env) => handle(request, env) };
