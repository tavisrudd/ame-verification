'use strict';
const PUBLIC=false;
const get = id => document.getElementById(id);
const weight = get('weight');
const x = p => 55 + 272 * p;
const y = risk => 140 - 6000 * (risk - .15);
const two = p => p / 6 + (1 - p) * 5 / 32;
const mix = p => p * 3 / 20 + (1 - p) * 427 / 2560;
for (const [name, law] of [['two', two], ['mix', mix]]) {
  get(name).setAttribute('d', 'M55 ' + y(law(0)) + 'L327 ' + y(law(1)));
}
function update() {
  const numerator = Number(weight.value);
  const p = numerator / 209;
  const risk = Math.max(two(p), mix(p));
  const fraction = numerator + '/209';
  get('fraction').textContent = fraction;
  weight.setAttribute('aria-valuetext', fraction);
  get('cursor').setAttribute('d', 'M' + x(p) + ' 14V140');
  get('point').setAttribute('cx', x(p));
  get('point').setAttribute('cy', y(risk));
  const explanation = numerator === 81 ? 'Both laws give exactly 67/418, the minimum worst-case miss.'
    : numerator < 81 ? 'The mixture of one and three errors gives the higher risk.' : 'Two errors give the higher risk.';
  get('risk').textContent = 'Worst miss ≈ ' + (100 * risk).toFixed(3) + '%. ' + explanation;
}
weight.oninput = update;
get('best').onclick = () => { weight.value = 81; update(); };
update();
if (PUBLIC) {
  try {
    const theme = parent.document.documentElement.dataset.theme;
    if (theme) document.documentElement.dataset.theme = theme;
  } catch {
    // An embedded standalone figure can have a cross-origin parent.
  }
  document.getElementById('proof').href = '../../read/#ex:orthogonal';
  if (new URLSearchParams(location.search).has('embed')) {
    document.body.classList.add('embed');
    new ResizeObserver(() => parent.postMessage(
      {plateHeight: document.body.offsetHeight}, location.origin
    )).observe(document.querySelector('main'));
  }
}
