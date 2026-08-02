# Validation Report

Validated on 2026-08-02 with `scripts/validate_html.py`.

| Artifact | IDs | Internal links | Inline scripts | Result |
|---|---:|---:|---:|---|
| `index.html` | 11 | 5 | 1 | PASS |
| Day 001 — Models as Transformations | 48 | 19 | 1 | PASS |
| Day 002 — Scalars, Vectors, Matrices, and Tensors | 80 | 19 | 1 | PASS |
| Day 003 — Coordinate Systems, Distance, and Similarity | 52 | 14 | 1 | PASS |
| Day 004 — Vector Operations and Geometry | 55 | 13 | 1 | PASS |
| Classification Algorithms Companion | 76 | 28 | 1 | PASS |
| Transformers from First Principles | 46 | 22 | 1 | PASS |

Additional checks:

- All six inline JavaScript programs parse successfully with Node.js.
- `curriculum.json` parses successfully with `jq`.
- Day 003 and Day 004 both return HTTP 200 from the documented local server command.
- The interactive index returns HTTP 200, exposes 17 unique curriculum tracks and four guided paths, and all 32 local link destinations exist.
- Browser-based visual inspection was attempted, but no browser-control surface was available in the session.
