"""Module 10: Data Labeling with EDSL

Learning objectives:
- Build scenario sets from real CSV/PDF assets.
- Run multi-model labeling for agreement checks.
- Use cultural-agent framing for annotation tasks.

Prerequisites: Module 09
Estimated time: 45 minutes
Lab paper connections: SCA-based auxiliary labeling and cultural interpretation workflows
"""

# %% [markdown]
# # Module 10: Data Labeling

# %%
from __future__ import annotations

from pathlib import Path

from edsl import Agent, Model, QuestionMultipleChoice, ScenarioList, Survey

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"


# %% [markdown]
# ## 1. Load Real Source Material

# %%
# PDF ingestion requires PyMuPDF; fall back gracefully if unavailable.
wvs_pdf = DATA_DIR / "WVS" / "MasterQuestionnaire.pdf"
try:
    label_scenarios_pdf = ScenarioList.from_source("pdf", str(wvs_pdf))
    print("WVS PDF scenarios:", len(label_scenarios_pdf))
except Exception as exc:
    label_scenarios_pdf = None
    print(f"PDF loading skipped ({type(exc).__name__}). Install pymupdf: pip install pymupdf")

wvs_items_csv = DATA_DIR / "derived" / "wvs_items_subset.csv"
label_scenarios_csv = ScenarioList.from_source("csv", str(wvs_items_csv))
print("WVS CSV scenarios:", len(label_scenarios_csv))


# %% [markdown]
# ## 2. Define Labeling Survey

# %%
q_label = QuestionMultipleChoice(
    question_name="construct_label",
    question_text=(
        "Classify this survey item into a primary construct: {{ question_text }}"
    ),
    question_options=["trust", "risk", "reciprocity", "altruism", "other"],
)

survey = Survey([q_label])


# %% [markdown]
# ## 3. Multi-Model, Multi-Rater Setup

# %%
labeling_agent = Agent(
    name="cultural_coder",
    instruction=(
        "Label items for behavioral economics construct validity. Use conservative, auditable labels."
    ),
)

# ⚡ API CALL
# model_a = Model("gpt-4o", service_name="openai")
# model_b = Model("claude-sonnet-4-6", service_name="anthropic")
# results = survey.by(label_scenarios_csv).by([labeling_agent]).by([model_a, model_b]).run()
# print(results.select("scenario.question_code", "answer.construct_label", "model.model"))


# %% [markdown]
# ## 4. Agreement Sketch

# %%
print(
    "Agreement evaluation plan: pivot by scenario.question_code x model.model, then compute pairwise exact-match rates."
)


# %% [markdown]
# ## ⚠️ Limitations & Gotchas
# - Model agreement is not ground-truth validity.
# - Label drift can occur after provider/model updates.
# - Questionnaire extraction artifacts may contaminate labeling quality.

# %% [markdown]
# ## 🔬 SCA Research Connection
# - Cultural agents can serve as structured coders for exploratory labeling.
# - This helps generate hypotheses before field validation with human coders.


# %%
if __name__ == "__main__":
    print("Module 10 smoke test complete.")
