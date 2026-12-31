"""Rebuild co-authors.html from publications.html. Run: python3 tools/build-coauthors.py

Lists everyone who appears on at least MIN entries of publications.html.
"""
import collections, html, pathlib, re, unicodedata
from urllib.parse import quote

MIN = 2
SURNAMES = {"Renato Paes Leme": "Paes Leme"}  # surnames of more than one word
# Homepages, checked December 2026. A name that is not here is shown without a link.
LINKS = {
    "Marek Bojko": "https://economics.yale.edu/people/marek-bojko",
    "Alessandro Bonatti": "https://mitmgmtfaculty.mit.edu/abonatti",
    "Benjamin Brooks": "https://www.benjaminbrooks.net/",
    "Yang Cai": "https://www.cs.yale.edu/homes/cai",
    "Francisco Castro": "https://fcocastro.github.io/",
    "Paul Dütting": "https://paulduetting.com/",
    "Tan Gan": "https://sites.google.com/view/tangan/home",
    "Soheil Ghili": "https://sites.google.com/view/soheil-ghili",
    "Ulrich Hege": "https://www.tse-fr.eu/people/ulrich-hege",
    "Tibor Heumann": "https://sites.google.com/site/tiborheumann/home",
    "Chuanhao Li": "https://www.chuanhao-li.com/",
    "Nitzan Mekel-Bobrov": "https://sloanreview.mit.edu/panelist/nitzan-mekel-bobrov",
    "Stephen Morris": "https://economics.mit.edu/people/faculty/stephen-morris",
    "Renato Paes Leme": "https://renatoppl.com/",
    "Karl Schlag": "https://homepage.univie.ac.at/karl.schlag/",
    "Ji Shen": "https://en.gsm.pku.edu.cn/faculty/jishen/",
    "Scott Shenker": "https://www2.eecs.berkeley.edu/Faculty/Homepages/shenker.html",
    "Alex Smolin": "https://alexsmolin.com/",
    "Philipp Strack": "https://www.philippstrack.com/",
    "Satoru Takahashi": "https://www.e.u-tokyo.ac.jp/fservice/faculty/takahashisatoru/takahashisatoru-e/takahashisatoru01-e.html",
    "Juuso Välimäki": "https://www.aalto.fi/en/people/juuso-valimaki",
    "Michael C. Wang": "https://michaelc.wang/",
    "Gabriel Weintraub": "https://sites.google.com/view/gabriel-weintraub-webpage",
    "Nicholas Wu": "https://nwu.io/",
    "Haifeng Xu": "https://www.haifeng-xu.com/",
    "Zhuoran Yang": "https://zhuoranyang.github.io/",
    "Edmund Yeh": "https://coe.northeastern.edu/people/yeh-edmund",
    "Fengzhuo Zhang": "https://fengzhuozhang.github.io/",
    "Song Zuo": "https://research.google/people/SongZuo/",
}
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

def name(a):
    return f'<a href="{html.escape(LINKS[a])}">{html.escape(a)}</a>' if a in LINKS else html.escape(a)

listed = sorted((a for a in count if count[a] >= MIN), key=key)
rows = "".join(
    f'        <tr><th scope="row">{name(a)}</th><td><a href="publications.html?q={quote(chr(34) + a + chr(34))}" aria-label="Joint works with {html.escape(a)}">Joint works</a></td></tr>\n'
    for a in listed)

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
    <p class="lede">Co-authors of at least two papers or books, in alphabetical order.</p>
  </div>
</header>

<main class="wrap pubs">
    <table class="people coauthors">
      <tbody>
{rows}      </tbody>
    </table>
</main>

{footer}

</body>
</html>
''', encoding="utf-8")
print(len(listed), "co-authors; no homepage:", [a for a in listed if a not in LINKS])
print("in LINKS but not listed:", sorted(set(LINKS) - set(listed)))
