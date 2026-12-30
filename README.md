# AI Thinking · J-Term 2027

Open `index.html` directly or serve this directory as a static site. The lab handouts are under `labs/index.html`. Students can print any handout from its header.

## Classroom preview

On this Mac, double-click `Preview.command` and keep the Terminal window open. Visit http://127.0.0.1:8027/ in the same browser for each page. Press Control-C in Terminal to stop the preview.

The countdown, group assignments and open or collapsed panel use course-scoped cookies for seven days. The timer stores its finish time so navigating, refreshing, or putting the laptop to sleep does not restart it. Open tabs in the same browser share changes. Opening an HTML file directly may prevent cookies from working across pages.

## Edit the site

Edit Markdown, then rebuild and refresh the browser. Each page has a Markdown file beside its generated HTML. The preview server serves the generated files as-is.

- `index.md` contains the course details and syllabus. Each `##` starts a section. Keep the existing `{#...}` anchors when renaming headings so links and styling continue to work.
- `ai-disclosure.md` uses the standard page layout. To add another page, copy it to a new filename in the root and link to the resulting `.html` file. Root Markdown files with YAML front matter are published, except `README.md`.
- Add a numeric `gradescope:` assignment ID to the YAML header of a lab or homework page to show its submission link. The course URL is set in `build.py`.
- Homework pages live in `hw/`. Edit the Markdown files and link them from the HW row in `events.yml` with `assignment: true` and a path such as `page: hw/feasibility-research.md`.
- `labs/index.md` introduces the automatically numbered list of labs.
- The `labs/*/index.md` files contain the handouts and their calendar entries.

To reserve blank space on a printed worksheet, put `{: .answer style="--answer-space: 3cm"}` immediately below a question without a blank line. Adjust the length for each question. The web layout stays unchanged.

Run this from the repository root with [uv](https://docs.astral.sh/uv/).

```sh
uv run build.py
```

Alternatively, run `python build.py` with Markdown, PyYAML and Playwright installed. The pinned versions are listed at the top of the script.

### Handout PDFs and Gradescope

The build uses installed Google Chrome through Playwright to print each handout and homework page to A4 in `pdfs/`. The **PDF** links on the handout and Labs list point to the same file. For Gradescope, upload that file as the assignment template so page breaks and answer areas match. If you change a worksheet after setting up Gradescope, check the page assignments again.

Commit `pdfs/` (including `manifest.json`) with the generated HTML and `schedule.js`. The build reuses saved PDFs when the HTML, stylesheets and fonts are unchanged. To force a fresh export of one handout, remove its generated PDF and rebuild.

## Public course site

GitHub Pages serves https://courses.chen.pw/ExperienceStudio2027/ directly from the root of this repository’s `main` branch. After editing Markdown, run `uv run build.py`, commit the source and generated files, then push to `main`. All tracked files, including speaker notes, are public.

The courses index lives in `tchen-teaching/tchen-teaching.github.io`. It links here and needs no update when you change course content.

For a separate copy without speaker notes or Markdown sources, run `uv run build.py --public-dir PATH` with a new or empty directory. This optional export is independent of GitHub Pages.

## Calendar and handouts

Add `finalized: true` beside `title` in a lab or lecture’s YAML header, or on an entry in `events.yml` for homework and other events. Rebuild to show a small ✓ beside the title in both calendar and list views, including on the published site. Omit the flag or set it to `false` to remove the mark.

Each lab or discussion has its own folder. Create `labs/agent-review/index.md` to build `labs/agent-review/index.html`. Keep images and other files alongside the Markdown. Here is an example using the open Thursday morning.

```markdown
---
title: Reviewing an agent’s work
direct: true
sessions:
  - date: 2027-01-14
    start: "09:00"
    end: "10:00"
    description: Compare the revision with the partner’s request.
---

Write the task here.

## What to bring back

Share one example that passed and one that failed.
```

Set the top-level `title` once. The calendar, popup, lab index and handout all use it. Each entry under `sessions` supplies the Shanghai date, times and optional popup description. For a multi-block lab, add another entry to the same list. An optional `topic` distinguishes the blocks under the shared title. Lab numbers follow the first session chronologically. Use plain text in metadata and Markdown in the body.

Set `direct: true` at the top level to link every calendar block straight to the handout. Omit it or set `direct: false` to show the description popup first.

Use `kind: discussion` (as in `labs/introductions/index.md`) or `kind: activity` for an unnumbered page.

Edit `events.yml` for meetings without handouts. Use `assignment: true` for the row below class. Assignments require a date and title and can omit both times. The first Monday runs from 1 to 4 pm. Other days run from 9 am to noon. The grid uses the start hours in `GRID_STARTS` in `build.py`. The build checks for overlaps and invalid dates or times.

## Lecture slides

Each `lectures/*/index.md` file builds to a Reveal.js presentation at the matching HTML address. Run the same build command as for the handouts. Add a `sessions` list to the lecture front matter with the date, start and end fields used by handouts. Each lecture session links directly to its deck on the calendar. Set `slides: next-token` in a handout’s front matter to link that deck from the handout and lab index.

Start a new deck by copying `templates/lecture.md` to `lectures/my-topic/index.md`. Use lowercase folder names with hyphens. The title and optional opening notes generate the cover. Separate slides with a line containing only `---`. A line containing `Note:` starts the speaker notes for that slide. Notes are included in the HTML, so anyone with the deck can read them.

- Plain Markdown works on standard slides. Put `{.question}`, `{.split}` or `{.figure}` on the first line of a slide for a discussion prompt, text with an image on the right, or a wide figure.
- Place images under `lectures/my-topic/images/` and reference them with `![Description](images/file.png)`. For the split layout, put one image in its own paragraph.
- Put `\pause` on its own line to reveal everything below it on the next advance. Each additional `\pause` starts a new group. For example, put one before a paragraph and its bullet list to reveal them together.
- For one bullet at a time, put `\pause` before each bullet. Inside an HTML layout, a pause reveals the following elements in that container only.
- An optional `index.js` in the lecture folder runs after the deck loads. The sampler in `lectures/next-token/index.js` demonstrates this.
- Use the arrow keys to advance, **F** for fullscreen, **Esc** for overview and **S** for presenter notes. Use the local preview server for speaker view. Reveal.js 5.2.1 and its notes plugin are bundled in `vendor/reveal/` with the MIT license.
- The shared layout lives in `templates/lecture.html.tpl` and `lecture.css`. Check longer slides in the browser for fit on the 16:9 canvas.

## Files

- `templates/*.html.tpl` hold the page layouts. The homepage template includes the calendar controls, map and footer. `calendar.js` renders the calendar and popups, and `pulse.js` animates the map.
- `style.css` and `lab.css` control page layout and printing. `class-tools.js` and `class-tools.css` provide the timer and group maker.
- All `.html` pages and `schedule.js` are generated. The original flat URLs redirect to the new folders. After renaming or removing a page, remove its obsolete HTML and redirect too.

Map data © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright). Lato and Vollkorn licenses are in `fonts/`.

Group icons are local SVGs generated with [Boring Avatars](https://boringavatars.com/) 2.0.4, Beam variant ([MIT license](avatars/LICENSE)). Each filename matches the student number.
