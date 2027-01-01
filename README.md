# Platonic Solids

A platonic solid viewer in three.js: the item inspect screen of a video
game inventory, styled like an artist's portfolio index.

**Live: https://psv.poroq.com**

Five glass crystals, one per classical element: tetrahedron (fire), cube
(earth), octahedron (air), dodecahedron (aether), icosahedron (water).

- Drag a crystal to spin it. Swipe beside it, scroll, or use the arrow
  keys to switch. Esc goes back to the index.
- Deep links: `#tetrahedron`, `#cube`, `#octahedron`, `#dodecahedron`,
  `#icosahedron`.
- One file, `index.html`. No build step, no framework, no assets.
  three.js loads from a CDN through an importmap.

## Run locally

```bash
python3 -m http.server
```

Then open http://localhost:8000.

## Tests

A browser opens the page and checks every deep link, the arrow keys, Esc and
the text index. GitHub runs the same tests on each push.

```bash
pip install -r tests/requirements.txt
playwright install chromium
pytest
```

## License

The author disclaims copyright to this source code. In place of a legal
notice, here is a blessing:

    May you do good and not evil.
    May you find forgiveness for yourself and forgive others.
    May you share freely, never taking more than you give.
