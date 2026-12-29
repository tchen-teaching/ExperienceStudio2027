<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>$title $subtitle — $term</title>
  <link rel="preload" href="fonts/lato-900-normal.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="fonts/vollkorn-400-italic.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="style.css">
  <script defer src="schedule.js"></script>
  <script defer src="calendar.js"></script>
  <script defer src="pulse.js"></script>
  <link rel="stylesheet" href="class-tools.css">
  <script defer src="class-tools.js"></script>
</head>
<body>
<header>
  <div class="wrap masthead">
    <div class="identity">
      <a class="brand" href="https://shanghai.nyu.edu/" aria-label="NYU Shanghai home"><img src="nyush.svg" alt="NYU Shanghai"></a>
      <a class="course" href="index.html">Experience Studio</a>
    </div>
    <nav><a href="#schedule">Schedule</a><a href="labs/index.html">Labs</a><a href="$gradescope">Gradescope</a><a href="#about">Course info</a></nav>
  </div>
</header>
<main>
  <section class="intro" aria-labelledby="title">
    <div class="map">
      <div class="campus">
        <img class="streets" src="qiantan.svg" alt="">
        <canvas class="street-light" width="96" height="52" aria-hidden="true"></canvas>
      </div>
      <a class="credit" title="Map data © OpenStreetMap contributors" href="https://www.openstreetmap.org/copyright">© OpenStreetMap</a>
    </div>
    <div class="wrap hero">
      <div>
        <div class="term">$code &nbsp; / &nbsp; $term</div>
        <h1 id="title"><span>$title</span> <em>$subtitle</em></h1>
      </div>
    </div>
  </section>
  <section class="wrap" id="schedule" aria-labelledby="month">
    <div class="row toolbar">
      <h2 id="month">$month</h2>
      <div class="zone">
        <svg width="16" height="16" viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="10" r="8"/><path d="M10 5v5l3 2"/></svg>
        $timezone (UTC+8)
      </div>
      <div class="views" role="group" aria-label="Schedule view">
        <button aria-label="Calendar view" title="Calendar view" aria-pressed="true">
          <svg viewBox="0 0 20 20"><rect x="2" y="4" width="16" height="14" rx="1.5"/><path d="M6 2v4m8-4v4M2 9h16M7 9v9m6-9v9"/></svg>
        </button>
        <button aria-label="List view" title="List view" aria-pressed="false">
          <svg viewBox="0 0 20 20"><path d="M7 5h11M7 10h11M7 15h11M2 5h1M2 10h1M2 15h1"/></svg>
        </button>
      </div>
    </div>
    <div id="weeks"></div>
    <noscript>Enable JavaScript to view the course calendar.</noscript>
  </section>
  <div class="wrap" id="about">
    $content
  </div>
</main>
<footer class="wrap row">
  <span>NYU Shanghai · $term</span>
  <a href="mailto:$email">$email</a>
  <nav><a href="ai-disclosure.html">AI Disclosure</a><a href="https://courses.chen.pw">All courses ↗</a><a href="https://research.chen.pw/">Tyler Chen ↗</a></nav>
</footer>
<dialog aria-labelledby="activity" aria-describedby="details">
  <article>
    <form method="dialog"><button aria-label="Close" autofocus>×</button></form>
    <h2 id="activity"></h2>
    <div id="when"></div>
    <p id="details"></p>
    <a id="lab-link" hidden>Open handout →</a>
  </article>
</dialog>
</body>
</html>
