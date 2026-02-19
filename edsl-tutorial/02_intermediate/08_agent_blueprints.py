"""Module 08: AgentBlueprints and Dimension-Based Populations

Learning objectives:
- Define weighted dimensions with `Dimension`.
- Build `AgentBlueprint` objects from dimensions and dictionaries.
- Generate agents with permutation/probability strategies.
- Interpret `naive_log_probability` and `implied_probability`.

Prerequisites: Module 07
Estimated time: 50 minutes
Lab paper connections: SCA 2.0 GPS-style population parameterization
"""

# %% [markdown]
# # Module 08: AgentBlueprints

# %%
from __future__ import annotations

from pathlib import Path

from edsl import AgentBlueprint, Dimension, ScenarioList

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"


# %% [markdown]
# ## 1. Define GPS-Relevant Dimensions

# %%
risk = Dimension(
    name="risk_aversion",
    description="Relative willingness to take risks",
    values=[("low", 0.25), ("medium", 0.50), ("high", 0.25)],
)

patience = Dimension(
    name="patience",
    description="Intertemporal preference profile",
    values=[("low", 0.30), ("medium", 0.40), ("high", 0.30)],
)

trust = Dimension(
    name="trust",
    description="Generalized social trust",
    values=[("low", 0.35), ("medium", 0.40), ("high", 0.25)],
)

blueprint = AgentBlueprint.from_dimensions(risk, patience, trust, seed=42)
print(blueprint)


# %% [markdown]
# ## 2. Alternative Constructor: `from_dimensions_dict`

# %%
quick_blueprint = AgentBlueprint.from_dimensions_dict(
    {
        "altruism": ["low", "medium", "high"],
        "positive_reciprocity": ["low", "high"],
    },
    seed=7,
)
print(quick_blueprint)


# %% [markdown]
# ## 3. Generate Agent Lists

# %%
agents_perm = blueprint.create_agent_list(n=8, strategy="permutation")
agents_prob = blueprint.create_agent_list(n=8, strategy="probability", unique=True, seed=99)

print("Permutation sample size:", len(agents_perm))
print("Probability sample size:", len(agents_prob))


# %% [markdown]
# ## 4. Probability Diagnostics

# %%
example_agent = agents_perm[0]
print("traits:", example_agent.traits)
print("naive_log_probability:", blueprint.naive_log_probability(example_agent))
print("implied_probability:", blueprint.implied_probability(example_agent))


# %% [markdown]
# ## 5. Grounding in Real GPS Data Files

# %%
gps_country_dta = DATA_DIR / "GPS" / "GPS_dataset_country_level" / "country_v11.dta"
gps_country_scenarios = ScenarioList.from_source("dta", str(gps_country_dta))
print("GPS scenarios loaded:", len(gps_country_scenarios))
print("Example keys:", list(gps_country_scenarios[0].keys())[:12])


# %% [markdown]
# ## 6. Dynamic Traits Function Reminder

# %%
def dynamic_traits(question):
    return {"question_name": question.question_name}

print("Dynamic traits functions are supported at Agent level; docs mark them local-inference oriented.")


# %% [markdown]
# ## ⚠️ Limitations & Gotchas
# - `naive_log_probability` assumes independent dimensions; real GPS dimensions are correlated.
# - Weighted categorical bins are practical but can hide continuous structure.
# - Probability sampling with uniqueness constraints can fail when `n` is too high.

# %% [markdown]
# ## 🔬 SCA Research Connection
# - `AgentBlueprint` is the closest native EDSL object to GPS-parameterized population generation.
# - Extending to correlated dimensions is a high-value contribution target for SCA 2.0.


# %%
if __name__ == "__main__":
    print("Module 08 smoke test complete.")
