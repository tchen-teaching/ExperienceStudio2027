const toggle = document.querySelector('#toggle-history');
const turn = document.querySelector('#turn-one');

function showTurn(visible) {
  turn.hidden = !visible;
  toggle.setAttribute('aria-expanded', String(visible));
  toggle.textContent = visible ? 'Hide first turn' : 'Show first turn';
}

toggle.onclick = () => showTurn(turn.hidden);
Reveal.on('slidechanged', () => showTurn(true));

// Keep Reveal's arrow shortcuts from taking over the two sliders.
function slider(id, update) {
  const control = document.getElementById(id);
  control.addEventListener('keydown', event => {
    if (['ArrowLeft', 'ArrowRight', 'ArrowUp', 'ArrowDown', 'Home', 'End'].includes(event.key)) {
      event.stopPropagation();
    }
  });
  const render = () => {
    const fraction = (control.valueAsNumber - Number(control.min)) / (control.max - control.min);
    control.style.setProperty('--filled', fraction * 100 + '%');
    update(control, fraction);
  };
  control.oninput = render;
  render();
  return control;
}

const tokens = slider('used-tokens', (control, fraction) => {
  const used = control.valueAsNumber;
  const capacity = Number(control.max);
  const format = n => n.toLocaleString('en-US');
  document.querySelector('#percent-used').textContent = Math.round(fraction * 100) + '%';
  document.querySelector('#token-usage').textContent = format(used) + ' of ' + format(capacity) + ' tokens';
  document.querySelector('#remaining').textContent = format(capacity - used) + ' tokens left';
});
document.querySelector('#reset-window').onclick = () => {
  tokens.value = tokens.defaultValue;
  tokens.oninput();
};

const curve = document.querySelector('#accuracy-curve');
slider('doc-position', (control, fraction) => {
  // Find the point by horizontal position, independent of the curve's arc length.
  const x = 20 + fraction * 500;
  let low = 0, high = curve.getTotalLength();
  for (let i = 0; i < 16; i++) {
    const mid = (low + high) / 2;
    if (curve.getPointAtLength(mid).x < x) low = mid;
    else high = mid;
  }
  const { y } = curve.getPointAtLength(high);
  document.querySelector('#doc-point').setAttribute('cx', x);
  document.querySelector('#doc-point').setAttribute('cy', y);
  document.querySelector('#doc-guide').setAttribute('d', `M${x} ${y}V277`);
  control.nextElementSibling.textContent = 'Answer in document ' + control.value + ' of ' + control.max;
});

const heatmap = document.querySelector('.heatmap img');
const zoom = document.createElement('button');
zoom.className = 'zoom-chart';
zoom.setAttribute('aria-label', 'Enlarge retrieval chart');
heatmap.replaceWith(zoom);
zoom.append(heatmap);
const viewer = document.createElement('dialog');
viewer.className = 'chart-viewer';
viewer.setAttribute('aria-label', 'Retrieval chart. Click or press Escape to close.');
viewer.append(heatmap.cloneNode());
document.body.append(viewer);
zoom.onclick = () => viewer.showModal();
viewer.onclick = () => viewer.close();
viewer.onkeydown = event => event.stopPropagation();
Reveal.on('slidechanged', () => viewer.close());
