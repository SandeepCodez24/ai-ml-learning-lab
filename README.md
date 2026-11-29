# AI & Machine Learning Learning Lab

A structured, hands-on learning repository following a university-backed path from Python foundations to machine learning, deep learning, modern AI, production engineering, and independent research.

The repository is designed to hold **your own implementations, exercises, experiments, project reports, digital notes, and handwritten notes**. It is a learning record, not a copy of course materials.

## Learning principles

- Follow prerequisites; do not rush into advanced topics.
- Keep one main theory course, one practical companion, and one active project.
- A lecture watched is not a competency completed.
- Attempt exercises before consulting hints or solutions.
- Record experiments, errors, results, and what changed your understanding.
- Use small, reproducible examples before scaling up.
- Never commit API keys, passwords, private data, or large datasets/model checkpoints.
- Preserve course copyright: link to course materials rather than copying restricted lectures, assignments, or textbook chapters.

## Curriculum at a glance

| Order | Stage | Main focus | Typical evidence |
|---|---|---|---|
| 00 | Foundations | Python, programming, developer tools | Independent Python programs |
| 01 | Mathematics | Linear algebra, calculus, probability, statistics | Derivations and NumPy simulations |
| 02 | Algorithms | Data structures, algorithms, complexity | Independent implementations |
| 03 | Classical ML | Regression, classification, trees, ensembles, clustering | Evaluated end-to-end ML workflows |
| 04 | Deep learning | Neural networks, backpropagation, CNNs, sequence models | PyTorch implementations and experiments |
| 05 | Modern AI | NLP, transformers, LLMs, embeddings, RAG, agents | Tested language-model applications |
| 06 | MLOps | Testing, APIs, deployment, monitoring | Reproducible deployed application |
| 07 | Research | Paper reading, reproduction, ablations | Research notes and reproducible results |
| Projects | Portfolio | Integrated real-world work | Documented, demonstrable projects |
| Notes | Knowledge base | Digital and handwritten notes | Searchable explanations and scans |

## Repository map

- `00-foundations/` — Python, programming, Git, shell, Jupyter, and development setup.
- `01-mathematics/` — linear algebra, calculus, probability, statistics, and optimisation.
- `02-algorithms/` — data structures, algorithms, complexity, and problem solving.
- `03-classical-ml/` — supervised learning, unsupervised learning, model selection, and evaluation.
- `04-deep-learning/` — neural networks, PyTorch, computer vision, sequence models, and transformers.
- `05-modern-ai/` — NLP, LLMs, embeddings, RAG, fine-tuning, generative models, and agents.
- `06-mlops-and-deployment/` — data/model pipelines, experiment tracking, APIs, deployment, testing, and monitoring.
- `07-independent-research/` — paper notes, reproductions, and original experiments.
- `projects/` — end-to-end projects that combine multiple skills.
- `notes/` — digital notes, handwritten scans, concept cards, and book notes.
- `resources/` — course index, books, documentation, datasets, and papers.
- `templates/` — reusable templates for notes, assignments, experiments, projects, and paper reviews.

## How to use a topic folder

Each topic folder should contain your own work, for example:

1. `README.md` — objectives, prerequisites, resources, and completion criteria.
2. `notes.md` — concise explanation in your own words.
3. `exercises/` — independent practice problems and solutions.
4. `notebooks/` — Jupyter exploration and demonstrations, where useful.
5. `implementations/` — clean reusable implementations, where useful.
6. `experiments/` — experiment configurations, results, and analysis.

Do not create every subfolder before you need it. The scaffold includes useful starting points; add more as your work grows.

## Evidence-based progress

For each important concept, aim to demonstrate four things:

- **Explain:** describe the idea without reading your notes.
- **Solve:** complete a new problem independently.
- **Implement:** write or modify working code.
- **Apply:** use it in a project or experiment and evaluate the result.

Use the templates in `templates/` to record this evidence. Update `STUDY_LOG.md` after a meaningful session and `ROADMAP.md` when your current focus changes.

## Getting started

1. Read [ROADMAP.md](ROADMAP.md).
2. Read [STUDY_LOG.md](STUDY_LOG.md) and add your first entry.
3. Start in [00-foundations/python](00-foundations/python/README.md), following MIT 6.0001.
4. Save your own exercises in the matching topic folder.
5. Use [templates](templates/) for consistent documentation.
6. Keep large data and model artefacts outside ordinary Git history; document how to obtain them.

## Primary learning resources

- [MIT 6.0001 — Introduction to Computer Science and Programming in Python](https://ocw.mit.edu/courses/6-0001-introduction-to-computer-science-and-programming-in-python-fall-2016/)
- [MIT 6.0002 — Introduction to Computational Thinking and Data Science](https://ocw.mit.edu/courses/6-0002-introduction-to-computational-thinking-and-data-science-fall-2016/)
- [MIT 18.06SC — Linear Algebra](https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/)
- [MIT 18.05 — Introduction to Probability and Statistics](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/)
- [MIT 6.390 — Introduction to Machine Learning](https://introml.mit.edu/fall26)
- [MIT 6.7960 — Deep Learning](https://ocw.mit.edu/courses/6-7960-deep-learning-fall-2024/)
- [CMU 10-601 — Introduction to Machine Learning](https://www.cs.cmu.edu/~mgormley/courses/10601/)
- [CMU 11-785 — Introduction to Deep Learning](https://deeplearning.cs.cmu.edu/)
- [Stanford CS224N — NLP with Deep Learning](https://web.stanford.edu/class/cs224n/)
- [Stanford CS336 — Language Modeling from Scratch](https://cs336.stanford.edu/)
- [Full Stack Deep Learning](https://fullstackdeeplearning.com/course/2022/)

See [resources/course-index.md](resources/course-index.md) for the ordered theory + practice pairing. Course material versions and access can change; use the official course sites as the source of truth.

## Working across Mac and Windows

Use the same GitHub repository on both computers. Before working, pull the latest changes; after working, commit and push. Avoid editing the same file on both computers before syncing.

## Data, privacy, and file size

- Do not commit secrets or personal/private data.
- Do not commit large raw datasets, virtual environments, caches, model checkpoints, or generated outputs.
- Store small sample data only when its licence permits redistribution.
- Keep handwritten notes as compressed PDFs, organised by subject and date.
- Keep a second backup of handwritten scans outside GitHub.
- Check dataset, paper, and course-material licences before redistributing anything.

## Licence

Your original code and notes are yours. No licence is applied by default; add one only when you decide how you want others to reuse your work. Third-party course content and datasets remain subject to their own licences and terms.
