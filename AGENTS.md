# AGENTS.md — The Learning Machine

## Mission

Build a public 365-day interactive AI curriculum named **The Learning Machine**.

Tagline: **From first principles to intelligent systems — one interactive lesson at a time.**

The repository begins with mathematics and statistics, progresses through classical machine learning and deep learning, and continues into NLP, time series, recommender systems, graph learning, transformers, LLMs, RAG, agentic AI, MLOps, and advanced data science.

This is not a notes repository. Each lesson must be a self-contained, interactive teaching artifact that helps a learner reason, experiment, implement, diagnose failure, and generalize.

## Current state

- Day 001 is complete: `01-mathematics/00-foundations/day-001-models-as-transformations.html`
- Day 002 is complete: `01-mathematics/01-linear-algebra/day-002-scalars-vectors-matrices-tensors.html`
- Day 003 is next: Coordinate Systems, Distance, and Similarity.
- Extended comparison companions already exist for supervised classification and Transformers.
- The canonical roadmap is `CURRICULUM.md` and the machine-readable source is `curriculum.json`.

## Mandatory pedagogical sequence

Every full companion should follow this learning arc:

1. **Learning promise** — what mental model the learner will gain.
2. **Real-world problem** — a decision or failure where the concept matters.
3. **Predict before reveal** — ask the learner to reason before teaching the rule.
4. **Intuition** — explain the mechanism in ordinary language.
5. **Mathematics** — connect meaning, equation, and computational shape.
6. **Interactive laboratory** — the learner changes inputs or parameters and sees behaviour update.
7. **Worked example** — show intermediate calculations, not only the result.
8. **From-scratch mechanism** — implement or pseudocode the important operation.
9. **Failure analysis** — assumptions, edge cases, misleading metrics, scaling limits, and production risks.
10. **Comparison** — show how a neighbouring method behaves differently.
11. **Production connection** — locate the concept inside a real system.
12. **Carry-forward framework** — end with the reusable question and principle.
13. **Mastery check** — reveal-based questions or a persistent quiz.

Use “answer first, then reveal” frequently. Do not front-load terminology. Let the learner discover why a mechanism is needed.

## Writing style

- Teach from first principles without being childish.
- Use concrete examples before abstractions.
- Use complete sentences and precise terminology.
- Avoid unexplained jargon.
- Use equations only after their meaning is clear.
- Explain symbols directly beside the equation.
- State tensor/matrix shapes when they materially affect understanding.
- Distinguish source-derived facts, model assumptions, and design choices.
- Prefer one strong running example to several disconnected examples.
- Do not claim that an implementation works without running validation.

## Visual system

The core visual family is editorial and technical:

- Serif reading font such as Newsreader or Georgia.
- Monospaced technical labels such as IBM Plex Mono.
- Warm white or paper background.
- Near-black ink, restrained muted text, fine rules.
- A single deep accent colour, historically burgundy (`#7c2128`).
- Narrow readable main column, approximately 700–760px.
- Sticky table of contents on larger screens.
- Strong hierarchy: kicker, large title, standfirst, byline/metadata, abstract, parts, numbered sections.
- Use whitespace and rules instead of heavy cards everywhere.
- Interactive labs may use denser panels, but should stay in the same family.
- Responsive behaviour is mandatory.

Reference details are in `00-learning-system/style-guides/source-style-analysis.md`. Original inspiration files are in `00-learning-system/source-references/`.

## Reusable teaching components

Prefer these named patterns:

- `.masthead`, `.kicker`, `.standfirst`, `.abstract`
- `.part-open` or `.part-divider`
- `.sec`, `.sec-head`, `.sec-num`, `.sec-title`, `.lede`
- `.discover` or `.warmup` for answer-first prompts
- `.ask` for the reusable design question
- `.carry` for the architectural/generalized principle
- `.check` for reveal-based checkpoints
- `.note`, `.pull`, `.framework-card`, `.worked-table`
- Interactive panels with clear controls, live explanation, and reset behaviour

Do not make every paragraph a card. Cards should encode a meaningful grouping or interaction.

## Technical rules

- Daily lessons are standalone HTML by default.
- Use HTML, CSS, and vanilla JavaScript unless a dependency provides substantial educational value.
- SVG and Canvas are preferred for custom visualizations.
- Avoid build tooling for a lesson that can remain standalone.
- The artifact must still communicate its core lesson when JavaScript is unavailable.
- All controls require visible labels and keyboard-accessible elements.
- Use semantic HTML and useful ARIA labels for diagrams.
- Persist quiz/progress state in local storage only when it improves learning.
- Never depend on a private API key in a public lesson.
- External CDN dependencies should be minimal and documented.
- Do not silently copy text from source-reference files. Reuse design patterns and pedagogy, not their specific prose.

## File conventions

- Repository slug: `the-learning-machine`
- Daily filename: `day-NNN-descriptive-slug.html`
- Use three-digit day numbering.
- Keep the canonical path from `curriculum.json`.
- Broad non-daily companions belong in a relevant `capstones/` or `00-overview/` folder.
- New directories should include an `index.html` only when there is enough content to navigate.

## Validation required before declaring a lesson complete

Run:

```bash
python scripts/validate_html.py <path-to-html>
```

Also inspect the lesson in a browser or local server:

```bash
python -m http.server 8000
```

Minimum checks:

- Valid parsable HTML.
- No duplicate element IDs.
- Every internal `href="#..."` target exists.
- No obvious JavaScript syntax errors.
- Controls update the intended visualization.
- Reset works.
- Mobile layout remains usable.
- All equations and worked examples are numerically consistent.
- No “should work” claim without an actual check.

## Updating project state

When a daily lesson is completed:

1. Add the HTML at its canonical curriculum path.
2. Change that day’s status to `complete` in `curriculum.json`.
3. Change the following day to `next`.
4. Regenerate or manually update `CURRICULUM.md` if needed.
5. Update the current-lessons and progress sections in `README.md`.
6. Update `CURRENT_STATUS.md`.
7. Add or update navigation in the root `index.html`.
8. Run validation.
9. Commit using the format:

```text
feat(day-NNN): add <lesson title>
```

## Current next task

Build Day 003 at:

`01-mathematics/01-linear-algebra/day-003-coordinate-systems-distance-and-similarity.html`

The lesson should cover:

- Why coordinates are representations, not the underlying object.
- Coordinate axes, origin, basis, and dimensionality.
- Points versus vectors.
- Translation, scale, and rotation of coordinate systems.
- Euclidean, Manhattan, Minkowski, cosine, and optionally Mahalanobis distance.
- Similarity versus distance.
- Why feature scale changes neighbourhoods.
- How distance choices affect KNN, K-means, retrieval, embeddings, clustering, anomaly detection, and recommenders.
- Curse-of-dimensionality intuition.
- At least three interactive labs:
  1. movable points and metric comparison,
  2. scaling/standardization changing nearest neighbours,
  3. cosine similarity versus Euclidean distance.
- A worked numerical example.
- Failure modes and metric-selection framework.
- Mastery quiz with locally persistent progress.

Before implementing, read Day 001, Day 002, the style analysis, and at least two source references.
