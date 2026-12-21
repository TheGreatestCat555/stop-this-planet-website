# Stop This Planet — public website

Official manifesto and project information for Stop This Planet by ELSEVANE.
Canonical address: https://stopthisplanet.com/.

Buildless HTML, CSS and JavaScript. No package installation is needed. Serve this
directory with a static HTTP server to preview it. GitHub Pages publishes `main`
from the repository root. `CNAME` preserves the custom domain on later updates.

The website presents the manifesto and information. It has no checkout, account
login, customer records, analytics or advertising. Android 1.0.0 (40) was published
on December 16, 2026. The home page links to its Google Play listing; iOS is not
publicly released. Existing privacy and deletion services remain at their current
canonical locations and are linked from the website.

Manifesto text and translations come from the application canon. Source artwork,
CSS, icon and layout are original project material. System fonts are used; no
third-party images or font services are loaded. All rights reserved, ELSEVANE.

The Android link carries the non-personal campaign labels `stopthisplanet.com`,
`website`, and `android_launch` in the encoded Play referrer. These labels may be
reported in Play Console subject to attribution and reporting thresholds. No
visitor-level analytics or purchase attribution SDK is installed by this link.

Multilingual search pages: `manifesto-data.json` remains the sole text source.
Run `python tools/build_manifesto_locales.py` after changing approved source text;
`--check` verifies generated files. Twelve non-English translations are complete
static HTML at `/manifesto/{language}/`, with self canonicals, reciprocal hreflang
and normal language links. English remains at `/manifesto.html`; legacy `?lang=`
links redirect to the corresponding static page. No manifesto text is rewritten.
This enables crawling; it does not prove indexing, traffic or ranking.

Each reader has a separate Android link after the text. Its Play referrer uses
the same source and medium as the home page with campaign manifesto_read.
The generator owns these notes. They do not modify the manifesto or require
JavaScript. The app is optional and the complete text remains free.
