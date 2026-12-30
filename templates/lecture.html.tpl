<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>$title · $course</title>
  <link rel="stylesheet" href="../../vendor/reveal/reveal.css">
  <link rel="stylesheet" href="../../lecture.css">
</head>
<body>
<div class="reveal">
  <div class="slides">
    <section class="cover" data-background-color="#d32f4e">
      <div class="page">
        <a class="brand" href="https://shanghai.nyu.edu/"><img src="../../nyush.svg" alt="NYU Shanghai"></a>
        <a class="course" href="../../index.html">$course <em>$subtitle</em><span class="term">$term</span></a>
        <h1>$title</h1>
      </div>
$notes
    </section>
    $content
  </div>
</div>
<script src="../../vendor/reveal/reveal.js"></script>
<script src="../../vendor/reveal/notes.js"></script>
<script>
// Give each group a shared Reveal step without changing the slide layout.
for (const page of document.querySelectorAll('.slides .page')) {
  page.querySelectorAll('[data-pause]').forEach((pause, step) => {
    let block = pause.nextElementSibling;
    while (block && !block.hasAttribute('data-pause')) {
      block.classList.add('fragment');
      block.dataset.fragmentIndex = step;
      block = block.nextElementSibling;
    }
    pause.remove();
  });
}
Reveal.initialize({
  width: 1280, height: 720, margin: 0, center: false, hash: true,
  transition: 'none', backgroundTransition: 'none', controls: false,
  slideNumber: 'c/t', plugins: [RevealNotes]
});
window.addEventListener('keydown', event => {
  if (event.key !== 'Escape' || !Reveal.isOverview() ||
      document.querySelector('.reveal .overlay, dialog[open]')) return;
  event.preventDefault();
  event.stopPropagation();
  if (!event.repeat) location.assign('../../index.html');
}, true);
</script>
$script
</body>
</html>
