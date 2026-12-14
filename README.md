# capitalgroupls.net

Static multi-page site for Capital Group Lesotho, deployed on Cloudflare Pages.

## Structure

| Path | What it is |
|---|---|
| `/`, `/services/`, `/industries/`, `/projects/`, `/about/`, `/contact/` | Generated pages (`index.html` in each folder) |
| `_src/content.py` | **All site copy**: services, projects, industries, values, contact details |
| `_src/build.py` | Page generator (header, footer, SEO tags, sitemap) |
| `assets/css/site.css` | Design system |
| `assets/js/site.js` | Menu, scroll reveal, services TOC, project filters |
| `assets/js/enquiry.js` | 3-step quote form |
| `functions/api/enquiry.js` | Cloudflare Pages Function that emails enquiries |
| `_headers`, `_redirects`, `robots.txt`, `sitemap.xml` | Hosting, security and SEO config |

## Editing content

1. Edit `_src/content.py` (or the page layouts in `_src/build.py`).
2. Run `python3 _src/build.py` (Python 3.12+) from the repo root.
3. Run `node scripts/upgrade.cjs` to apply the upgraded layouts, navigation and stylesheet links.
4. Commit the regenerated HTML. No build step is needed on Cloudflare.

## Cloudflare Pages settings

- Build command: *(none)*
- Build output directory: `/` (repo root)
- `functions/` is picked up automatically.

## Quote form email setup

The form posts to `/api/enquiry`, which sends mail through [Resend](https://resend.com) (free tier: 3,000 emails/month).

1. Create a Resend account and verify the sending domain (`capitalgroupls.net`) by adding the DNS records it gives you in Cloudflare DNS.
2. Create an API key.
3. In Cloudflare: Pages project → Settings → Variables and secrets, add for **Production**:

| Variable | Value |
|---|---|
| `RESEND_API_KEY` | the API key (type: Secret) |
| `ENQUIRY_FROM` | `Capital Group Website <website@capitalgroupls.net>` |
| `ENQUIRY_TO` | optional, default `wisdom.adjah@capitalgroupls.com` |
| `ENQUIRY_CC` | optional, default `manassehafenyah@gmail.com` (set empty to disable) |
| `SEND_CONFIRMATION` | optional, `true` to email the customer a copy |
| `TURNSTILE_SECRET_KEY` | optional, enables bot protection |

4. Redeploy.

Until this is configured, the form tells visitors it can't send and offers WhatsApp and email buttons with their answers pre-filled, so no enquiry is lost.

### Optional: Turnstile bot protection
Create a Turnstile widget in Cloudflare, put the **site key** in `SITE["turnstile_sitekey"]` in `_src/content.py`, rebuild, and set `TURNSTILE_SECRET_KEY`. Recommended before turning on `SEND_CONFIRMATION`.

## December 2026 design update

The homepage now features six priority services, a link to all twelve services, a delivery process and FAQs. All seven pages share the What we do dropdown, updated typography, spacing, colours and motion controls. The existing contact form and Pages Function are retained.

Rebuild: `python3 _src/build.py` then `node scripts/upgrade.cjs`. Node 18+ and Python 3.12+ are required only when regenerating pages; deployment uses the included HTML.

Upload the contents of this folder to the existing GitHub repository. Retain the Cloudflare Pages secrets for the enquiry endpoint. No live enquiry was sent during verification. The browser preview was unavailable, so visual review is still needed before publication.
