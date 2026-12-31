"""Copy the complete lists onto the front page. Run: python3 tools/build-home.py

publications.html, working-papers.html and students.html are the source. This script
puts their content into index.html, between the "built:" comments, one heading level lower.
"""
import pathlib, re

root = pathlib.Path(__file__).resolve().parent.parent
home = root / "index.html"
page = home.read_text(encoding="utf-8")

for name in ("publications", "working-papers", "students"):
    source = (root / f"{name}.html").read_text(encoding="utf-8")
    lede = re.search(r'<p class="lede">.*?</p>', source, re.S)[0]
    body = re.search(r'<main class="wrap pubs">\n(.*?)</main>', source, re.S)[1]
    body = re.sub(r"(</?h)([23])\b", lambda m: m[1] + str(int(m[2]) + 1), body)
    # links to pages whose content is on the front page stay on it
    lede = lede.replace('on the <a href="publications.html">publications page</a>', 'under <a href="#publications">Publications</a>')
    start, end = f"<!-- built: {name} -->\n", f"<!-- /built: {name} -->"
    before, rest = page.split(start)
    page = before + start + lede + "\n" + body + end + rest.split(end)[1]

home.write_text(page, encoding="utf-8")
print(page.count('class="entry"'), "papers in the lists,", page.count('<th scope="row">'), "former students and fellows")
