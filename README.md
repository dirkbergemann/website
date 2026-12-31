# Personal website of Dirk Bergemann

A static site with no build step. GitHub Pages serves these files as they are.

- `index.html`: all text. To add a paper, copy one `<div class="pub">` block and edit it.
- `assets/style.css`: colors, type and layout
- `assets/triangle.js`: the interactive surplus triangle
- `working-papers.html`: working papers only. These also appear in `publications.html` with `data-type="w"`, so add or remove a working paper in both files.
- `co-authors.html`: made from `publications.html`. After changing papers there, run `python3 tools/build-coauthors.py`.
