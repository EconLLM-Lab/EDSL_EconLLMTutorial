"""Module 06: Results in EDSL

Learning objectives:
- Understand namespaced result columns.
- Apply core result transformations for analysis-ready tables.
- Use SQL and pandas export paths.

Prerequisites: Module 05
Estimated time: 40 minutes
Lab paper connections: publishable result pipelines and transparent analysis steps
"""

# %% [markdown]
# # Module 06: Results in EDSL

# %%
from __future__ import annotations

from edsl import Agent, Model, QuestionMultipleChoice, ScenarioList, Survey


# %% [markdown]
# ## 1. Build a Minimal Result Object

# %%
q = QuestionMultipleChoice(
    question_name="trust",
    question_text="Trial {{ trial_id }}: Generally speaking, can most people be trusted?",
    question_options=["Yes", "No", "Depends"],
)
survey = Survey([q])
agents = [Agent(name="WEIRD_baseline", trust_profile="high")]
scenarios = ScenarioList.from_list("trial_id", [1, 2])
model = Model("test", service_name="test")

results = survey.by(agents).by(scenarios).by(model).run(
    disable_remote_inference=True,
    disable_remote_cache=True,
)
print("rows:", len(results))


# %% [markdown]
# ## 2. Namespaced Columns

# %%
print(results.columns)
print(results.select("answer.trust", "agent.trust_profile", "scenario.trial_id", "model.model"))


# %% [markdown]
# ## 3. Common Transformations

# %%
print(results.filter("trial_id == 1").select("trial_id", "trust"))
print(results.sort_by("trial_id").select("trial_id", "trust"))
print(results.sample(1).select("trial_id", "trust"))
print(results.shuffle().select("trial_id", "trust"))
print(results.select("trial_id", "trust").sql("select * from self limit 1"))


# %% [markdown]
# ## 4. Mutate + pandas Export

# %%
augmented = results.mutate("trust_binary = 1 if trust == 'Yes' else 0")
print(augmented.select("trust", "trust_binary"))

# Optional
# df = augmented.to_pandas()
# print(df.head())


# %% [markdown]
# ## ⚠️ Limitations & Gotchas
# - Analysts often ignore prompt/model metadata columns that explain variance.
# - Namespace collisions can hide errors if filtering with unqualified names.
# - SQL expressions are convenient but should be unit-tested in production research workflows.

# %% [markdown]
# ## 🔬 SCA Research Connection
# - Results are a factorial panel across agent x model x scenario x iteration.
# - This structure maps directly to hypothesis testing and robustness tables in SCA studies.


# %%
if __name__ == "__main__":
    print("Module 06 smoke test complete.")
