# Module 19: Contribution Roadmap

## Objective

Translate lab evaluation into a concrete open-source contribution sequence for Expected Parrot/EDSL.

## Tier 1 (2-6 weeks): High-Leverage, Low-Risk

1. **Preference Pair Export Utility**
- Touchpoints: `../edsl/edsl/results/results.py`
- Deliverable: `results.to_preference_pairs(...)` with schema docs and tests.

2. **Repetition Convenience API**
- Touchpoints: `../edsl/edsl/surveys/survey.py`, `../edsl/edsl/jobs/jobs.py`
- Deliverable: explicit high-level repetition primitive for trial expansion.

3. **Bias Audit Recipe Pack**
- Touchpoints: `../edsl/edsl/comparisons/`, `../edsl/edsl/results/`
- Deliverable: standardized group-comparison reports for cultural settings.

## Tier 2 (6-12 weeks): Structural SCA Fit

1. **Correlated Dimension Extension**
- Touchpoints: `../edsl/edsl/scenarios/agent_blueprint.py`, `../edsl/edsl/scenarios/dimension.py`
- Deliverable: correlated sampling and conditional probability support.

2. **Game Protocol Helper Layer**
- Touchpoints: `../edsl/edsl/surveys/`
- Deliverable: helper objects for iterated/sequential behavioral games.

## Tier 3 (12+ weeks): Ecosystem-Level Impact

1. **Econometrics Companion Package**
- Touchpoints: separate package with EDSL `Results` adapters.
- Deliverable: robust inference workflows (BH correction, permutation tests, panel estimators).

2. **Fine-Tuned Model Deployment Templates**
- Touchpoints: docs + helper adapters for ollama/vLLM service integration.
- Deliverable: reproducible path from LoRA checkpoints to EDSL-evaluable endpoints.

## Engagement Strategy

1. Open issue sequence with minimal reproducible examples from this tutorial.
2. Small PRs first (docs + utilities), then API-affecting PRs.
3. Align each PR to explicit SCA research pain point and benchmark.
4. Share side-by-side before/after workflow complexity metrics.
