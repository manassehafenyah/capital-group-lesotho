const fs = require('node:fs');
const path = require('node:path');
const root = path.resolve(__dirname, '..');
const out = path.join(root, 'dist');
fs.mkdirSync(out, { recursive: true });
// Only public website files belong in the assets directory.
for (const name of ['index.html', '404.html', 'favicon.svg', 'robots.txt', 'sitemap.xml', 'site.webmanifest', '_headers', '_redirects', 'assets', 'about', 'contact', 'industries', 'projects', 'services']) {
  const source = path.join(root, name);
  if (!fs.existsSync(source)) throw new Error(`Missing website file or folder: ${name}`);
  fs.cpSync(source, path.join(out, name), { recursive: true, force: true });
}
console.log('Prepared public website assets in dist/');
