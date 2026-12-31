const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
const calm = matchMedia('(prefers-reduced-motion:reduce)').matches;

/* opening words are wiped in once */
if (!calm && !document.hidden) $$('h1,.say,.now').forEach((e, i) => {
  const w = e.animate([{ clipPath: 'inset(-10% 100% -10% 0)' }, { clipPath: 'inset(-10% -5% -10% 0)' }], { duration: 1100, delay: 150 + i * 260, easing: 'cubic-bezier(.3,.6,.2,1)', fill: 'backwards' });
  setTimeout(() => w.finish(), 2600);
});

/* light parallax, only while the page moves, and the current place in the menu */
const shot = $('.shot img'), jim = $('.jim'), dog = $('.jim img'), jobs = $$('.jobs>div'), cards = $$('.cards button');
const parts = ['me', 'life', 'work'].map(i => document.getElementById(i)), links = $$('.bar a:not(.n)');
let busy = false;
function move() {
  busy = false;
  const y = scrollY, h = innerHeight;
  if (!calm) {
    if (y < h) shot.style.transform = `translateY(${y * .08}px)`;
    const r = jim.getBoundingClientRect();
    if (r.bottom > 0 && r.top < h) dog.style.transform = `translateY(${Math.max(0, r.top / h) * 34}px)`;
  }
  let on = -1;
  parts.forEach((p, i) => { if (p.getBoundingClientRect().top < h * .45) on = i });
  links.forEach((a, i) => i === on ? a.setAttribute('aria-current', 'true') : a.removeAttribute('aria-current'));
}
addEventListener('scroll', () => { if (!busy) { busy = true; requestAnimationFrame(move) } }, { passive: true });
addEventListener('resize', move);
move();

/* the logo plays again when you tap it, and once when you reach the end of the page */
const replay = l => { l.classList.remove('play'); void l.offsetWidth; l.classList.add('play') };
$('.bar .n').addEventListener('click', e => replay(e.currentTarget.firstElementChild));
const end = $('footer .logo');
new IntersectionObserver((seen, o) => { if (seen[0].isIntersecting) { o.disconnect(); replay(end) } }, { threshold: 1 }).observe(end);

/* jobs: without JavaScript all four are simply listed */
document.documentElement.classList.add('js');
jobs.forEach((d, i) => d.hidden = i > 0);
cards.forEach((c, i) => c.addEventListener('click', () => {
  cards.forEach((b, k) => b.setAttribute('aria-pressed', String(k === i)));
  jobs.forEach((d, k) => d.hidden = k !== i);
  c.scrollIntoView({ block: 'nearest', inline: 'nearest', behavior: calm ? 'auto' : 'smooth' });
  if (!calm) jobs[i].animate([{ opacity: 0 }, { opacity: 1 }], { duration: 500, easing: 'ease-out' });
}));
