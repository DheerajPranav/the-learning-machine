# The Learning Machine

> **From first principles to intelligent systems — one interactive lesson at a time.**

The Learning Machine is a public, interactive AI learning journey that starts with mathematics and statistics, moves through machine learning and deep learning, and continues into transformers, retrieval-augmented generation, graph learning, recommender systems, production AI, and reliable agents.

Created by **Dheeraj Pranav** as a daily public learning and building journey.

This repository is not a collection of ordinary notes.

Every lesson is designed as a self-contained learning experience:

**real problem → prediction → intuition → mathematics → simulation → implementation → failure analysis → transferable framework**

---

## Why “The Learning Machine”?

The name has two meanings.

First, it describes the systems being studied: models that learn patterns, representations, decisions, and behaviours from data.

Second, it describes the repository itself: a learning machine made of connected lessons, simulations, laboratories, projects, and feedback loops.

The project is intended to grow daily into a complete map of modern artificial intelligence.

---

## Learning philosophy

Each companion follows the same pedagogical structure.

### 1. Begin with a real decision

A concept starts with a situation where the result matters: fraud detection, forecasting, search, recommendation, diagnosis, ranking, or agent execution.

### 2. Predict before learning

The learner reasons about the problem before the formal explanation appears.

### 3. Build intuition first

The mechanism is explained in plain language before equations are introduced.

### 4. Connect intuition to mathematics

Every important equation is presented through:

1. its meaning,
2. its mathematical form,
3. its computational shape.

### 5. Make the model observable

Interactive simulations expose internal behaviour such as gradients, decision boundaries, attention weights, neighbours, margins, clusters, and retrieval scores.

### 6. Implement the mechanism

Important algorithms are eventually built from scratch before relying entirely on high-level libraries.

### 7. Study failure, not only success

Every lesson includes assumptions, edge cases, misleading metrics, computational limits, and production failure modes.

### 8. Carry the idea forward

Each lesson ends with a reusable thinking framework that applies beyond the specific algorithm.

---

## Current lessons

| Day | Lesson | Track | Status |
|---:|---|---|---|
| 001 | Models as Transformations | Mathematics Foundations | Complete |
| 002 | Scalars, Vectors, Matrices, and Tensors | Linear Algebra | Complete |
| 003 | Coordinate Systems, Distance, and Similarity | Linear Algebra | Complete |
| 004 | Vector Operations and Geometry | Linear Algebra | Complete |
| 005 | Dot Products, Projections, and Cosine Similarity | Linear Algebra | Next |

### Extended companions

| Companion | Area | Status |
|---|---|---|
| Classification Algorithms Companion | Supervised Learning | Complete |
| Transformers from First Principles | Transformers and LLMs | Complete |

---

## The complete journey

The Learning Machine is organised into 17 connected tracks.

| Track | Subject |
|---:|---|
| 01 | Mathematics |
| 02 | Probability and Statistics |
| 03 | Data Science Foundations |
| 04 | Supervised Learning |
| 05 | Unsupervised Learning |
| 06 | Feature Engineering |
| 07 | Deep Learning |
| 08 | Natural Language Processing |
| 09 | Time-Series Modelling |
| 10 | Recommender Systems |
| 11 | Graph Machine Learning |
| 12 | Transformers and LLMs |
| 13 | Retrieval-Augmented Generation |
| 14 | Agentic AI |
| 15 | MLOps and Production AI |
| 16 | Advanced Data Science |
| 17 | Final Integrated Capstone |

The planned curriculum contains **365 learning artifacts**, including concept companions, mathematical laboratories, from-scratch implementations, comparison workbenches, quizzes, and capstone systems.

---

## Repository structure

```text
the-learning-machine/
│
├── index.html
├── README.md
├── curriculum.json
│
├── 00-learning-system/
│   ├── templates/
│   ├── style-guides/
│   ├── shared-assets/
│   └── progress-tracker/
│
├── 01-mathematics/
│   ├── 00-foundations/
│   ├── 01-linear-algebra/
│   ├── 02-calculus/
│   ├── 03-optimization/
│   ├── labs/
│   └── capstones/
│
├── 02-probability-statistics/
├── 03-data-science-foundations/
├── 04-supervised-learning/
├── 05-unsupervised-learning/
├── 06-feature-engineering/
├── 07-deep-learning/
├── 08-natural-language-processing/
├── 09-time-series/
├── 10-recommender-systems/
├── 11-graph-machine-learning/
├── 12-transformers-llms/
├── 13-rag/
├── 14-agentic-ai/
├── 15-mlops-production/
├── 16-advanced-data-science/
└── 17-final-capstone/
```

---

## Daily build rhythm

Each week focuses on one central idea.

| Day | Artifact |
|---|---|
| Day 1 | Intuition and real-world problem |
| Day 2 | Mathematical foundations |
| Day 3 | Interactive simulation |
| Day 4 | From-scratch implementation |
| Day 5 | Failure modes and diagnostics |
| Day 6 | Comparison laboratory or mini-project |
| Day 7 | Review, quiz, and concept map |

This rhythm prevents the curriculum from becoming a collection of disconnected explanations.

---

## What makes the lessons different?

### Interactive, not passive

The learner changes parameters, moves points, modifies tensors, adjusts thresholds, and observes how the system responds.

### First-principles explanations

Algorithms are not introduced as library calls. They are built from the problem they were designed to solve.

### Shared datasets and comparison laboratories

Where possible, multiple algorithms are tested on the same data so their inductive biases become visible.

### Mathematics connected to computation

Equations are tied directly to vectors, matrices, tensor shapes, loops, and model behaviour.

### Production-aware

The curriculum includes leakage, drift, calibration, evaluation, observability, cost, safety, and system design.

### Built for multiple depths

Each topic supports three levels:

- **Intuition** — understand why the idea exists.
- **Practitioner** — apply, evaluate, and debug it.
- **Builder** — derive, implement, modify, and productionise it.

---

## Featured companions

### Models as Transformations

Introduces the common skeleton behind linear regression, neural networks, and GPT:

```text
input → representation → transformation → prediction → loss → update
```

### Scalars, Vectors, Matrices, and Tensors

Builds the representation language used across machine learning, computer vision, time series, and language models.

### Coordinate Systems, Distance, and Similarity

Shows how coordinate frames, feature scaling, and metric choice create the neighbourhoods used by retrieval, clustering, anomaly detection, and recommendation.

### Vector Operations and Geometry

Turns coordinates into movement through vector addition, subtraction, magnitude, normalization, resultant motion, and linear combinations.

### Classification Algorithms Companion

Compares Logistic Regression, Decision Trees, Random Forests, Support Vector Machines, and K-Nearest Neighbours using shared datasets and interactive decision boundaries.

### Transformers from First Principles

Explains tokenisation, embeddings, positional information, self-attention, causal masking, multi-head attention, residual streams, feed-forward layers, training, inference, sampling, and KV caching.

---

## Running the lessons

Most companions are standalone HTML files.

### Option 1 — Open directly

Download or clone the repository and open any lesson in a modern browser.

### Option 2 — Run a local server

```bash
python -m http.server 8000
```

Then visit:

```text
http://localhost:8000
```

A local server is recommended when browser security restrictions block scripts, modules, or local assets.

---

## Naming convention

Daily files use three-digit numbers so they remain correctly ordered.

```text
day-001-models-as-transformations.html
day-002-scalars-vectors-matrices-tensors.html
day-003-coordinate-systems-distance-and-similarity.html
```

Labs, quizzes, and capstones use the same numbering system.

---

## Technology

The project intentionally begins with a lightweight stack:

- HTML
- CSS
- Vanilla JavaScript
- SVG and Canvas visualisations
- Local browser storage
- Python for selected implementations and experiments

The focus is the learning experience, not framework complexity.

---

## Long-term goals

- Publish one meaningful learning artifact every day
- Build a connected 365-day AI curriculum
- Implement important algorithms from scratch
- Create interactive comparison laboratories
- Connect mathematical theory to production systems
- Build reusable teaching components
- Produce portfolio-quality capstone projects
- Open-source the complete learning system

---

## Progress

```text
Completed: 4 / 365 daily lessons
Extended companions: 2
Current track: Mathematics
Current module: Linear Algebra
Next lesson: Dot Products, Projections, and Cosine Similarity
```

---

## Contribution philosophy

A strong contribution should:

- begin with a real problem,
- ask the learner to reason,
- explain the intuition,
- connect it to mathematics,
- include an observable experiment,
- expose at least one failure mode,
- and end with a transferable lesson.

A technically correct page that only presents definitions is not yet a complete Learning Machine companion.

---

## Roadmap highlights

Upcoming milestones include:

- Mathematics and optimisation foundations
- Probability and statistical inference
- Supervised and unsupervised model arenas
- Neural networks from scratch
- Search and NLP workbenches
- Time-series forecasting arena
- Recommendation pipeline simulator
- Graph message-passing laboratory
- Mini-GPT implementation
- Production RAG reliability laboratory
- Reliable agent failure-testing framework
- Final integrated AI decision-intelligence platform

---

## Repository topics

```text
artificial-intelligence
machine-learning
deep-learning
statistics
linear-algebra
data-science
interactive-learning
transformers
large-language-models
rag
agentic-ai
nlp
time-series
recommender-systems
graph-neural-networks
mlops
ai-from-scratch
```

---

## License

A license has not yet been selected.

Before accepting external contributions or broad reuse, add an appropriate open-source license such as MIT or Apache-2.0.

---

## Author

**The Learning Machine is created by Dheeraj Pranav** as a daily public learning and building journey.

The objective is not to memorise every algorithm.

It is to develop the ability to look at an unfamiliar intelligent system and ask:

1. What information enters it?
2. How is that information represented?
3. What transformation does the system perform?
4. What objective controls learning?
5. What assumptions and failure modes define its limits?

---

<p align="center">
  <strong>The Learning Machine</strong><br>
  From first principles to intelligent systems.
</p>
