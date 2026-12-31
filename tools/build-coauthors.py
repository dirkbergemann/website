"""Rebuild co-authors.html from publications.html. Run: python3 tools/build-coauthors.py

Lists everyone who appears on at least MIN entries of publications.html.
"""
import collections, html, pathlib, re, unicodedata
from urllib.parse import quote

MIN = 2
SURNAMES = {"Renato Paes Leme": "Paes Leme"}  # surnames of more than one word
root = pathlib.Path(__file__).resolve().parent.parent
page = (root / "publications.html").read_text(encoding="utf-8")

count = collections.Counter()
for entry in re.findall(r'<li class="entry".*?</li>', page, re.S):
    line = html.unescape(re.sub(r"<[^>]+>", "", re.search(r"<p>(.*?)</p>", entry, re.S)[1]))
    m = re.match(r"with (.*?) · ", line)
    if m:
        count.update(a.strip() for a in re.split(r", and | and |, ", m[1]) if a.strip() != "et al.")

def key(name):
    s = SURNAMES.get(name, name.split()[-1]) + " " + name
    return "".join(c for c in unicodedata.normalize("NFD", s) if not unicodedata.combining(c)).lower()

rows = "".join(
    f'        <tr><th scope="row">{html.escape(a)}</th><td><a href="publications.html?q={quote(chr(34) + a + chr(34))}">{count[a]} joint works</a></td></tr>\n'
    for a in sorted((a for a in count if count[a] >= MIN), key=key))

nav = re.search(r"<nav .*?</nav>", page, re.S)[0].replace(' aria-current="page"', "")
footer = re.search(r"<footer>.*?</footer>", page, re.S)[0]
(root / "co-authors.html").write_text(f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Co-authors · Dirk Bergemann</title>
<meta name="description" content="Co-authors with whom Dirk Bergemann, Yale University, has written at least two papers or books, with links to the joint work.">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="assets/style.css">
</head>
<body>

{nav}

<header class="page-head" id="top">
  <div class="wrap">
    <h1>Co-authors</h1>
    <p class="lede">Co-authors of at least two papers or books, in alphabetical order. Each number opens the list of joint work.</p>
  </div>
</header>

<main class="wrap pubs">
    <table class="people coauthors">
      <thead><tr><th scope="col">Name</th><th scope="col">Joint work</th></tr></thead>
      <tbody>
{rows}      </tbody>
    </table>
</main>

{footer}

</body>
</html>
''', encoding="utf-8")
print(sum(v >= MIN for v in count.values()), "co-authors")
