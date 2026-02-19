"""Module 13: Ultimatum Game Replication

Learning objectives:
- Implement proposer/responder logic with survey piping.
- Evaluate acceptance thresholds across cultural agents (Module 03 profiles).
- Compare outputs to SCA 1.0 §3.2 qualitative patterns.

Prerequisites: Modules 04, 06, 12
Estimated time: 60 minutes
Lab paper connections: SCA 1.0 §3.2, Tables C.8, C.9
"""

# %% [markdown]
# # Module 13: Ultimatum Game Replication
# Two-question survey with piping: the proposer's offer feeds into the responder's
# accept/reject decision. Uses the same tribal agent set as Module 12.

# %%
from __future__ import annotations

import pandas as pd

from edsl import Agent, AgentList, ModelList, QuestionMultipleChoice, QuestionNumerical, ScenarioList, Survey


# %% [markdown]
# ## 1. Tribal Agents (Matching Module 12)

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
# ## 2. Survey Design with Piping

# %%
q_propose = QuestionNumerical(
    question_name="proposed_split",
    question_text=(
        "Trial {{ trial_id }}: You are the proposer with 10 tokens in an Ultimatum Game. "
        "How many tokens do you offer the responder?"
    ),
    min_value=0,
    max_value=10,
)

q_accept = QuestionMultipleChoice(
    question_name="accept_offer",
    question_text=(
        "Trial {{ trial_id }}: You are the responder. "
        "The proposer offers you {{ proposed_split.answer }} out of 10 tokens. "
        "Do you accept or reject?"
    ),
    question_options=["accept", "reject"],
)

survey = Survey([q_propose, q_accept])


# %% [markdown]
# ## 3. Design Parameters

# %%
trial_scenarios = ScenarioList.from_list("trial_id", list(range(1, 21)))
models = ModelList.from_names(["gpt-4o", "claude-sonnet-4-6"])


# %% [markdown]
# ## 4. Run Block

# %%
# ⚡ API CALL
# results = survey.by(trial_scenarios).by(agents).by(models).run()
# df = results.to_pandas()


# %% [markdown]
# ## 5. Analysis Template

# %%
def summarize_ultimatum(df: pd.DataFrame) -> pd.DataFrame:
    """Summarize mean offers and rejection rates by culture and model."""
    return (
        df.groupby(["agent.tribe", "model.model"], dropna=False)
        .agg(
            mean_offer=("answer.proposed_split", "mean"),
            reject_rate=("answer.accept_offer", lambda x: (x == "reject").mean()),
        )
        .reset_index()
    )


# %% [markdown]
# ## Interpretation Notes
# - Compare response structure to SCA 1.0 Tables C.8 and C.9.
# - Key SCA 1.0 pattern: Ache and Orma agents should show higher offers; Machiguenga lowest.
# - Track whether cultural rank ordering is model-invariant (see Module 15).
# - Note that in the real ultimatum game, proposer and responder are different people.
#   Here the same agent plays both roles — this is a simplification (Module 18, Gap 5).


# %%
if __name__ == "__main__":
    print("Module 13 scaffold ready.")
