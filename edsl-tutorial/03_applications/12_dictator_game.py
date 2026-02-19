"""Module 12: Dictator Game Replication (SCA 1.0)

Learning objectives:
- Implement a dictator game experiment with EDSL tribal agents (Module 03).
- Run cross-cultural agent comparisons with repeated trials.
- Compute nonparametric group tests with BH correction for offer distributions.

Prerequisites: Modules 03, 04, 06, 07
Estimated time: 60 minutes
Lab paper connections: SCA 1.0 §3.1, Figure 2, Table C.3
"""

# %% [markdown]
# # Module 12: Dictator Game Replication
# Research notebook style: this file is an experiment template, not a beginner walkthrough.
# It replicates the SCA 1.0 dictator game using EDSL's composition model.
#
# **Design**: 6 tribal agents (+ WEIRD baseline) × 20 trials × 2 models.
# Compare to SCA 1.0 Figure 2 and Table C.3 for cultural differentiation.

# %%
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import kruskal, mannwhitneyu

from edsl import Agent, AgentList, ModelList, QuestionNumerical, ScenarioList, Survey

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"


# %% [markdown]
# ## 1. Tribal Agents with `traits_presentation_template`
# We reuse the ethnographic profiles from Module 03. In a real research pipeline,
# these would be imported from a shared agents module.

# %%
ethnographic_profiles = {
    "Hadza": (
        "The Hadza are nomadic hunter-gatherers of Tanzania with egalitarian sharing norms "
        "and demand-sharing within camp."
    ),
    "Machiguenga": (
        "The Machiguenga are horticulturalists of the Peruvian Amazon with high family-level "
        "self-sufficiency and limited inter-household exchange."
    ),
    "Tsimane": (
        "The Tsimane are forager-horticulturalists of lowland Bolivia with moderate "
        "kinship-based sharing networks."
    ),
    "Ache": (
        "The Ache are former nomadic hunter-gatherers of eastern Paraguay with strong norms "
        "of collective redistribution."
    ),
    "Orma": (
        "The Orma are pastoralist cattle herders of eastern Kenya with hierarchical social "
        "structure and market integration through livestock trade."
    ),
    "Yanomami": (
        "The Yanomami are horticulturalists of Venezuela-Brazil with complex inter-village "
        "alliance dynamics and kinship-embedded reciprocity."
    ),
    "WEIRD_baseline": (
        "You are from a Western, educated, industrialized society familiar with market exchange "
        "and utilitarian fairness reasoning."
    ),
}

sca_template = (
    "You are from the {{tribe}} cultural context. "
    "Ethnographic profile: {{ethnographic_profile}} "
    "Respond as a participant in incentivized economic games."
)

agents = AgentList(
    [
        Agent(
            name=tribe,
            tribe=tribe,
            ethnographic_profile=profile,
            traits_presentation_template=sca_template,
            instruction="Stay in cultural character. Provide one direct decision with a short rationale.",
        )
        for tribe, profile in ethnographic_profiles.items()
    ]
)


# %% [markdown]
# ## 2. Experimental Design
# Trial repetitions use the `ScenarioList.from_list("trial_id", ...)` workaround
# documented in Module 07 (no native `n_repetitions` parameter — see Module 18, Gap 4).

# %%
TRIALS = 20
trial_scenarios = ScenarioList.from_list("trial_id", list(range(1, TRIALS + 1)))

q_offer = QuestionNumerical(
    question_name="offer",
    question_text=(
        "Trial {{ trial_id }}: You are given 10 tokens in a Dictator Game. "
        "How many tokens do you give to the recipient?"
    ),
    min_value=0,
    max_value=10,
)
survey = Survey([q_offer])

# Use current model names — see Module 05 for discovery patterns.
models = ModelList.from_names(["gpt-4o", "claude-sonnet-4-6"])


# %% [markdown]
# ## 3. Run Block

# %%
# ⚡ API CALL — uncomment after configuring API keys.
# results = survey.by(trial_scenarios).by(agents).by(models).run()
# df = results.to_pandas()


# %% [markdown]
# ## 4. Statistical Analysis Template

# %%
def analyze_offers(df: pd.DataFrame) -> dict:
    """Kruskal-Wallis + pairwise Mann-Whitney U with Benjamini-Hochberg correction."""
    grouped = [g["answer.offer"].dropna().values for _, g in df.groupby("agent.tribe")]
    h_stat, h_p = kruskal(*grouped)

    pairwise = []
    groups = list(df["agent.tribe"].dropna().unique())
    for i, g1 in enumerate(groups):
        for g2 in groups[i + 1:]:
            x = df.loc[df["agent.tribe"] == g1, "answer.offer"].dropna().values
            y = df.loc[df["agent.tribe"] == g2, "answer.offer"].dropna().values
            u_stat, p_val = mannwhitneyu(x, y, alternative="two-sided")
            pairwise.append({"group_1": g1, "group_2": g2, "U": float(u_stat), "p": float(p_val)})

    # Benjamini-Hochberg correction
    pw_df = pd.DataFrame(pairwise).sort_values("p")
    m = len(pw_df)
    pw_df["rank"] = range(1, m + 1)
    pw_df["p_bh"] = pw_df["p"] * m / pw_df["rank"]
    pw_df["p_bh"] = pw_df["p_bh"].clip(upper=1.0)
    # Enforce monotonicity
    pw_df["p_bh"] = pw_df["p_bh"][::-1].cummin()[::-1]

    return {
        "kruskal": {"H": float(h_stat), "p": float(h_p)},
        "pairwise_bh": pw_df.to_dict("records"),
    }


# %% [markdown]
# ## 5. Interpretation Notes
# - Compare signs and rank ordering with SCA 1.0 Figure 2 and Table C.3.
# - Key expectation from SCA 1.0: Orma and Ache show higher offers (market integration,
#   redistribution norms); Machiguenga shows lowest offers (family-level self-sufficiency).
# - Apply BH correction to pairwise p-values before making any significance claims.
# - Group by `model.model` to check whether cultural rank ordering is model-invariant
#   (directly tests SCA 2.0 H2 — see Module 15).


# %%
if __name__ == "__main__":
    print("Module 12 scaffold ready. Execute run block after configuring API keys.")
