// Reads the "Currently Reading" shelf from Hardcover and saves only the title you choose.
// Run: npm run book   (it asks for the key; the key is never shown or saved)
// Key: read-only scopes read:me:content, read:library:public, read:catalog:data. Books marked private are left out.
import { writeFile } from 'node:fs/promises';
import { fileURLToPath } from 'node:url';
import readline from 'node:readline';

async function ask(api, key, query, variables) {
  const r = await fetch(api, { method: 'POST', signal: AbortSignal.timeout(30000), body: JSON.stringify({ query, variables }),
    headers: { 'content-type': 'application/json', authorization: 'Bearer ' + key, 'user-agent': 'personal-site-reading-shelf' } });
  const j = await r.json().catch(() => ({}));
  if (r.status === 401) throw new Error('Hardcover did not accept the key. It may be mistyped or expired.');
  if (r.status === 403) throw new Error(`The key is missing a permission: ${j.scope || j.error || 'unknown'}.`);
  if (!r.ok || j.errors || !j.data) throw new Error(`Hardcover answered ${r.status}: ${j.errors?.[0]?.message || j.error || 'no data'}`);
  return j.data;
}

export async function currentlyReading(key, api = 'https://api.hardcover.app/v1/graphql') {
  key = key.trim().replace(/^Bearer\s+/i, '');
  if (!key) throw new Error('No key was entered.');
  const { me } = await ask(api, key, '{ me { id username } }');
  const user = Array.isArray(me) ? me[0] : me;
  if (!user) throw new Error('Hardcover did not return a profile.');
  const { user_books } = await ask(api, key, `query CurrentlyReading($id: Int!) {
    user_books(where: {user_id: {_eq: $id}, status_id: {_eq: 2}, privacy_setting_id: {_eq: 1}}, order_by: {updated_at: desc}, limit: 3) {
      book { title contributions { contribution author { name } } } } }`, { id: user.id });
  const books = user_books.map(({ book }) => {
    const c = book.contributions || [], writer = c.find(x => !x.contribution || /^author$/i.test(x.contribution)) || c[0];
    return { title: book.title, author: writer?.author?.name || '' };
  });
  return { username: user.username, books };
}

function hidden(prompt) {
  if (!process.stdin.isTTY) throw new Error('Run this in a terminal window, so the key can be pasted in.');
  return new Promise(done => {
    process.stdout.write(prompt);
    const rl = readline.createInterface({ input: process.stdin, output: process.stdout, terminal: true });
    rl._writeToOutput = () => {};   // nothing you type is shown
    rl.question('', a => { rl.close(); process.stdout.write('\n'); done(a) });
  });
}

if (process.argv[1] && fileURLToPath(import.meta.url) === process.argv[1]) {
  try {
    const { books } = await currentlyReading(await hidden('Paste your Hardcover key and press Enter (nothing will show): '));
    if (!books.length) { console.log('There is no public book on the shelf right now. Nothing changed.'); process.exit(0) }
    console.log('On your shelf now:');
    books.forEach((b, i) => console.log(`  ${i + 1}. ${b.title}${b.author ? ', ' + b.author : ''}`));
    const rl = readline.createInterface({ input: process.stdin, output: process.stdout });
    const pick = await new Promise(done => rl.question('Which one should the website show? Type its number: ', done));
    rl.close();
    const book = books[Number(pick) - 1];
    if (!book) throw new Error('That is not a number from the list. Nothing changed.');
    await writeFile(new URL('../src/data/reading.json', import.meta.url), JSON.stringify({ title: book.title }, null, 2) + '\n');
    console.log(`Saved "${book.title}". The key was not saved.`);
  } catch (e) { console.error('Did not work: ' + e.message); process.exitCode = 1 }
}
