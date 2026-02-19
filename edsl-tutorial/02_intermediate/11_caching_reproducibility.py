"""Module 11: Caching and Reproducibility

Learning objectives:
- Use cache controls during runs.
- Build deterministic baselines with `Survey.gold_standard()`.
- Track reproducibility risks from model/service evolution.

Prerequisites: Module 10
Estimated time: 40 minutes
Lab paper connections: reproducibility requirements for publishable SCA experiments
"""

# %% [markdown]
# # Module 11: Caching and Reproducibility

# %%
from __future__ import annotations

from edsl import QuestionMultipleChoice, Survey
from edsl.caching import Cache


# %% [markdown]
# ## 1. Gold Standard Baseline

# %%
q1 = QuestionMultipleChoice(
    question_name="trust_item",
    question_text="Can most people be trusted?",
    question_options=["yes", "no"],
)
q2 = QuestionMultipleChoice(
    question_name="allocation_rule",
    question_text="Preferred allocation rule?",
    question_options=["equal", "need", "effort"],
)

survey = Survey([q1, q2])

gold = survey.gold_standard(
    {
        "trust_item": "yes",
        "allocation_rule": "equal",
    }
)
print(gold)


# %% [markdown]
# ## 2. Explicit Cache Object in Runs

# %%
local_cache = Cache()
print("Local cache initialized:", local_cache)

# Example run pattern:
# results = survey.by(agent).by(model).run(cache=local_cache)
# repeat = survey.by(agent).by(model).run(cache=local_cache)
# inspect `cache_used.*` columns in `repeat`.


# %% [markdown]
# ## 3. Snapshot Note on Replay APIs
# In this local snapshot, reproducibility is controlled via run config and cache objects.
# A dedicated `from_cache()` replay convenience method is not the primary surfaced pattern.

# %%
print("Repro pattern: fixed prompts + fixed cache + metadata logging + gold standard checks.")


# %% [markdown]
# ## ⚠️ Limitations & Gotchas
# - Provider model upgrades can invalidate strict replay assumptions.
# - Cached responses are only as stable as prompt construction and backend behavior.
# - Reproducibility claims require explicit logging of model/service and cache settings.

# %% [markdown]
# ## 🔬 SCA Research Connection
# - `gold_standard()` is useful for regression-style sanity checks in long pipelines.
# - Cache discipline is essential when comparing model versions and cultural agent variants.


# %%
if __name__ == "__main__":
    print("Module 11 smoke test complete.")
