# Daily Publishing Workflow

## Before building

1. Read `AGENTS.md`.
2. Confirm the next day in `CURRENT_STATUS.md` and `curriculum.json`.
3. Read the previous lesson and any prerequisite lessons.
4. Choose one running example and define the learner’s end-state.
5. List the interactions before writing the full page.

## During building

1. Create the semantic content skeleton.
2. Write the problem-first teaching narrative.
3. Add equations and worked examples.
4. Build interactive labs.
5. Add failures and comparisons.
6. Add mastery checks.
7. Add responsive and accessibility behaviour.

## Before commit

```bash
python scripts/validate_html.py path/to/lesson.html
python -m http.server 8000
```

Review in a browser at desktop and narrow widths.

## Update project state

- `curriculum.json`
- `CURRICULUM.md`
- `CURRENT_STATUS.md`
- `README.md`
- `index.html`

## Commit

```bash
git add .
git commit -m "feat(day-NNN): add lesson title"
```

## Push

Push only after the local commit has been reviewed:

```bash
git push -u origin main
```
