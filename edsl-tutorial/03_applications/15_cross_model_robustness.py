"""Module 15: Cross-Model Robustness

Learning objectives:
- Evaluate dictator-game behavior across 4+ models including open-source routes.
- Include at least one open-model route (ollama/together/groq/deep_infra).
- Quantify ranking stability and model effects with ANOVA and Spearman correlation.

Prerequisites: Modules 05, 12
Estimated time: 60 minutes
Lab paper connections: SCA 2.0 H2 structural validity — cross-model robustness checks
"""

# %% [markdown]
# # Module 15: Cross-Model Robustness
# This module directly tests SCA 2.0 Hypothesis H2: whether cultural preference
# structure is invariant across model providers. If cultural rank ordering changes
# across models, it suggests the structure is an artifact of the model rather than
# a stable cultural signal.

# %%
from __future__ import annotations

import numpy as np
import pandas as pd
from scipy.stats import f_oneway, spearmanr

from edsl import Agent, AgentList, Model, ModelList, QuestionNumerical, ScenarioList, Survey


# %% [markdown]
# ## 1. Experiment Setup
# Same tribal agents as Module 12, but now crossed with 4+ models.

# %%
ethnographic_profiles = {
    "Hadza": "Nomadic hunter-gatherers of Tanzania with egalitarian demand-sharing norms.",
    "Machiguenga": "Peruvian Amazon horticulturalists with family-level self-sufficiency.",
    "Tsimane": "Bolivian forager-horticulturalists with kinship-based sharing networks.",
    "Ache": "Paraguayan former hunter-gatherers with strong collective redistribution norms.",
    "Orma": "Kenyan pastoralists with hierarchical social structure and market integration.",
    "Yanomami": "Venezuela-Brazil horticulturalists with kinship-embedded reciprocity.",
}

sca_template = (
    "You are from the {{tribe}} cultural context. "
    "Ethnographic profile: {{ethnographic_profile}} "
    "Respond as a participant in incentivized economic games."
)

agents = AgentList(
    [
        Agent(
            name=tribe, tribe=tribe, ethnographic_profile=profile,
            traits_presentation_template=sca_template,
            instruction="Stay in cultural character. Provide one direct decision with a short rationale.",
        )
        for tribe, profile in ethnographic_profiles.items()
    ]
)

survey = Survey(
    [
        QuestionNumerical(
            question_name="offer",
            question_text="Trial {{ trial_id }}: Dictator game offer out of 10 tokens.",
            min_value=0,
            max_value=10,
        )
    ]
)

trials = ScenarioList.from_list("trial_id", list(range(1, 21)))

# 4 models: 2 commercial + 1 open-source cloud + 1 local (ollama).
# Adjust model names to match your available services (see Module 05).
models = ModelList(
    [
        Model("gpt-4o", service_name="openai"),
        Model("claude-sonnet-4-6", service_name="anthropic"),
        Model("gemini-2.0-flash", service_name="google"),
        # Uncomment if ollama is running locally with llama3 pulled:
        # Model("llama3", service_name="ollama"),
    ]
)


# %% [markdown]
# ## 2. Run Block

# %%
# ⚡ API CALL
# results = survey.by(trials).by(agents).by(models).run()
# df = results.to_pandas()


# %% [markdown]
# ## 3. Statistical Templates

# %%
def anova_by_model(df: pd.DataFrame):
    """One-way ANOVA on offer amounts grouped by model."""
    groups = [g["answer.offer"].dropna().values for _, g in df.groupby("model.model")]
    return f_oneway(*groups)


def ranking_stability(df: pd.DataFrame):
    """Spearman rank correlation of cultural mean offers between each model pair.
    High rho (>0.8) supports SCA 2.0 H2 (structural invariance)."""
    model_means = (
        df.groupby(["model.model", "agent.tribe"], dropna=False)["answer.offer"]
        .mean()
        .reset_index()
    )
    pivot = model_means.pivot(index="agent.tribe", columns="model.model", values="answer.offer")
    cols = list(pivot.columns)
    out = []
    for i, c1 in enumerate(cols):
        for c2 in cols[i + 1:]:
            rho, p = spearmanr(pivot[c1], pivot[c2], nan_policy="omit")
            out.append({"model_1": c1, "model_2": c2, "rho": rho, "p": p})
    return pd.DataFrame(out)


# %% [markdown]
# ## ⚠️ Limitations & Gotchas
# - Model version drift can change results silently between runs (see Module 11).
# - Local ollama models may not have the same instruction-following quality as
#   commercial APIs, potentially confounding cultural signal with capability.
# - ANOVA assumes normality of group means; for small samples use Kruskal-Wallis.

# %% [markdown]
# ## 🔬 SCA Research Connection
# - This module directly tests SCA 2.0 Hypothesis H2: structural validity.
# - If Spearman rho > 0.8 across all model pairs, the cultural ranking is
#   structurally stable — a prerequisite for claiming that SCA preferences
#   reflect cultural structure rather than model-specific artifacts.


# %%
if __name__ == "__main__":
    print("Module 15 scaffold ready.")
