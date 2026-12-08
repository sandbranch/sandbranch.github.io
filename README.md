# sandbranch.github.io

The front page of sandbranch: one page per area of work (GIMP, Inkscape,
FreeCAD, terminal, Nextcloud, Linux, games), linking to each project's own
page or repository, plus `sitemap.xml` and `robots.txt` for search engines.

The list lives in `tools/areas.py`. Titles, descriptions, pictures and
release tags are read from the projects themselves when the site is built:

    python3 tools/build.py      # needs network and the gh CLI

Then commit the generated `index.html`, `*/index.html`, `sitemap.xml` and
`robots.txt`. Add a repository to `tools/areas.py` when it gets a page or
becomes worth showing; private repositories are refused by the build.
