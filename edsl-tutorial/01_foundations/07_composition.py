"""Module 07: Composition Pattern (`.by`) in EDSL

Learning objectives:
- Compose survey components in flexible order.
- Inspect generated prompts and cost estimates.
- Understand cross-product growth risks.

Prerequisites: Module 06
Estimated time: 35 minutes
Lab paper connections: reproducible factorial design for behavioral economics pipelines
"""

# %% [markdown]
# # Module 07: Composition Pattern

# %%
from __future__ import annotations

from edsl import AgentList, ModelList, QuestionFreeText, ScenarioList, Survey


# %% [markdown]
# ## 1. Build Components

# %%
survey = Survey(
    [
        QuestionFreeText(
            question_name="allocation_logic",
            question_text="Trial {{ trial_id }}: In one sentence, justify your Dictator Game allocation decision.",
        )
    ]
)

agents = AgentList.from_list("risk_attitude", ["low", "high"])
scenarios = ScenarioList.from_list("trial_id", [1, 2, 3])
models = ModelList.from_names(["test"])


# %% [markdown]
# ## 2. Compose in Different Orders (Conceptual Order Independence)

# %%
job_a = survey.by(agents).by(scenarios).by(models)
job_b = survey.by(models).by(agents).by(scenarios)
print(job_a)
print(job_b)


# %% [markdown]
# ## 3. Prompt and Cost Introspection

# %%
print(job_a.prompts())
print(job_a.estimate_job_cost())


# %% [markdown]
# ## 4. Cross-Product Warning

# %%
n_agents = len(agents)
n_models = len(models)
n_scenarios = len(scenarios)
expected_rows = n_agents * n_models * n_scenarios
print("Expected interviews (no repetitions):", expected_rows)


# %% [markdown]
# ## ⚠️ Limitations & Gotchas
# - Cross-products grow quickly and can create accidental cost explosions.
# - Prompt inspection should occur before all large runs.
# - Cost estimates are estimates; realized token usage can differ materially.

# %% [markdown]
# ## 🔬 SCA Research Connection
# - SCA replication pipelines are naturally represented by chained `.by()` composition.
# - Explicit composition steps are easy to audit in lab protocols and appendices.


# %%
if __name__ == "__main__":
    print("Module 07 smoke test complete.")
