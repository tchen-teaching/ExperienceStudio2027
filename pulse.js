const campus = document.querySelector('.campus');
const surface = campus.querySelector('.street-light');
const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');
const context = surface.getContext('2d');
const { width, height } = surface;
const cells = width * height;
const displacement = new Float32Array(cells);
const velocity = new Float32Array(cells);
const shade = context.createImageData(width, height);

// A translucent layer of the banner color shades the original sharp street lines.
context.fillStyle = getComputedStyle(campus.closest('.intro')).backgroundColor;
context.fillRect(0, 0, 1, 1);
const color = context.getImageData(0, 0, 1, 1).data;
context.clearRect(0, 0, 1, 1);
for (let i = 0; i < cells; i++) shade.data.set(color, i * 4);

let pointer, frame, lastTime, elapsed;
const step = 1000 / 60;

function simulate() {
  // Each point is pulled by its neighbors, its rest position and the pointer.
  // Retaining velocity lets an earlier touch travel through the surrounding mesh.
  let moving = false;
  for (let i = 0; i < cells; i++) {
    const x = i % width;
    const y = Math.floor(i / width);
    const value = displacement[i];
    const tension = (x ? displacement[i - 1] : value)
      + (x < width - 1 ? displacement[i + 1] : value)
      + (y ? displacement[i - width] : value)
      + (y < height - 1 ? displacement[i + width] : value) - 4 * value;
    const distance = pointer ? ((x - pointer.x) * pointer.aspect) ** 2 + (y - pointer.y) ** 2 : Infinity;
    const pressure = distance < 400 ? Math.exp(-distance / 65) : 0;
    velocity[i] = .91 * velocity[i] + .31 * tension + .022 * (pressure - value);
    if (Math.abs(velocity[i]) > .0003) moving = true;
  }
  for (let i = 0; i < cells; i++) displacement[i] += velocity[i];
  return moving;
}

function animate(now) {
  elapsed += Math.min(now - lastTime, 80);
  lastTime = now;
  let moving = true;
  while (elapsed >= step) {
    moving = simulate();
    elapsed -= step;
  }
  if (!moving && !pointer) return reset();
  for (let i = 0; i < cells; i++) shade.data[i * 4 + 3] = 122 - 94 * displacement[i];
  context.putImageData(shade, 0, 0);
  campus.classList.add('active');
  frame = moving ? requestAnimationFrame(animate) : null;
}

function wake() {
  if (frame) return;
  lastTime = performance.now();
  elapsed = step;
  frame = requestAnimationFrame(animate);
}

function reset() {
  cancelAnimationFrame(frame);
  frame = pointer = null;
  displacement.fill(0);
  velocity.fill(0);
  context.clearRect(0, 0, width, height);
  campus.classList.remove('active');
}

campus.addEventListener('pointermove', event => {
  if (event.pointerType === 'touch' || reducedMotion.matches) return;
  const rect = campus.getBoundingClientRect();
  pointer = {
    x: (event.clientX - rect.left) * width / rect.width - .5,
    y: (event.clientY - rect.top) * height / rect.height - .5,
    aspect: (rect.width / width) / (rect.height / height)
  };
  wake();
});

function release() {
  if (!pointer) return;
  pointer = null;
  wake();
}

campus.addEventListener('pointerleave', release);
campus.addEventListener('pointercancel', release);
reducedMotion.addEventListener('change', reset);
