"""Builds the user guide (guide/*.html) from its pages in guide-src/, wrapping each in the shared header, contents
and footer. Pictures: guide/img/light/<name>.png, with guide/img/dark/<name>.png shown instead in dark mode when there
is one. The pictures come from the app's scripts/guide-pictures/run.sh (in the AudioRoute repository).

In a page, write a picture as <shot name="recording" alt="What it shows">An optional caption</shot>.
Each page starts with <!-- title: Its title --> and, optionally, <!-- intro: One sentence under the title -->.
Usage: python3 tools/build_guide.py   (no other software needed)"""
import html, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SRC = os.path.join(ROOT, "guide-src")
OUT = os.path.join(ROOT, "guide")

# The order of the contents.
PAGES = [
    ("index", "Getting started"),
    ("recording", "Recording"),
    ("recordings", "Transcripts and people"),
    ("notes", "Notes"),
    ("screenshots", "Screenshots"),
    ("sharing", "Saving and sharing"),
    ("calendar", "Google accounts and calendars"),
    ("library", "Your library"),
    ("across", "Across your recordings"),
    ("people", "People and voices"),
    ("other-macs", "More than one Mac"),
    ("settings", "Settings"),
    ("help", "Updates and troubleshooting"),
    ("whats-new", "What's new"),
]

missing = []


def shot(match):
    attrs = dict(re.findall(r'(\w+)="([^"]*)"', match.group(1)))
    name, alt = attrs["name"], attrs.get("alt", "")
    caption = match.group(2).strip()
    light = f"img/light/{name}.png"
    dark = f"img/dark/{name}.png"
    if not os.path.exists(os.path.join(OUT, light)):
        missing.append(name)
        return f"<!-- picture “{name}” not taken yet -->"
    size = attrs.get("size", "")
    source = (f'<source srcset="{dark}" media="(prefers-color-scheme: dark)">'
              if os.path.exists(os.path.join(OUT, dark)) else "")
    figure = (f'<figure class="shot {size}"><a href="{light}" class="zoom"><picture>{source}'
              f'<img src="{light}" alt="{html.escape(alt)}" loading="lazy"></picture></a>')
    if caption:
        figure += f"<figcaption>{caption}</figcaption>"
    return figure + "</figure>"


def href(slug):
    return "./" if slug == "index" else slug + ".html"


def page(slug, title, body, intro):
    current = ' aria-current="page"'
    nav = "\n".join(f'<li><a href="{href(s)}"{current if s == slug else ""}>{html.escape(t)}</a></li>'
                    for s, t in PAGES)
    index = [s for s, _ in PAGES].index(slug)
    prev_link = next_link = ""
    if index > 0:
        s, t = PAGES[index - 1]
        prev_link = f'<a class="prev" href="{href(s)}">← {html.escape(t)}</a>'
    if index + 1 < len(PAGES):
        s, t = PAGES[index + 1]
        next_link = f'<a class="next" href="{s}.html">{html.escape(t)} →</a>'
    heading = "AudioRoute Guide" if slug == "index" else html.escape(title)
    lead = f'<p class="lead">{intro}</p>' if intro else ""
    return f"""<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} · AudioRoute Guide</title>
<link rel="stylesheet" href="style.css">
</head>
<body>
<header class="top">
  <a class="brand" href="../">AudioRoute</a>
  <span class="crumb"><a href="./">Guide</a></span>
  <button class="menu" aria-expanded="false" aria-controls="contents" onclick="var n=document.body.classList.toggle('open');this.setAttribute('aria-expanded',n)">Contents</button>
</header>
<div class="wrap">
<nav id="contents" aria-label="Guide contents"><ol>
{nav}
</ol></nav>
<main>
<h1>{heading}</h1>
{lead}
{body.strip()}
<footer class="pager">{prev_link}{next_link}</footer>
</main>
</div>
</body>
</html>
"""


def main():
    for slug, title in PAGES:
        path = os.path.join(SRC, slug + ".html")
        if not os.path.exists(path):
            print(f"missing page: {path}")
            continue
        text = open(path, encoding="utf-8").read()
        intro = re.search(r"<!--\s*intro:\s*(.*?)\s*-->", text, re.S)
        text = re.sub(r"<!--\s*(title|intro):.*?-->\s*", "", text, flags=re.S)
        text = re.sub(r"<shot\s+([^>]*)>(.*?)</shot>", shot, text, flags=re.S)
        with open(os.path.join(OUT, slug + ".html"), "w", encoding="utf-8") as f:
            f.write(page(slug, title, text, intro.group(1) if intro else ""))
    if missing:
        print("Pictures not taken yet: " + ", ".join(sorted(set(missing))))
    print(f"Built {len(PAGES)} pages in {OUT}")


main()
