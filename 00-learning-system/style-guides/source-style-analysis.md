# Source Style Analysis for the Transformer Lesson

## 1. Shared visual language

The files largely use an editorial technical-paper aesthetic:

- A narrow reading column, usually around 730 px, to keep long explanations readable.
- A sticky left table of contents for long documents.
- A serif reading face paired with a monospaced face for labels, metadata, code, and section numbers.
- A restrained off-black, white, muted-gray, and dark-red palette.
- Thin rules, generous vertical spacing, compact uppercase labels, and very limited decorative color.
- Large masthead, italic standfirst, metadata strip, abstract, numbered sections, and part dividers.

The interactive companion adds a warmer paper palette, progress tracking, persistent answers, controls, charts, and simulations. The new lesson combines the editorial shell with selected companion behaviors.

## 2. Teaching behavior

The strongest recurring sequence is:

1. Start with a concrete human problem.
2. Ask the learner to predict or reason before revealing terminology.
3. Introduce one mechanism as the answer to one failure.
4. Show a plain-language explanation.
5. Show the formal representation, code, matrix, or architecture.
6. Add a checkpoint or simulation.
7. State what carries into the next architectural layer.

This avoids the usual “box-name-first” teaching style. The learner reconstructs the system rather than memorizing it.

## 3. Reasoning frameworks retained

- **Problem before solution:** Explain why a component exists before naming it.
- **Remove-a-component test:** Mentally delete a component and identify the failure that returns.
- **Information-flow lens:** Ask what information must move, from where, to where.
- **Deterministic vs learned work:** Use fixed mechanisms where outputs must be exact; use learned computation where flexible pattern recognition is needed.
- **Failure-driven architecture:** Every box should hold back a named failure.
- **Carry-forward summaries:** End a section by stating the design decision it creates downstream.
- **Evidence before confidence:** Simulations and worked examples expose actual behavior instead of relying on descriptive claims.

## 4. Interaction patterns retained

- Sticky navigation and active-section highlighting.
- Scroll progress.
- Answer-before-reveal checkpoints.
- A live attention-routing simulator.
- A step-by-step matrix dry run.
- A causal-mask visibility matrix.
- A temperature simulator.
- Responsive single-column behavior on smaller screens.

## 5. Scope decision

This artifact teaches the Transformer architecture from first principles through training and autoregressive inference. It deliberately stops before a complete modern-LLM systems course. The follow-on GPT/LLM artifact can begin from the completed Transformer block and add data pipelines, distributed pretraining, alignment, inference systems, evaluation, tooling, memory, and deployment.
