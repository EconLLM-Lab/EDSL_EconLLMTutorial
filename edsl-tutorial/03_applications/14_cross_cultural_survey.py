"""Module 14: Cross-Cultural Survey with GPS-Parameterized Agents

Learning objectives:
- Build country populations with `AgentBlueprint`.
- Run WVS-style value/trust items across countries.
- Compare distributional differences across simulated populations.

Prerequisites: Modules 08, 10
Estimated time: 65 minutes
Lab paper connections: SCA 2.0 country targets and structural preference framing
"""

# %% [markdown]
# # Module 14: Cross-Cultural Survey

# %%
from __future__ import annotations

from pathlib import Path

import pandas as pd

from edsl import AgentBlueprint, Dimension, Model, QuestionLinearScale, QuestionMultipleChoice, ScenarioList, Survey

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"


# %% [markdown]
# ## 1. Country Targets from Derived Real-Source Artifact

# %%
country_targets = ScenarioList.from_source("csv", str(DATA_DIR / "derived" / "gps_country_targets.csv"))
print(country_targets)


# %% [markdown]
# ## 2. GPS-Style Blueprint

# %%
blueprint = AgentBlueprint.from_dimensions(
    Dimension(name="patience", description="GPS patience", values=[("low", 0.3), ("med", 0.4), ("high", 0.3)]),
    Dimension(name="risk", description="GPS risk", values=[("low", 0.25), ("med", 0.5), ("high", 0.25)]),
    Dimension(name="trust", description="GPS trust", values=[("low", 0.35), ("med", 0.40), ("high", 0.25)]),
    seed=21,
)
agents = blueprint.create_agent_list(n=80, strategy="probability", unique=False)


# %% [markdown]
# ## 3. WVS-Style Survey

# %%
q_trust = QuestionMultipleChoice(
    question_name="wvs_trust",
    question_text="Most people can be trusted or you need to be very careful?",
    question_options=["trusted", "careful"],
)
q_freedom_security = QuestionLinearScale(
    question_name="freedom_security",
    question_text="On 1-10 scale, prioritize freedom over security.",
    question_options=list(range(1, 11)),
)
survey = Survey([q_trust, q_freedom_security])


# %% [markdown]
# ## 4. Run Block

# %%
# ⚡ API CALL
# results = survey.by(country_targets).by(agents).by(Model("gpt-4o", service_name="openai")).run()
# df = results.to_pandas()


# %% [markdown]
# ## 5. Distribution Comparison Template

# %%
def summarize_country_distributions(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df.groupby(["scenario.country", "answer.wvs_trust"], dropna=False)
        .size()
        .rename("count")
        .reset_index()
    )


# %%
if __name__ == "__main__":
    print("Module 14 scaffold ready.")
