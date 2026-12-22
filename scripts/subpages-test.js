// Checks the pages scripts/make-subpages.py writes. Run: node scripts/subpages-test.js
const fs = require('fs'), path = require('path');
const { execFileSync } = require('child_process');
const ROOT = path.join(__dirname, '..');
const read = f => fs.readFileSync(path.join(ROOT, f), 'utf8');
const DIRS = ['exclusiva', 'alexandras-at-gwin', 'alexandras-plaza', 'es/exclusiva', 'es/alexandras-at-gwin', 'es/alexandras-plaza'];
const files = DIRS.flatMap(d => fs.readdirSync(path.join(ROOT, d)).filter(f => f.endsWith('.html')).map(f => d + '/' + f));
const gate = s => (s.match(/<script id="tag-074">[\s\S]*?<\/script>/) || [''])[0];
const GATE = gate(read('index.html')), MAP = read('sitemap.xml'), EXC = read('exclusiva.html');
const BANNED = /nestled|luxury living redefined|unparalleled|boasts|stunning|dream home|state-of-the-art|elevate your lifestyle|act now|limited time|\u2014|\u2013/i;
const dead = /plaza-05\.webp|plaza-06\.webp|plaza-hero\.webp|plaza-og\.jpg|DJI_0497|956[^0-9]*207|383-9727/;
let fail = 0, total = 0;
const check = (l, c) => { total++; if (!c) { fail++; console.log('  FAIL  ' + l); } };
const exists = u => { u = decodeURIComponent(u.split(/[?#]/)[0]); if (u === '/') return true; const p = path.join(ROOT, u); return /\.[a-z0-9]+$/i.test(u) ? fs.existsSync(p) : fs.existsSync(p + '.html'); };
check('fourteen pages', files.length === 14);
for (const f of files) {
  const s = read(f), url = 'https://acunargv.com/' + f.replace(/\.html$/, ''), es = f.startsWith('es/');
  const body = s.slice(s.indexOf('<body>'));
  check(f + ' one build stamp', s.split('__BUILD_SHA__').length === 2);
  check(f + ' tracking block is the home page one', GATE && gate(s) === GATE);
  check(f + ' canonical', s.includes('<link rel="canonical" href="' + url + '">'));
  check(f + ' language', s.includes('<html lang="' + (es ? 'es' : 'en') + '">'));
  check(f + ' in the sitemap once', MAP.split('<loc>' + url + '</loc>').length === 2);
  check(f + ' one h1', body.split('<h1').length === 2);
  check(f + ' title and description lengths', s.match(/<title>(.*?)<\/title>/)[1].length <= 85 && s.match(/name="description" content="(.*?)"/)[1].length <= 230);
  check(f + ' house words', !BANNED.test(s.replace(GATE, '')));
  check(f + ' no retired photo or phone', !dead.test(s));
  const tels = [...s.matchAll(/tel:([+0-9]+)/g)].map(m => m[1]);
  check(f + ' one phone number', tels.length > 1 && tels.every(t => t === '+19563810055'));
  const alt = Object.fromEntries([...s.matchAll(/hreflang="(en|es)" href="https:\/\/acunargv\.com\/([^"]+)"/g)].map(m => [m[1], m[2] + '.html']));
  check(f + ' language pair answers back', alt.en && alt.es && [alt.en, alt.es].includes(f) && fs.existsSync(path.join(ROOT, alt.en)) && read(alt.es).includes('https://acunargv.com/' + alt.en.replace('.html', '') + '"'));
  for (const m of body.matchAll(/(?:href|src)="(\/[^"]*)"/g)) if (!m[1].startsWith('/_vercel')) check(f + ' -> ' + m[1], exists(m[1]));
  for (const m of body.matchAll(/srcset="([^"]*)"/g)) for (const p of m[1].split(',')) check(f + ' srcset ' + p, exists(p.trim().split(' ')[0]));
  check(f + ' share picture', exists(s.match(/og:image" content="https:\/\/acunargv\.com([^"]+)"/)[1]));
  for (const m of s.matchAll(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/g)) { let ok = true; try { JSON.parse(m[1]); } catch (e) { ok = false; } check(f + ' search data parses', ok); }
}
// the homes say the same price and size as the Exclusiva page
for (const h of ['3618-satellite', '3563-las-brisas', '3613-las-brisas']) {
  const name = h.split('-')[0], row = EXC.match(new RegExp("\\['" + name + "[^\\]]*'(\\$[0-9,]+)','[^']*?([0-9,]+) sq ft'"));
  for (const l of ['', 'es/']) { const s = read(l + 'exclusiva/' + h + '.html'); check(l + h + ' price and size match', row && s.includes(row[1]) && s.includes(row[2])); }
}
// nothing was edited by hand: writing them again changes nothing
const before = files.map(read);
execFileSync('python3', [path.join(__dirname, 'make-subpages.py')], { cwd: ROOT });
check('pages match the tool that writes them', files.every((f, i) => read(f) === before[i]));
console.log('\n' + (total - fail) + ' passed, ' + fail + ' failed');
process.exit(fail ? 1 : 0);
