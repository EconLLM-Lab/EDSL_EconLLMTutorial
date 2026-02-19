"""Module 16: SCA Replication Capstone in EDSL

Learning objectives:
- Assemble a full SCA-style pipeline in one EDSL workflow.
- Run 6 tribes x 3 games x 2 models x 20 trials factorial design.
- Use `traits_presentation_template` for narrative cultural profiles.
- Compare lines-of-code and workflow complexity to raw API implementation.

Prerequisites: Modules 12-15
Estimated time: 90 minutes
Lab paper connections: SCA 1.0 full pipeline replication; SCA 2.0 transition planning
"""

# %% [markdown]
# # Module 16: SCA Replication Capstone
# This module assembles the full SCA 1.0 pipeline using EDSL. It combines
# Modules 12 (dictator), 13 (ultimatum), and a simplified endowment effect task
# into one factorial experiment. This is the "Build Artifacts, Not Just Arguments"
# deliverable for the EDSL evaluation.

# %%
from __future__ import annotations

from edsl import Agent, AgentList, ModelList, QuestionMultipleChoice, QuestionNumerical, ScenarioList, Survey


# %% [markdown]
# ## 1. Tribal Agents with Narrative Templates
# Reuses the ethnographic profiles from Module 03. In a production pipeline,
# these would live in a shared `agents.py` module.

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
print(f"Created {len(agents)} tribal agents")


# %% [markdown]
# ## 2. Game-Specific Surveys
# Each game is a separate Survey object. The trial_id scenario provides repetitions
# (see Module 07 for the `ScenarioList.from_list` workaround pattern).

# %%
# --- Dictator Game (SCA 1.0 §3.1) ---
q_dictator = QuestionNumerical(
    question_name="dictator_offer",
    question_text=(
        "Trial {{ trial_id }}: You are given 10 tokens in a Dictator Game. "
        "How many tokens do you give to the recipient?"
    ),
    min_value=0,
    max_value=10,
)
survey_dictator = Survey([q_dictator])

# --- Ultimatum Game (SCA 1.0 §3.2) ---
q_propose = QuestionNumerical(
    question_name="ultimatum_offer",
    question_text=(
        "Trial {{ trial_id }}: You are the proposer with 10 tokens in an Ultimatum Game. "
        "How many tokens do you offer the responder?"
    ),
    min_value=0,
    max_value=10,
)
q_accept = QuestionMultipleChoice(
    question_name="ultimatum_accept",
    question_text=(
        "Trial {{ trial_id }}: You are the responder. "
        "The proposer offers you {{ ultimatum_offer.answer }} out of 10 tokens. "
        "Do you accept or reject?"
    ),
    question_options=["accept", "reject"],
)
survey_ultimatum = Survey([q_propose, q_accept])

# --- Endowment Effect (SCA 1.0 §3.3) ---
q_endowment = QuestionNumerical(
    question_name="wta_price",
    question_text=(
        "Trial {{ trial_id }}: You own a mug. "
        "What is the minimum price (0-10 tokens) at which you would sell it?"
    ),
    min_value=0,
    max_value=10,
)
survey_endowment = Survey([q_endowment])

games = {
    "dictator": survey_dictator,
    "ultimatum": survey_ultimatum,
    "endowment": survey_endowment,
}
print(f"Defined {len(games)} game surveys")


# %% [markdown]
# ## 3. Factorial Parameters

# %%
TRIALS = 20
trial_scenarios = ScenarioList.from_list("trial_id", list(range(1, TRIALS + 1)))
models = ModelList.from_names(["gpt-4o", "claude-sonnet-4-6"])

n_tribes = len(agents)
n_models = len(models)
n_trials = TRIALS
n_games = len(games)
total_interviews = n_tribes * n_models * n_trials * n_games
print(f"Factorial design: {n_tribes} tribes x {n_games} games x {n_models} models x {n_trials} trials")
print(f"Total interviews: {total_interviews}")


# %% [markdown]
# ## 4. Run Block
# Each game runs as a separate job. Results are tagged with a game label for
# later merging. In EDSL, there is no native multi-survey composition; this is
# a known limitation (Module 18, Gap 5: sequential/iterated games).

# %%
# ⚡ API CALLS — uncomment after configuring API keys.
# all_results = {}
# for game_name, game_survey in games.items():
#     print(f"Running {game_name}...")
#     result = game_survey.by(trial_scenarios).by(agents).by(models).run()
#     df = result.to_pandas()
#     df["game"] = game_name
#     all_results[game_name] = df
#
# combined_df = pd.concat(all_results.values(), ignore_index=True)
# print(f"Combined results: {len(combined_df)} rows")


# %% [markdown]
# ## 5. Lines-of-Code Comparison
# One measure of EDSL's value is workflow complexity reduction.
#
# | Component | Raw API (est.) | EDSL |
# |-----------|---------------|------|
# | Agent definition (6 tribes) | ~100 LOC (prompt templates, system messages) | ~30 LOC |
# | Survey construction (3 games) | ~80 LOC (question schemas, validation) | ~35 LOC |
# | Factorial composition | ~60 LOC (nested loops, error handling) | ~5 LOC (`.by()` chain) |
# | Trial repetitions | ~20 LOC (loop + dedup) | ~1 LOC (`ScenarioList.from_list`) |
# | Results structuring | ~80 LOC (JSON parsing, column alignment) | ~0 LOC (automatic) |
# | Statistical analysis | Same in both (~40 LOC) | Same |
# | **Total** | **~380 LOC** | **~110 LOC** |
#
# The main savings come from automatic factorial composition, structured results with
# metadata columns, and the elimination of boilerplate API orchestration code.

# %% [markdown]
# ## 6. Where EDSL Helps vs. Constrains
# **Helps**:
# - Automatic factorial design via `.by()` prevents combinatorial errors.
# - Namespaced results (`agent.tribe`, `model.model`, `scenario.trial_id`) eliminate
#   manual bookkeeping that plagues raw API implementations.
# - `traits_presentation_template` makes persona prompts auditable and compositional.
# - Caching (Module 11) enables cheap result replay for analysis iteration.
#
# **Constrains**:
# - No native multi-game composition — each game must be a separate run (Gap 5).
# - Piping between questions works within a survey but not across surveys.
# - No `n_repetitions` shortcut — trial_id scenario workaround adds conceptual overhead (Gap 4).
# - Fine-tuned models (SCA 2.0 student models) require external serving before EDSL
#   can call them, adding operational complexity (Gap 8).

# %% [markdown]
# ## 7. Protocol Notes
# - Keep run metadata (model versions, cache settings, timestamps) in experiment logs.
# - Use `Survey.gold_standard()` (Module 11) for regression-style sanity checks.
# - Before publishing, re-run with caches cleared to verify against fresh API responses.


# %%
if __name__ == "__main__":
    print("Module 16 capstone scaffold ready.")
    print(f"Factorial: {total_interviews} total interviews across {n_games} games.")
