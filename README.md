# Personal website of Dirk Bergemann

A static site with no build step. GitHub Pages serves these files as they are.

- `index.html`: the front page. Its complete lists of publications, working papers and students (between the `built:` comments) are copied from the three pages below. Edit those pages, then run `python3 tools/build-home.py`.
- `publications.html`, `working-papers.html`, `students.html`: the source of the lists
- `assets/style.css`: colors, type and layout
- `working-papers.html`: working papers only. These also appear in `publications.html` with `data-type="w"`, so add or remove a working paper in both files.
- `co-authors.html`: made from `publications.html`. After changing papers there, run `python3 tools/build-coauthors.py`.
