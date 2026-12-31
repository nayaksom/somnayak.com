// Stops the build if anything private could go online. With no folder it checks src and public; the build also runs it on dist.
import { existsSync, readdirSync, readFileSync } from 'node:fs';
import { join, extname } from 'node:path';
import sharp from 'sharp';

const roots = process.argv[2] ? [process.argv[2]] : ['src', 'public'], bad = [];
const files = roots.flatMap(r => readdirSync(r, { recursive: true, withFileTypes: true }).filter(f => f.isFile()).map(f => join(f.parentPath, f.name)));
// Names to keep off the site live in private-words.txt, one per line. That file stays on our computer and is never uploaded.
const LIST = 'private-words.txt', words = existsSync(LIST) ? readFileSync(LIST, 'utf8').split(/\r?\n/).map(w => w.trim()).filter(w => /^\w+$/.test(w)) : [];
const RULES = [
  ...(words.length ? [['a private name', new RegExp(`\\b(${words.join('|')})\\b`, 'i')]] : []),
  ['an email address', /[\w.+-]+@[\w-]+\.(com|net|org|work|me|io)\b/i],
  ['a phone number', /(?<![\w.#-])(\+?1[ .-])?\(?\d{3}\)?[ .-]\d{3}[ .-]\d{4}(?![\w.-])/],
];
let photos = 0;
for (const f of files) {
  if (/\.(webp|avif|jpe?g|png|gif)$/i.test(f)) {
    photos++;
    const m = await sharp(f).metadata();
    for (const k of ['exif', 'xmp', 'iptc', 'tifftagPhotoshop']) if (m[k]) bad.push(`${f}: hidden ${k} data`);
  } else if (['.html', '.js', '.css', '.json', '.txt', '.xml', '.svg', '.astro', ''].includes(extname(f))) {
    const text = readFileSync(f, 'utf8');
    for (const [what, re] of RULES) { const hit = text.match(re); if (hit) bad.push(`${f}: ${what}`) }
  }
}
if (bad.length) { console.error('STOPPED. Fix these first:\n' + bad.join('\n')); process.exit(1) }
console.log(`Privacy check passed: ${photos} pictures and ${files.length - photos} other files in ${roots.join(' and ')}.${words.length ? '' : ' No private-words.txt here, so names were not checked.'}`);
