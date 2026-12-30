# /// script
# requires-python = ">=3.9"
# dependencies = ["Markdown==3.10.2", "PyYAML==6.0.3"]
# ///
"""Build all course pages and the calendar. Run with uv run build.py."""
import argparse
from datetime import date
from html import escape
import json
from pathlib import Path
from shutil import copyfile
import re
from string import Template
from xml.etree import ElementTree as ET

import markdown
import yaml

ROOT = Path(__file__).resolve().parent
LABS = ROOT / 'labs'
TEMPLATES = ROOT / 'templates'
EXTENSIONS = ['tables', 'fenced_code', 'attr_list']


GRADESCOPE = 'https://www.gradescope.com/courses/1469417'


def submission_link(meta):
    assignment = meta.get('gradescope')
    if assignment is None:
        return ''
    if not re.fullmatch(r'[0-9]+', assignment):
        raise ValueError(f"{meta['title']}: expected a numeric Gradescope assignment ID")
    return (f'<a class="submission-link" href="{GRADESCOPE}/assignments/{assignment}">'
            'Submit on Gradescope</a>')


def read_yaml(text):
    # Dates and times stay literal, even if the author omits quotes.
    return yaml.load(text, Loader=yaml.BaseLoader)


# Shanghai hours for the start of each day's three-hour class block.
GRID_STARTS = {d: 13 if d == 4 else 9 for d in range(4, 16) if date(2027, 1, d).weekday() < 5}


def calendar_entry(event, metadata):
    finalized = metadata.get('finalized', 'false')
    if finalized not in ('true', 'false'):
        raise ValueError(f'{event[3]}: finalized must be true or false')
    if finalized == 'true':
        # Entries without a link omit the URL, topic and direct-link flag.
        return event + [None] * (8 - len(event)) + [True]
    return event


def sessions(rows, source, page_title=None):
    if not isinstance(rows, list) or not rows:
        raise ValueError(f'{source}: expected at least one session')
    for row in rows:
        if page_title:
            if 'title' in row:
                raise ValueError(f'{source}: set title once at the top. Use topic for a session label.')
            row = dict(row, title=page_title)
        for key in ('date', 'title'):
            if not isinstance(row.get(key), str) or not row[key].strip():
                raise ValueError(f'{source}: missing {key}')
        day = date.fromisoformat(row['date'])
        if not (date(2027, 1, 4) <= day <= date(2027, 1, 15)) or day.weekday() > 4:
            raise ValueError(f'{source}: {day} is outside the course weekdays')
        assignment = row.get('assignment') == 'true'
        start, end = row.get('start', ''), row.get('end', '')
        if assignment and not start and not end:
            yield [day.day, '', '', row['title'], row.get('description', '')]
            continue
        if not all(re.fullmatch(r'(?:[01]\d|2[0-3]):[0-5]\d', t) for t in (start, end)):
            raise ValueError(f'{source}: use HH:MM in 24-hour time')
        first_hour = GRID_STARTS[day.day]
        if end <= start or (not assignment and not first_hour <= int(start[:2]) < first_hour + 3):
            raise ValueError(f'{source}: invalid interval for class block {start}–{end}')
        event = [day.day, start, end, row['title'], row.get('description', '')]
        if page_title:
            event.extend([source.with_suffix('.html').relative_to(ROOT).as_posix(), row.get('topic', '')])
        yield event


def read_page(path):
    text = path.read_text(encoding='utf8')
    if not text.startswith('---\n'):
        raise ValueError(f'{path}: expected YAML front matter')
    header, separator, body = text[4:].partition('\n---\n')
    meta = read_yaml(header)
    if not separator or not isinstance(meta, dict) or not meta.get('title'):
        raise ValueError(f'{path}: expected front matter with a title')
    return meta, body.strip()


def render(layout, **values):
    template = (TEMPLATES / f'{layout}.html.tpl').read_text(encoding='utf8')
    return Template(template).substitute(values)


class CourseSections(markdown.treeprocessors.Treeprocessor):
    """Group each level-two heading and its content into the two-column layout."""
    def __init__(self, md, credits):
        super().__init__(md)
        self.credits = credits

    def run(self, root):
        blocks = list(root)
        root[:] = []
        column = root
        for block in blocks:
            if block.tag != 'h2':
                column.append(block)
                continue
            anchor = block.get('id')
            section = ET.SubElement(root, 'section', {'aria-labelledby': anchor})
            if anchor == 'policies-title':
                section.set('id', 'policies')
            if anchor == 'description':
                heading = ET.SubElement(section, 'div')
                heading.append(block)
                ET.SubElement(heading, 'p', {'class': 'credits'}).text = self.credits
            else:
                section.append(block)
            column = ET.SubElement(section, 'div')


def lecture(path, course, meta, body, public):
    title = escape(meta['title'])
    slides = []
    def notes(text):
        if public:
            return ''
        return '<aside class="notes">' + markdown.markdown(text) + '</aside>' if text else ''

    for block in re.split(r'^---[ \t]*$', body, flags=re.M):
        text, _, cue = block.strip().partition('\nNote:')
        layout = 'standard'
        if text.startswith('{.'):
            marker, _, text = text.partition('\n')
            if marker not in ('{.question}', '{.split}', '{.figure}'):
                raise ValueError(f'{path}: unknown slide layout {marker}')
            layout = marker[2:-1]
        html = markdown.markdown(text.strip(), extensions=EXTENSIONS)
        slides.append(f'<section class="{layout}"><div class="page">{html}</div>{notes(cue)}</section>')

    script = ''
    if path.with_suffix('.js').exists():
        script = f'<script src="{path.stem}.js"></script>'
    return render('lecture', title=title, course=course['title'],
                  subtitle=course['subtitle'], term=course['term'], script=script,
                  notes=notes(meta.get('opening', '')), content='\n'.join(slides))


def entries(directory):
    for path in directory.glob('*/index.md'):
        if not re.fullmatch('[a-z0-9-]+', path.parent.name):
            raise ValueError(f'{path}: use a lowercase folder name')
        yield path


def build(output=ROOT):
    public = output != ROOT
    output.mkdir(parents=True, exist_ok=True)
    if public:
        # Copy only student resources. Never publish the source tree or instructor notes.
        assets = ['nyush.svg', 'qiantan.svg', 'calendar.js', 'class-tools.js', 'pulse.js',
                  'style.css', 'lab.css', 'lecture.css', 'class-tools.css',
                  'fonts/*.woff2', 'fonts/*LICENSE', 'avatars/*.svg', 'avatars/LICENSE',
                  'vendor/reveal/*.css', 'vendor/reveal/*.js', 'vendor/reveal/LICENSE',
                  'lectures/*/index.js', 'lectures/*/images/*.svg',
                  'lectures/next-token/images/shannon.png', 'labs/next-token/tokenizers.ipynb',
                  'labs/next-token/qwen.ipynb']
        for pattern in assets:
            for source in ROOT.glob(pattern):
                target = output / source.relative_to(ROOT)
                target.parent.mkdir(parents=True, exist_ok=True)
                copyfile(source, target)

    home, body = read_page(ROOT / 'index.md')
    md = markdown.Markdown(extensions=EXTENSIONS + ['toc'])
    sections = CourseSections(md, home['code'] + ' · ' + home['credits'])
    md.treeprocessors.register(sections, 'course-sections', 1)
    course = {key: escape(value) for key, value in home.items()}
    pages = {ROOT / 'index.md': render('home', **course, gradescope=GRADESCOPE, content=md.convert(body))}
    shared = dict(course=course['title'], code=course['code'], term=course['term'])

    for path in [*ROOT.glob('*.md'), *ROOT.glob('hw/*.md')]:
        if path.name in ('README.md', 'index.md') or not path.read_text(encoding='utf8').startswith('---\n'):
            continue
        meta, body = read_page(path)
        pages[path] = render('page', **shared, submission=submission_link(meta), title=escape(meta['title']),
                             root='' if path.parent == ROOT else '../',
                             content=markdown.markdown(body, extensions=EXTENSIONS))

    rows = read_yaml((ROOT / 'events.yml').read_text(encoding='utf8'))
    events, assignments = [], []
    for row in rows:
        target = assignments if row.get('assignment') == 'true' else events
        for event in sessions([row], 'events.yml'):
            if 'url' in row:
                if 'page' in row or not row['url'].startswith('https://'):
                    raise ValueError('events.yml: use either a local page or an HTTPS URL')
                event.extend([row['url'], '', True])
            elif 'page' in row:
                source, sep, fragment = row['page'].partition('#')
                href = Path(source).with_suffix('.html').as_posix()
                event.extend([href + sep + fragment, '', True])
            target.append(calendar_entry(event, row))
    lectures = {}
    for path in entries(ROOT / 'lectures'):
        lectures[path.parent.name] = path
        meta, body = read_page(path)
        pages[path] = lecture(path, course, meta, body, public)
        if 'sessions' in meta:
            for row in sessions(meta['sessions'], path, meta['title']):
                events.append(calendar_entry(row + [True], meta))

    index = LABS / 'index.md'
    handouts = []
    for path in entries(LABS):
        meta, body = read_page(path)
        if not body:
            raise ValueError(f'{path}: missing handout instructions')
        rows = sorted(sessions(meta.get('sessions'), path, meta['title']))
        direct = meta.get('direct', 'false')
        if direct not in ('true', 'false'):
            raise ValueError(f'{path}: direct must be true or false')
        events.extend(calendar_entry(row + [direct == 'true'], meta) for row in rows)
        kind = meta.get('kind', 'lab')
        if kind not in ('lab', 'activity', 'discussion'):
            raise ValueError(f'{path}: expected kind lab, activity or discussion')
        slides = meta.get('slides')
        if slides and slides not in lectures:
            raise ValueError(f'{path}: unknown lecture {slides}')
        handouts.append((rows, path, meta['title'], body, kind, slides, submission_link(meta)))

    events.sort()
    for a, b in zip(events, events[1:]):
        if a[0] == b[0] and a[2] > b[1]:
            raise ValueError(f'Overlapping sessions on Jan {a[0]}: {a[3]} and {b[3]}')

    links = []
    for rows, path, title, body, kind, slides, submission in sorted(handouts):
        filename = path.with_suffix('.html').relative_to(LABS).as_posix()
        times = []
        for day, start, end, _, _, _, topic in rows:
            weekday = date(2027, 1, day).strftime('%a')
            label = f' · {escape(topic)}' if topic else ''
            times.append(f'{weekday}, Jan {day} · {start}–{end}{label}')
        subtitle = '<br>'.join(times)
        tag = 'Discussion' if kind == 'discussion' else 'Class activity'
        def slide_link(root):
            if not slides:
                return ''
            return f'<a class="slides-link" href="{root}lectures/{slides}/index.html">Lecture slides</a>'
        if kind == 'lab':
            tag = f'Lab {len(links) + 1}'
            links.append(f'<li><a href="{filename}">{tag} · {escape(title)}</a><div>{subtitle}</div>{slide_link("../")}{submission}</li>')
        instructions = markdown.markdown(body, extensions=EXTENSIONS)
        instructions_class = 'instructions numbered-lab' if kind == 'lab' else 'instructions'
        pages[path] = render('lab', **shared, root='../../', title=escape(title), content=f"""
      <div class="lab-tag">{tag} · {course['term']}</div>
      <h1>{escape(title)}</h1>
      <div class="session-times">{subtitle} · {course['timezone']}</div>{slide_link("../../")}{submission}
      <div class="{instructions_class}">{instructions}</div>""".strip())

    meta, body = read_page(index)
    title = escape(meta['title'])
    intro = markdown.markdown(body, extensions=EXTENSIONS)
    lab_list = '<ol class="lab-list">' + '\n'.join(links) + '</ol>'
    pages[index] = render('lab', **shared, root='../', title=title, content=f'<h1>{title}</h1>{intro}{lab_list}')

    # Validate links once the handouts have also been rendered.
    for row in rows:
        if 'page' in row:
            source, _, fragment = row['page'].partition('#')
            page = ROOT / source
            if page not in pages or (fragment and f'id="{fragment}"' not in pages[page]):
                raise ValueError(f"events.yml: unknown page or section {row['page']}")

    for source, html in pages.items():
        notice = f'<!-- Generated by build.py. Edit {source.relative_to(ROOT)}. -->'
        html = html.replace('<!doctype html>', '<!doctype html>\n' + notice, 1)
        page = output / source.relative_to(ROOT).with_suffix('.html')
        page.parent.mkdir(parents=True, exist_ok=True)
        page.write_text(html, encoding='utf8')
    # Preserve bookmarks from the former OpenCode lab name and flat layout.
    redirects = {
        Path('labs/command-line.html'): 'opencode/index.html',
        Path('labs/command-line/index.html'): '../opencode/index.html',
    }
    for path in pages:
        if path.parent.parent not in (LABS, ROOT / 'lectures'):
            continue
        slug = path.parent.name if path.stem == 'index' else path.stem
        if slug == 'index':
            continue
        old = path.parent.parent / (slug + '.html')
        target = path.with_suffix('.html').relative_to(old.parent).as_posix()
        redirects[old.relative_to(ROOT)] = target
    for old, target in redirects.items():
        (output / old).parent.mkdir(parents=True, exist_ok=True)
        (output / old).write_text(f"""<!doctype html>
<meta charset="utf-8">
<title>Course material</title>
<script>location.replace("{target}" + location.search + location.hash)</script>
<noscript><meta http-equiv="refresh" content="0;url={target}"></noscript>
<a href="{target}">Continue to course material</a>
""", encoding='utf8')
    data = json.dumps(events, ensure_ascii=False, indent=2)
    (output / 'schedule.js').write_text(
        '// Generated by build.py from events.yml, lectures/*/index.md and labs/*/index.md.\nconst activities = ' + data + ';\n'
        + 'const gridStarts = ' + json.dumps(GRID_STARTS) + ';\n'
        + 'const assignments = ' + json.dumps(assignments, ensure_ascii=False, indent=2) + ';\n',
        encoding='utf8')
    print(f'Built {len(pages)} pages and {len(events) + len(assignments)} calendar entries.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--public-dir', type=Path, help='Export the student site into an empty directory')
    args = parser.parse_args()
    if args.public_dir and args.public_dir.exists() and any(args.public_dir.iterdir()):
        parser.error('Use an empty directory for the public build')
    build(args.public_dir.resolve() if args.public_dir else ROOT)
