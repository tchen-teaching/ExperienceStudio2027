<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>$title · $course · NYU Shanghai</title>
  <link rel="stylesheet" href="${root}style.css">
  <link rel="stylesheet" href="${root}lab.css">
  <link rel="stylesheet" href="${root}class-tools.css">
  <script defer src="${root}class-tools.js"></script>
</head>
<body>
<header>
  <div class="wrap masthead">
    <div class="identity">
      <a class="brand" href="https://shanghai.nyu.edu/" aria-label="NYU Shanghai home"><img src="${root}nyush.svg" alt="NYU Shanghai"></a>
      <a class="course" href="${root}index.html">Experience Studio</a>
    </div>
    <nav><a href="${root}index.html#schedule">Schedule</a><a href="${root}labs/index.html">Labs</a><button onclick="window.print()">Print</button></nav>
  </div>
</header>
<main class="handout">
  <div class="print-heading">$course · $code &nbsp; &nbsp; Name __________________________ &nbsp; Partner __________________________</div>
  $content
</main>
</body>
</html>
