// evatype.dev: sample text, the effects lab and copy buttons.
const $ = id => document.getElementById(id);
const still = matchMedia('(prefers-reduced-motion: reduce)').matches;

// Copy buttons carry their text in data-copy.
document.addEventListener('click', e => {
  const button = e.target.closest('button.copy');
  if (!button) return;
  navigator.clipboard.writeText(button.dataset.copy).then(() => {
    button.dataset.copied = '';
    if (button.id === 'markup') button.textContent = 'Copied';
    setTimeout(() => {
      delete button.dataset.copied;
      if (button.id === 'markup') button.textContent = 'Copy';
    }, 1400);
  });
});

// Shrink a line until it fits its box.
function fit(el, box = el.parentElement) {
  el.style.fontSize = '';
  const room = box.clientWidth - parseFloat(getComputedStyle(box).paddingLeft) - parseFloat(getComputedStyle(box).paddingRight);
  const width = el.scrollWidth;
  if (width > room) el.style.fontSize = parseFloat(getComputedStyle(el).fontSize) * room / width * .99 + 'px';
}
const samples = [...document.querySelectorAll('.sample')];
const mast = document.querySelector('[data-fit]');
function fitAll() {
  samples.forEach(el => fit(el, el.parentElement));
  if (mast) fit(mast, mast.parentElement);
}

// Every sample follows the tryout box until someone edits that sample directly.
$('tryout').addEventListener('input', e => {
  for (const el of samples) {
    if ('edited' in el.dataset) continue;
    el.textContent = e.target.value || el.dataset.text;
  }
  fitAll();
});
samples.forEach(el => el.addEventListener('input', () => { el.dataset.edited = ''; fit(el, el.parentElement); }));

// The Countdown sample runs down from five minutes, as the internal battery does.
const timer = document.querySelector('[data-timer]');
if (timer && !still) {
  const start = performance.now();
  const tick = now => {
    // Leave the digits alone while someone is editing them.
    if (!('edited' in timer.dataset) && document.activeElement !== timer && !$('tryout').value) {
      const left = Math.max(0, 300000 - ((now - start) % 300000));
      const m = Math.floor(left / 60000), s = Math.floor(left / 1000) % 60, c = Math.floor(left / 10) % 100;
      timer.textContent = [m, s, c].map(n => String(n).padStart(2, '0')).join(':');
    }
    requestAnimationFrame(tick);
  };
  requestAnimationFrame(tick);
}

// Effects lab. The preview uses exactly the markup shown underneath it.
const DEFAULTS = { soft: 49, glow: 47, fringe: 43, grain: 38 };
const screen = $('screen'), specimen = $('specimen'), form = $('controls');
const opening = { 'eva-genesis': 'TAKE CARE\nOF YOURSELF.' };
function markup() {
  const v = Object.fromEntries(Object.keys(DEFAULTS).map(k => [k, +$(k).value]));
  const outer = { cls: ['eva-screen', form.print.value], style: [] };
  const inner = { cls: [$('face').value], style: [] };
  const effect = (target, name) => {
    const n = v[name];
    if (!n) return;
    if (n === DEFAULTS[name]) target.cls.push('eva-' + name);
    else if (n % 10 === 0) target.cls.push('eva-' + name + '-' + n);
    else { target.cls.push('eva-' + name); target.style.push('--eva-' + name + ': ' + n / 100); }
  };
  if (['soft', 'glow', 'fringe'].every(k => v[k] === DEFAULTS[k])) inner.cls.push('eva-tv');
  else ['soft', 'glow', 'fringe'].forEach(k => effect(inner, k));
  effect(outer, 'grain');
  if (v.grain && $('live').checked) outer.cls.push('eva-live');
  return { outer, inner, v };
}
const attrs = t => 'class="' + t.cls.join(' ') + '"' + (t.style.length ? ' style="' + t.style.join('; ') + '"' : '');
function render() {
  const { outer, inner, v } = markup();
  screen.className = 'screen ' + outer.cls.join(' ');
  screen.style.cssText = outer.style.join(';');
  specimen.className = inner.cls.join(' ');
  specimen.style.cssText = inner.style.join(';');
  for (const k in v) form.querySelector('output[for=' + k + ']').value = v[k];
  const text = specimen.innerText.trim().split('\n').map(s => s.replace(/[<&]/g, c => c === '<' ? '&lt;' : '&amp;'));
  const code = '<div ' + attrs(outer) + '>\n  <h1 ' + attrs(inner) + '>' + text.join('<br>') + '</h1>\n</div>';
  $('markup-code').textContent = code;
  $('markup').dataset.copy = code;
}
form.addEventListener('input', render);
form.addEventListener('reset', () => setTimeout(() => {
  delete specimen.dataset.edited;
  specimen.innerText = opening['eva-genesis'];
  render();
}));
$('face').addEventListener('change', () => {
  if ('edited' in specimen.dataset) return;
  const row = document.querySelector('.sample.' + $('face').value);
  specimen.innerText = opening[$('face').value] || row.dataset.text;
  render();
});
specimen.addEventListener('input', () => { specimen.dataset.edited = ''; render(); });

render();
document.fonts.ready.then(fitAll);
addEventListener('resize', fitAll);
