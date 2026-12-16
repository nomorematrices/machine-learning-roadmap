# Curriculum content completion ledger

This is an evidence log, not a file-presence checklist. “Authored baseline”
means a usable explanation and practice route exists; it does not claim that
every advanced topic has research-textbook depth. Learners record their own
mastery in [the tracker](learning_tracker.md).

## Repository inventory at start

- Twelve modules, six core project folders, an optional synthetic financial
  demonstration, and a separate three-lesson Financial ML path.
- The source `machine-learning.pdf` and existing implementation plan were
  present. The repository began with 24 notebooks, several of them very small.
- `src/roadmap_ml/models.py` already provided the four tested NumPy teaching
  estimators: Linear Regression GD, Logistic Regression, K-means, and PCA.
- The coverage map had 121 PDF rows and additional-topic rows, but its targets
  were not checked individually.

## Work completed in this implementation

- Authored six separately keyed beginner/intermediate/advanced exercises and
  solutions, now in Vietnamese, for every major lesson group in all 12 modules. Inventory:
  M00 6, M01 6, M02 18, M03 12, M04 6, M05 6, M06 6, M07 18, M08 18,
  M09 6, M10 18, M11 6. Solution identifiers match the exercise identifiers.
- Added 12 module examinations and a separate answer key with worked reasoning.
- Added per-module lesson, exercise, notebook, assessment, project-evidence,
  and mastery checklists in Vietnamese, plus a learner progress tracker.
- Translated the exercise sheets, worked solutions, module examinations, and
  mastery rubrics to Vietnamese while retaining standard English terms where
  useful.
- Expanded foundational instruction in Python, linear algebra, supervised
  algorithms, regression/regularization, probability, statistical inference,
  calculus rules, sampling designs, NumPy/Pandas/visualization, feature selection,
  mixed-column preprocessing, optimizer/loss choices, model evaluation, and SHAP.
  Added worked metric examples, hierarchical/probabilistic clustering practice,
  an autoencoder, offline NLP tokenization/TF-IDF, and explainability examples.
  Added runnable NumPy KNN, leakage-safe sklearn model comparison, and
  finite-difference MLP gradient check. Corrected the autoencoder latent shape,
  gradient arithmetic, regression coefficients, and other worked outputs during
  review.
- Enriched the existing 25 notebooks with explanatory Markdown, seeded
  examples, checks/assertions, plots where useful, and offline data. The
  validator now checks notebook structure and execution as well as exercise /
  solution coverage.
- Reworked the curriculum map to map the 121 source-PDF topics and the
  additional requested topics to lesson, exercise, notebook/implementation,
  and assessment locations. Conceptual-only coverage is labeled.
- Expanded the repository validator to check module count, required assets,
  link targets, coverage-map targets, prerequisite graph, exercise context/input/
  task/check/hint fields, separate worked solution IDs, mastery checklists,
  notebook JSON/code, and optional notebook dependencies.
- Expanded Project 03 to compare classification and regression baselines,
  CV-selected models, held-out metrics, and error counts. Project 05 now also
  reports a logistic-regression baseline, confusion matrix, and examples of
  errors when its optional PyTorch dependency is installed.

## Content status by module

| Module | Current state | Evidence and remaining depth |
|---|---|---|
| 00 Introduction | Authored baseline | Lesson, offline notebook, six exercises/solutions, quiz, exam, and mastery checklist. Review the role and learning-paradigm sections for deeper case studies. |
| 01 Python | Expanded baseline | Lesson covers setup through OOP, notebook, six exercises/solutions, and assessments. More small runnable examples for every syntax feature would improve beginner pacing. |
| 02 Mathematics | Expanded baseline | Linear algebra, NumPy shapes/broadcasting/SVD, discrete math, derivative rules/limits/continuity, partials/Jacobian/Hessian, gradient descent, notebooks, 18 exercises/solutions, and assessment. More multivariable derivations remain useful. |
| 03 Statistics and probability | Expanded baseline | Distributions, Bayes, simulation, sampling strategies, standard errors, intervals/tests/p-values, 12 exercises/solutions, notebooks, and exam. More inference experiments can deepen it. |
| 04 Data collection | Authored baseline | Local SQLite/JSON and file-format route, notebook, exercises, and assessment. More explicit schema/API error-handling examples would strengthen it. |
| 05 Data science libraries | Expanded baseline | NumPy, Pandas groupby/merge/missing/time-series, Matplotlib/Seaborn, SciPy/Statsmodels examples and notebook, practice, and assessment. More library-specific labs remain useful. |
| 06 ML fundamentals | Expanded baseline | Leakage-safe pipeline, paradigms, feature engineering/selection, scaling, dimensionality reduction, mixed-column preprocessing, notebook, exercises, and assessment. More numerical bias/variance examples remain. |
| 07 Supervised learning | Expanded baseline | Linear/logistic and regularized regression plus KNN/SVM/tree/forest/boosting explanations; three notebooks; 18 exercises/solutions; project and exam. Deeper derivations and algorithm-specific experiment notebooks remain valuable. |
| 08 Unsupervised learning | Expanded baseline | K-means, PCA, cluster evaluation, autoencoder, hierarchical and probabilistic clustering; three notebooks, 18 exercises/solutions, project, and exam. More varied geometries and stability experiments remain useful. |
| 09 Model evaluation | Expanded baseline | Class/regression metrics, imbalance, ROC/PR, log loss, CV/LOOCV, threshold cost, notebook, practice, and exam. More calibration/uncertainty experiments remain useful. |
| 10 Deep learning | Expanded baseline | Neuron/backprop derivation, losses/optimizers, PyTorch MLP, CNN/recurrent shapes, attention and toy GAN notebook, 18 exercises/solutions, project and exam. Three PyTorch-dependent notebooks/project could not run here; more architecture-specific CPU labs remain. |
| 11 Advanced ML | Expanded baseline | Offline tokenization/stemming/lemma/TF-IDF example, embeddings, permutation importance, SHAP/Shapley concepts, attention/RL, runnable notebook, exercises, and exam. More generative/NLP experiments can be expanded. |

## Projects

| Project | State | Verification |
|---|---|---|
| 01 Python data analysis | Implemented | Script smoke-run succeeded on included local fixture (10 rows). |
| 02 Exploratory data analysis | Implemented | Script smoke-run succeeded; 24 rows, 22 observed temperatures, summaries and plots generated locally. |
| 03 Supervised learning | Expanded | Classification and regression script smoke-run succeeded; both compare CV candidates and held-out evaluation. |
| 04 Unsupervised learning | Implemented | Script smoke-run succeeded with seeded clustering and reduction (3 groups; silhouette about 0.285). |
| 05 Deep learning | Implemented, optional dependency | Syntax checked; runtime is blocked here because PyTorch is not installed. |
| 06 End-to-end ML | Implemented | Synthetic-data generation and training scripts smoke-run succeeded; threshold selected on validation, metrics/error examples reported on test. |
| Optional Financial ML | Implemented as education demo | Synthetic chronological walk-forward demo smoke-run succeeded (594 rows); no profitability claim. |

## Validation evidence

Latest command run:

```text
python scripts/validate_repository.py --run-tests --run-notebooks
15 tests passed; 22 required notebooks executed; 3 PyTorch-optional notebooks
were skipped; repository structure, Python syntax, Markdown links, notebook
checks, prerequisites, and all mapped coverage targets passed.
```

The last rerun was after removing a headless plotting call from the K-means
notebook. All non-optional notebook files execute. PyTorch-dependent notebook
execution is intentionally skipped by its declared optional-dependency
metadata. Project 05 cannot be run without PyTorch.

Additional code checks during this implementation:

- Executed both new Module 07 classifier code examples; all four seeded CV
  candidates trained and produced test metrics.
- Executed the Module 10 NumPy MLP finite-difference check; analytic and numeric
  gradients were `0.0069741309067` and `0.0069741309061` respectively.
- Executed new Module 02 derivative-check, Module 03 sampling simulation,
  Module 06 mixed-column preprocessing, and Module 11 offline NLP examples.
- Smoke-ran Projects 01–04, Project 06 generation + training, and the optional
  synthetic Financial ML project. Project 02 also passed with a writable
  temporary Matplotlib cache.

Environment limitations observed during validation:

- Python is 3.14.7. NumPy, Pandas, Matplotlib, Seaborn, SciPy, scikit-learn,
  Statsmodels, Jupyter, PyArrow, and pytest are installed.
- PyTorch, TensorFlow, Ruff, and `openpyxl` are not installed. TensorFlow and
  PyTorch are optional; `openpyxl` is only needed for Excel input. Ruff is in
  the development extra. A local `/tmp` virtual environment was used to attempt
  installation, but pip could not resolve the package index because network DNS
  is unavailable; Ruff validation therefore remains blocked.
- `python -m pytest -q` works. Bare `pytest -q` previously failed to resolve
  the local `extensions` package in this environment; use the documented
  repository command while investigating that entry-point path behavior.

## Remaining work, in priority order

1. Deepen concise lessons and notebooks where the module table above calls out
   a topic-specific gap; especially architecture-specific CNN/RNN/Transformer
   experiments and more varied unsupervised stability investigations.
2. Run Ruff if an offline package or system installation becomes available.
3. Run Project 05 plus optional PyTorch notebooks when a CPU PyTorch install is
   available.
4. Re-run the repository validator after any further edits and record exact
   final command results.

Do not mark a module mastered because its assets exist. Use its checklist and
record evidence from explanations, exercises, notebooks, assessment, and
project work.
