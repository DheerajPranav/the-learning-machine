# Codex Context Handoff

## Project identity

- **Name:** The Learning Machine
- **Creator:** Dheeraj Pranav
- **Repository slug:** `the-learning-machine`
- **Tagline:** From first principles to intelligent systems — one interactive lesson at a time.
- **Public description:** An interactive 365-day AI curriculum built through visual explanations, simulations, from-scratch implementations, failure analysis, and production system design.

## What has happened so far

This project was shaped by reviewing six supplied HTML teaching artifacts. Their strongest recurring ideas were:

- editorial long-form reading layouts,
- sticky tables of contents,
- restrained typography and colour,
- problem-first explanation,
- Socratic “answer before reveal” prompts,
- explicit reusable thinking frameworks,
- architecture/design carry-forward boxes,
- worked calculations,
- interactive dry runs,
- quizzes and progress persistence,
- evidence and validation instead of confident unsupported claims.

Using those patterns, six artifacts have been created:

1. Day 001 — Models as Transformations.
2. Day 002 — Scalars, Vectors, Matrices, and Tensors.
3. Classification Algorithms Companion.
4. Transformers from First Principles.
5. Day 003 — Coordinate Systems, Distance, and Similarity.
6. Day 004 — Vector Operations and Geometry.

The repository name was selected after considering alternatives such as AxiomArc, Gradient Atlas, and Modelarium. The final name is **The Learning Machine**.

## Learning objective

The repository should teach the full arc of AI:

mathematics → probability/statistics → data science → supervised ML → unsupervised ML → feature engineering → deep learning → NLP → time series → recommendation → graphs → Transformers/LLMs → RAG → agents → production AI → advanced data science → integrated capstone.

The learner should eventually be able to inspect any unfamiliar intelligent system and ask:

1. What information enters it?
2. How is that information represented?
3. What transformation does it perform?
4. What objective controls learning or decision-making?
5. What assumptions and failure modes define its limits?

## Daily production philosophy

A week normally centres on one concept:

- Day 1: intuition and real-world problem.
- Day 2: mathematical foundations.
- Day 3: interactive simulation.
- Day 4: from-scratch implementation.
- Day 5: failure modes and diagnostics.
- Day 6: comparison lab or mini-project.
- Day 7: review, quiz, and concept map.

The canonical 365-day sequence is in `CURRICULUM.md` and `curriculum.json`.

## Important distinction

The current daily sequence begins at the true foundation even though broad classification and Transformer companions already exist. Those broad files are previews/extended companions, not replacements for the later daily curriculum modules.

## Immediate execution order

1. Review completed Days 002–004.
2. Validate the existing HTML artifacts.
3. Build Day 005 — Dot Products, Projections, and Cosine Similarity.
4. Update project status files.
5. Commit only after reviewing and validating generated files.

## Source of truth order

When instructions conflict, use this order:

1. `AGENTS.md`
2. User’s explicit current request
3. `curriculum.json`
4. `CURRICULUM.md`
5. `00-learning-system/style-guides/source-style-analysis.md`
6. Existing completed lesson patterns
7. Source-reference HTML files

## Do not do these

- Do not turn lessons into generic blog posts.
- Do not explain only definitions and equations.
- Do not use visual decoration without pedagogical purpose.
- Do not copy source-reference prose.
- Do not add a heavy framework without a concrete need.
- Do not mark a lesson complete before validation.
- Do not push automatically to a remote repository unless the user explicitly asks and credentials/remotes are available.
