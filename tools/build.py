#!/usr/bin/env python3
"""Builds sandbranch.github.io: the front page, one page per area of work,
sitemap.xml and robots.txt.

    python3 tools/build.py      (needs network and the gh CLI)

What is listed is AREAS in tools/areas.py. Everything else is read from the
source when the site is built, so it cannot drift: a project page's own
<title>, description and picture; for a repository without a page, its
GitHub description; the latest release tag; the date of the last change.
Only public repositories are listed (the build stops on a private one).

Copyright 2026 David. SPDX-License-Identifier: GPL-3.0-or-later
"""
import html, json, re, subprocess, sys, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from areas import AREAS, SITE, ORG  # noqa: E402

e = html.escape


def gh(path, q):
    r = subprocess.run(["gh", "api", path, "-q", q], capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else ""


def meta(page, key):
    m = re.search(r'<meta (?:name|property)="%s" content="([^"]*)"' % re.escape(key), page)
    return html.unescape(m.group(1)) if m else ""


def info(item):
    if isinstance(item, str):
        item = {"repo": item}
    repo = item["repo"]
    rj = json.loads(gh(f"repos/{ORG}/{repo}", "{p: .private, d: .description, h: .homepage, "
                       "f: .fork, pushed: .pushed_at}") or "{}")
    if not rj:
        sys.exit(f"{repo}: not found on GitHub")
    if rj["p"]:
        sys.exit(f"{repo}: private, not listed")
    d = dict(repo=repo, gh=f"https://github.com/{ORG}/{repo}", fork=rj["f"],
             title=repo, sub="", desc=rj["d"] or "", image="", alt="", page=None,
             date=(rj["pushed"] or "")[:10])
    home = rj["h"] or ""
    if home.rstrip("/") == f"{SITE}{repo}":
        page = urllib.request.urlopen(f"{SITE}{repo}/", timeout=30).read().decode()
        t = html.unescape(re.search(r"<title>(.*?)</title>", page, re.S).group(1).strip())
        # the heading is always the repository name; the page's own title goes under it
        sub = t[len(repo) + 2:] if t.lower().startswith(repo.lower() + ": ") else t
        d.update(page=f"{SITE}{repo}/", sub=sub, desc=meta(page, "description"),
                 image=meta(page, "og:image"), alt=meta(page, "og:image:alt"))
        d["date"] = gh(f"repos/{ORG}/{repo}/commits/gh-pages", ".commit.committer.date")[:10] or d["date"]
    d["release"] = gh(f"repos/{ORG}/{repo}/releases/latest", ".tag_name")
    for k in ("title", "sub", "desc", "link", "state"):
        if k in item:
            d[k] = item[k]
    if "link" in item:
        d["gh"] = item["link"]
    return d


def state(d):
    if d.get("state"):
        return d["state"]
    if d["release"]:
        return f'<a href="{d["gh"]}/releases/latest">release {e(d["release"])}</a>'
    return "source only"


def entry(d):
    href = d["page"] or d["gh"]
    if d["image"].endswith((".png", ".jpg", ".jpeg", ".webp", ".gif")):
        img = f'<img src="{e(d["image"])}" alt="{e(d["alt"])}" loading="lazy" width="120" height="80">'
    else:
        img = '<span class="noimg" aria-hidden="true"></span>'
    links = []
    if d["page"]:
        links.append(f'<a href="{d["page"]}">project page</a>')
    links.append(f'<a href="{d["gh"]}">source</a>')
    return (f'<li><a class="thumb" href="{href}" tabindex="-1" aria-hidden="true">{img}</a><div>'
            f'<h3><a href="{href}">{e(d["title"])}</a></h3>'
            + (f'<p class="sub">{e(d["sub"])}</p>' if d["sub"] else "")
            + f'<p>{e(d["desc"])}</p>'
            + f'<p class="meta">{state(d)} · {" · ".join(links)}</p></div></li>')


def page(tpl, slug, title, desc, body, accent):
    canon = SITE + (f"{slug}/" if slug else "")
    nav = " ".join(
        (f'<a aria-current="page" href="{SITE}{a["slug"]}/">{e(a["short"])}</a>' if a["slug"] == slug
         else f'<a href="{SITE}{a["slug"]}/">{e(a["short"])}</a>') for a in AREAS)
    return (tpl.replace("@TITLE@", e(title)).replace("@DESC@", e(desc)).replace("@CANON@", canon)
               .replace("@NAV@", nav).replace("@BODY@", body).replace("@ACCENT@", accent))


def main():
    tpl = (ROOT / "tools" / "page.in.html").read_text()
    urls = [(SITE, None)]
    front = []
    for a in AREAS:
        parts, names, n = [], [], 0
        for g in a["groups"]:
            items = [info(i) for i in g["items"]]
            n += len(items)
            names += [i["title"] for i in items]
            parts.append(f'<section>\n<h2>{e(g["title"])}</h2>'
                         + (f'<p class="note">{g["note"]}</p>' if g.get("note") else "")
                         + '<ul class="list">\n' + "\n".join(entry(i) for i in items) + "\n</ul>\n</section>")
            urls += [(i["page"], i["date"]) for i in items if i["page"]]
        body = (f'<header class="area"><h1>{e(a["title"])}</h1><p>{a["intro"]}</p></header>\n'
                + "\n".join(parts))
        out = ROOT / a["slug"] / "index.html"
        out.parent.mkdir(exist_ok=True)
        out.write_text(page(tpl, a["slug"], f'{a["title"]} · sandbranch', a["desc"], body, a["accent"]))
        urls.append((f'{SITE}{a["slug"]}/', None))
        front.append(f'<li style="--accent:{a["accent"]}"><h2><a href="{a["slug"]}/">{e(a["title"])}</a></h2>'
                     f'<p>{a["intro"]}</p><p class="names">{e(", ".join(names[:8]))}'
                     + (f' and {n - 8} more' if n > 8 else "") + "</p></li>")
        print(f"{a['slug']}: {n}")
    intro = (ROOT / "tools" / "front.in.html").read_text()
    body = intro.replace("@AREAS@", '<ul class="areas">\n' + "\n".join(front) + "\n</ul>")
    (ROOT / "index.html").write_text(page(
        tpl, "", "sandbranch: open-source tools for GIMP 3, Inkscape, FreeCAD, the terminal and Linux",
        "Free, open-source work by sandbranch: filters and plug-ins for GIMP 3, Inkscape extensions, "
        "FreeCAD workbenches, terminal and notebook tools, Nextcloud improvements and Linux hardware support.",
        body, "#2d5a7b"))
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u, d in urls:
        sm.append(f"  <url><loc>{u}</loc>" + (f"<lastmod>{d}</lastmod>" if d else "") + "</url>")
    (ROOT / "sitemap.xml").write_text("\n".join(sm + ["</urlset>", ""]))
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n")
    (ROOT / ".nojekyll").write_text("")
    print(f"sitemap: {len(urls)} URLs")


main()
