# Module 18: Gap Analysis (Source-Backed)

## Scope and Version Note

This analysis targets the local snapshot in `../edsl/` (`1.0.7.dev1`).
Important correction: `edsl.comparisons` **exists** in this snapshot (`../edsl/edsl/comparisons/__init__.py`).

## Ten Gaps

### 1. Correlated Dimension Modeling Absent
- Source: `../edsl/edsl/scenarios/agent_blueprint.py` (`implied_probability`, `naive_log_probability`)
- Problem: probability calculations assume independent marginals.
- SCA impact: weak fit for jointly structured cultural vectors.
- Fixability: medium (new correlated sampler + conditional probability API).

### 2. No First-Class Econometric Validation Layer
- Source: comparisons package + results ops (`../edsl/edsl/comparisons/`, `../edsl/edsl/results/results.py`)
- Problem: there are comparison utilities, but no dedicated econometrics module with standard inference workflows.
- SCA impact: extra bespoke code for publication-grade inference.
- Fixability: medium-high.

### 3. No Native Preference-Pair Dataset Builder for DPO
- Source: survey/results pipelines (`../edsl/edsl/surveys/survey.py`, `../edsl/edsl/results/results.py`)
- Problem: no canonical pairwise preference export toolchain.
- SCA impact: friction from Level-1 outputs to Level-2 fine-tuning datasets.
- Fixability: high.

### 4. No Direct `n_repetitions` Shortcut at Survey API Layer
- Source: run patterns in docs and survey API (`../edsl/docs/results.rst`, `../edsl/edsl/surveys/survey.py`)
- Problem: repetitions are possible via run parameters/scenarios, but no explicit high-level repetition primitive.
- SCA impact: repeated-trial protocols are easy to mis-specify.
- Fixability: high.

### 5. Sequential/Iterated Games Not First-Class Objects
- Source: survey branching only (`../edsl/edsl/surveys/survey.py`)
- Problem: repeated strategic interaction must be hand-built with rules and scenarios.
- SCA impact: complex game protocols become brittle and verbose.
- Fixability: medium.

### 6. Agent Context Strain for Long Ethnographic Inputs
- Source: agent prompt flow (`../edsl/edsl/agents/agent.py`)
- Problem: no built-in retrieval abstraction for large persona corpora.
- SCA impact: long profile prompts risk truncation/noise.
- Fixability: medium.

### 7. Limited Model Internals Exposure (logits/activations)
- Source: language model abstraction (`../edsl/edsl/language_models/model.py`)
- Problem: abstraction is response-centric; internals are not standardized.
- SCA impact: constrained Level-3 activation-engineering analysis.
- Fixability: low-medium (provider-dependent).

### 8. Fine-Tuned Model Serving Friction
- Source: service-based model layer (`../edsl/edsl/language_models/model.py`)
- Problem: custom HF/LoRA models require external serving before EDSL can call them.
- SCA impact: higher ops overhead for SCA 2.0 student models.
- Fixability: medium.

### 9. Cultural Bias Diagnostics Not Packaged as First-Class Reports
- Source: results/comparisons general tools (`../edsl/edsl/results/`, `../edsl/edsl/comparisons/`)
- Problem: no dedicated bias audit templates across groups.
- SCA impact: repeated custom metric plumbing.
- Fixability: high.

### 10. API/Provider Drift Management Is Mostly Procedural
- Source: model availability and working checks (`../edsl/edsl/language_models/model.py`)
- Problem: reproducibility relies heavily on user discipline and logs.
- SCA impact: longitudinal studies risk hidden drift.
- Fixability: medium.

## Priority Recommendation

Start with gaps 1, 3, and 9 for maximal SCA research leverage per engineering effort.
