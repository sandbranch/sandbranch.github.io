"""What sandbranch.github.io lists, by area. tools/build.py reads the rest
(titles, descriptions, pictures, releases) from the projects themselves.

An item is a repository name, or a dict with "repo" and any of: title, sub,
desc, link (instead of the repository's main page), state (instead of the
release line). Use the dict form for forks, whose GitHub description is
upstream's, to say what our own changes are.
"""

SITE = "https://sandbranch.github.io/"
ORG = "sandbranch"
GH = "https://github.com/sandbranch/"


def fix14(repo, title, desc):
    """A fork whose inkscape-1.4 branch makes an extension work again."""
    return {"repo": repo, "title": title, "sub": "fixed for Inkscape 1.4", "desc": desc,
            "link": GH + repo + "/tree/inkscape-1.4", "state": "branch inkscape-1.4"}


AREAS = [
    {
        "slug": "gimp", "short": "GIMP", "accent": "#7a5c2e",
        "title": "Filters and plug-ins for GIMP 3",
        "desc": "Free, open-source GEGL filters and plug-ins for GIMP 3: non-destructive, 16-bit and float, "
                "plus GIMP 3 ports of BIMP, Lensfun, Liquid Rescale and Wavelet Denoise/Sharpen.",
        "intro": "New tools and old favourites for GIMP 3. Most work on 16-bit and floating point "
                 "images, and where it fits they are GEGL filters that stay editable in the layer's "
                 "filter list, with preview on the canvas.",
        "groups": [
            {"title": "Filters", "note": "GEGL operations: editable later, with on-canvas preview and split view.",
             "items": ["gegl-presence", "gegl-control-points", "gegl-adjustments", "gegl-equalizers",
                       "gegl-lut", "gegl-wavelet", "gegl-depth-blur", "gegl-underwater", "gegl-astro",
                       "gegl-photo-restore"]},
            {"title": "Plug-ins",
             "items": ["gimp-fusion", "gimp-save-for-web", "gimp-forensics", "gimp-auto-perspective",
                       "gimp-lqr-tng", "gimp-layerfx", "gimp-pixel-scale", "gimp-tileset-export",
                       "gimp-uv-tools", "gimp-blender-link"]},
            {"title": "Old favourites, ported to GIMP 3",
             "note": "Plug-ins whose authors have moved on, carried over to GIMP 3. Each release name "
                     "says it is the port, so it never looks like the original author's own release.",
             "items": ["gimp-bimp", "gimp-lensfun", "gimp-lqr", "gimp-wavelet-denoise",
                       "gimp-wavelet-sharpen"]},
            {"title": "For developers", "items": ["gimp-devtools"]},
        ],
    },
    {
        "slug": "inkscape", "short": "Inkscape", "accent": "#3b6e4f",
        "title": "Extensions for Inkscape",
        "desc": "Free Inkscape extensions: layered GIMP XCF export, an Inkscape and GIMP round trip, "
                "halftone for laser engraving, calibrated scale bars for micrographs, and fixes that make "
                "well-known extensions work in Inkscape 1.4.",
        "intro": "New extensions, and well-known ones that had stopped working in current Inkscape, "
                 "brought back with tests.",
        "groups": [
            {"title": "Extensions",
             "items": ["inkscape-xcf-export", "inkscape-gimp-link", "inkscape-halftone", "inkscape-scalebar",
                       "inkscape-svg2fcsketch", "inkscape-raytracing", "inkscape-jigsaw",
                       "inkscape-applytransforms"]},
            {"title": "Fixed for Inkscape 1.4",
             "note": "Other people's extensions, fixed on a branch of our fork, with tests.",
             "items": [
                 fix14("boxes", "Boxes.py in Inkscape",
                       "Boxes are inserted at their real size in any document unit, run with Inkscape's "
                       "own Python, and the TypeTray label file is fixed."),
                 fix14("svg2tikz", "svg2tikz",
                       "Export precision, colours, stroke scaling and text rotation fixed for Inkscape 1.4."),
                 fix14("DestructiveClip", "Destructive Clip",
                       "Clips like a real clip again, with curves, shapes and transforms."),
                 fix14("inkscape-paths2openscad", "Paths to OpenSCAD",
                       "Works in Inkscape 1.4 in mm, px and scaled documents, with the fixes from "
                       "MightyScape's copy and binary STL."),
                 fix14("inkscape-chain-paths", "Chain Paths",
                       "Loads in Inkscape 1.x again, keeps every curve when chaining, and chains "
                       "transformed paths by where they meet."),
                 fix14("inkscapeDimensions", "Dimensions",
                       "Right lengths and sizes in mm documents, with tests in real units."),
                 fix14("inkscapeCircuitSymbols", "Circuit Symbols",
                       "Symbols come out at the same real size in any document, with tests for every dialog page."),
                 fix14("inkscapeLogicGates", "Logic Gates",
                       "Gates come out at the same real size in any document, with tests for every dialog page."),
                 fix14("inkscapeMadeEasy", "inkscapeMadeEasy",
                       "The library under Circuit Symbols, Dimensions and Logic Gates: works without "
                       "TexText, arcs in real coordinates, units from the document's viewBox."),
                 fix14("Scientific-Inkscape", "Scientific Inkscape",
                       "Fixes to Scaler's Fixed mode, matplotlib minus signs, Favorite Markers and "
                       "mathtext glyphs."),
                 {"repo": "svg2shenzhen", "title": "svg2shenzhen", "sub": "fixed for current Inkscape and KiCad",
                  "desc": "Inkscape drawings to KiCad PCBs: builds with current compilers and exports for "
                          "current Inkscape and KiCad, with end-to-end tests.",
                  "state": "branch master"},
             ]},
            {"title": "For developers", "items": ["inkscape-devtools"]},
        ],
    },
    {
        "slug": "freecad", "short": "FreeCAD", "accent": "#8a3b2e",
        "title": "Workbenches for FreeCAD",
        "desc": "Open-source FreeCAD workbenches in development: timber frame joinery, log house corners, "
                "geodesic domes, tree houses, trailers and tiny houses on wheels, folding cartons, "
                "SketchUp-style push-pull and snap-fit checks.",
        "intro": "Workbenches and tools for making real things: timber, cardboard and plastic. "
                 "All of them are in development; there are no releases yet.",
        "groups": [
            {"title": "Workbenches and libraries",
             "items": [{"repo": r, "state": "in development"} for r in
                       ["FreeCAD-Mortise", "FreeCAD-Knut", "FreeCAD-Dome", "FreeCAD-Canopy",
                        "FreeCAD-Trailer", "FreeCAD-Paperfold",
                        "FreeCAD-Freehand", "FreeCAD-Snapcheck", "FreeCAD-Formrelax"]]},
        ],
    },
    {
        "slug": "terminal", "short": "Terminal", "accent": "#3d4f7a",
        "title": "Terminal and notebook tools",
        "desc": "Open-source tools for working in the terminal and in notebooks: jotter with Braille plots, "
                "a native Jupyter kernel for Giac, and a local LLM helper for notebook sessions.",
        "intro": "Notebooks and maths in the terminal.",
        "groups": [
            {"title": "Tools",
             "items": [
                 {"repo": "jotter", "title": "jotter", "sub": "our fork of the Jupyter notebook TUI",
                  "desc": "Plots drawn as Braille text, with real axes for Python, R, Octave and the "
                          "Wolfram Language, in terminals without graphics; user grammars for syntax "
                          "highlighting; tmux fixes.",
                  "state": "fork"},
                 "giac-kernel", "mathbuddy",
             ]},
        ],
    },
    {
        "slug": "nextcloud", "short": "Nextcloud", "accent": "#2d6f8a",
        "title": "Nextcloud",
        "desc": "Improvements for Nextcloud: a Roomy display mode for Nextcloud News, a grid density "
                "setting for the Android app, metric recipes for Nextcloud Cookbook, and desktop sticky notes "
                "that sync with Nextcloud Notes.",
        "intro": "Changes to Nextcloud apps we use every day.",
        "groups": [
            {"title": "Apps and changes",
             "items": [
                 {"repo": "nextcloud-news-roomy", "title": "Nextcloud News: Roomy mode",
                  "sub": "our branch of Nextcloud News",
                  "desc": "A roomy display mode with thumbnails, a mark-all-as-read button in the list "
                          "header and an unread articles dashboard widget.",
                  "link": GH + "nextcloud-news-roomy/tree/roomy-28.7", "state": "branch roomy-28.7"},
                 {"repo": "nextcloud-android-grid", "title": "Nextcloud for Android: grid density",
                  "sub": "our branch of the Android app",
                  "desc": "A grid density setting, and a grid whose column count follows the width it is given.",
                  "link": GH + "nextcloud-android-grid/tree/grid-density-setting",
                  "state": "branch grid-density-setting"},
                 "cookbook-metric",
                 "fastis",
             ]},
        ],
    },
    {
        "slug": "linux", "short": "Linux", "accent": "#5a5a5a",
        "title": "Linux on the desktop and on hardware",
        "desc": "Linux support for the ThinkPad X1 Tablet Gen 3 (fingerprint reader driver, S3 sleep, "
                "wake on open, rear camera, microphone research), a sticky-notes app and a GNOME Shell extension.",
        "intro": "Making a tablet work under Linux, piece by piece, and small things for the GNOME desktop.",
        "groups": [
            {"title": "ThinkPad X1 Tablet Gen 3",
             "items": ["x1-tablet-gen3-fingerprint", "x1-tablet-gen3-wake-on-press", "x1-tablet-gen3-s3-sleep",
                       "x1-tablet-gen3-wake-on-open", "x1-tablet-gen3-back-camera",
                       "x1-tablet-gen3-microphone"]},
            {"title": "GNOME", "items": ["fastis", "platter-gnome-shell-extension"]},
        ],
    },
    {
        "slug": "games", "short": "Games", "accent": "#6b3d7a",
        "title": "Games",
        "desc": "XQuest, Mark Mackey's 1994 DOS classic, ported to SDL2 and to Android.",
        "intro": "Keeping a classic alive.",
        "groups": [
            {"title": "XQuest", "items": ["xquest-sdl", "xquest-android"]},
        ],
    },
]
