"""Module 02: Scenarios in EDSL

Learning objectives:
- Use ScenarioList with list/dta/pdf sources.
- Parameterize questions with Jinja placeholders.
- Expand a question into scenario-specific variants via looping.

Prerequisites: Module 01
Estimated time: 35 minutes
Lab paper connections: SCA 1.0 profile-driven prompting; SCA 2.0 country-level conditioning
"""

# %% [markdown]
# # Module 02: Scenarios in EDSL
# Scenario objects define contextual variables for question rendering and factorial experiments.

# %%
from __future__ import annotations

from pathlib import Path

from edsl import QuestionFreeText, ScenarioList

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"


# %% [markdown]
# ## 1. ScenarioList from Python List

# %%
trial_scenarios = ScenarioList.from_list("trial_id", list(range(1, 6)))
print(trial_scenarios)


# %% [markdown]
# ## 2. ScenarioList from Real Stata Data
# Uses `ScenarioList.from_source("dta", ...)` to align with current EDSL source APIs.

# %%
gps_country_dta = DATA_DIR / "GPS" / "GPS_dataset_country_level" / "country_v11.dta"
scenarios_gps = ScenarioList.from_source("dta", str(gps_country_dta))
print("Loaded GPS scenarios:", len(scenarios_gps))
print("GPS keys (sample):", list(scenarios_gps[0].keys())[:10])


# %% [markdown]
# ## 3. ScenarioList from Questionnaire PDF
# NOTE: PDF ingestion requires PyMuPDF (`pip install pymupdf`). If unavailable, this
# section will print a diagnostic message instead of crashing the module.

# %%
gps_pdf = DATA_DIR / "GPS" / "GPS_English_UnitedStates.pdf"
try:
    scenarios_pdf = ScenarioList.from_source("pdf", str(gps_pdf))
    print("PDF-derived scenario rows:", len(scenarios_pdf))
except Exception as exc:
    print(f"PDF loading skipped ({type(exc).__name__}). Install pymupdf: pip install pymupdf")


# %% [markdown]
# ## 4. Jinja Parameterization + Loop Expansion

# %%
q = QuestionFreeText(
    question_name="policy_eval_{{country}}",
    question_text=(
        "Given the scenario country {{ country }}, what is one key risk for cross-cultural "
        "behavioral inference?"
    ),
)

manual_countries = ScenarioList.from_list("country", ["Argentina", "Sweden", "Japan", "Nigeria"])
expanded_questions = q.loop(manual_countries)
print("Expanded questions:", [x.question_name for x in expanded_questions])


# %% [markdown]
# ## ⚠️ Limitations & Gotchas
# - Large scenario payloads can silently push prompts toward context-window limits.
# - `from_source("pdf", ...)` extraction quality depends on PDF formatting and OCR quality.
# - Mixed schema quality in large `.dta` files can require preprocessing before use in production jobs.

# %% [markdown]
# ## 🔬 SCA Research Connection
# - Scenario conditioning is a direct mechanism for trial indexing, treatment arms, and country contexts.
# - For SCA studies, keeping scenario fields explicit improves replication and analysis traceability.


# %%
if __name__ == "__main__":
    print("Module 02 smoke test complete.")
