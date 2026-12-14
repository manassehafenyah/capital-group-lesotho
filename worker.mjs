import { onRequestPost } from './functions/api/enquiry.js';

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.pathname === '/api/enquiry' || url.pathname === '/api/enquiry/') {
      if (request.method !== 'POST') return Response.json({ ok: false, error: 'Use POST.' }, { status: 405, headers: { Allow: 'POST', 'Cache-Control': 'no-store' } });
      const origin = request.headers.get('Origin');
      if (origin && origin !== url.origin) return Response.json({ ok: false, error: 'Invalid origin.' }, { status: 403 });
      try {
        return await onRequestPost({ request, env });
      } catch {
        return Response.json({ ok: false, error: 'Unable to process the enquiry. Please use email or WhatsApp.' }, { status: 500 });
      }
    }
    if (url.pathname.startsWith('/api/')) return Response.json({ ok: false, error: 'Not found.' }, { status: 404 });
    return env.ASSETS.fetch(request);
  }
};
