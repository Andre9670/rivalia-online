# Leaflet 1.9.4 (vendored)

`leaflet.js` and `leaflet.css` are the unmodified files of Leaflet 1.9.4 (BSD-2-Clause, (c) 2010-2023 Vladimir Agafonkin,
(c) 2010-2011 CloudMade; the licence header is kept at the top of `leaflet.js`). `build_html.py` embeds them in the INLINE build
so the published `map/index.html` does not depend on a CDN (an unreachable unpkg.com used to leave a page without a map).

SHA-256 (identical from unpkg.com and cdn.jsdelivr.net, equal to Leaflet's published SRI values):
- leaflet.js  `sha256-20nQCchB9co0qIjJZRGuk2/Z9VM+kNiyxNV1lvTlZBo=`
- leaflet.css `sha256-p4NxAoJBhIIN+hmNHrzRCf9tD/miZyoHS5obTRR9BMY=`

To upgrade: download both files of the new version from unpkg, check them against a second source, update the tags in
`build_html.py` (`LEAFLET_*_TAG`) and this note.
