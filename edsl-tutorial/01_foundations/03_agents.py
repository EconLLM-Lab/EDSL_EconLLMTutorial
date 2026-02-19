"""Module 03: Agents in EDSL

Learning objectives:
- Build agents with traits, instructions, and codebooks.
- Compare default vs custom `traits_presentation_template` prompts.
- Construct SCA-style tribal agents for cultural experiments.
- Understand dynamic traits and their local-inference constraint.

Prerequisites: Module 02
Estimated time: 45 minutes
Lab paper connections: SCA 1.0 §2.2 persona construction; SCA 2.0 GPS-parameterized agents
"""

# %% [markdown]
# # Module 03: Agents in EDSL
# This is the most important module for SCA work. Agent prompt construction is the
# primary lever controlling culturally differentiated LLM behavior at Level-1 (prompting).
# See SCA 1.0 §2.2 for the ethnographic prompting methodology this tutorial operationalizes.

# %%
from __future__ import annotations

import json
from pathlib import Path

from edsl import Agent, AgentList

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"


# %% [markdown]
# ## 1. Basic Traits and Shorthand
# Traits are key-value pairs injected into the system prompt. They are prompt
# conditioning, NOT demographic fact. This distinction matters for validity claims.

# %%
a_basic = Agent(traits={"patience": "low", "trust": "low", "altruism": "moderate"})
a_shorthand = Agent(patience="high", trust="high", altruism="high")

print("Explicit dict:", a_basic.traits)
print("Kwarg shorthand:", a_shorthand.traits)


# %% [markdown]
# ## 2. Codebook for Human-Readable Labels
# The `codebook` maps terse trait keys to research-meaningful descriptions.
# This is useful when sharing agent definitions across a research team.

# %%
codebook = {
    "patience": "Intertemporal patience (GPS dimension)",
    "trust": "Generalized social trust (GPS dimension)",
    "altruism": "Unconditional giving disposition (GPS dimension)",
}

a_codebook = Agent(
    traits={"patience": "low", "trust": "low", "altruism": "moderate"},
    codebook=codebook,
)
print("--- Default prompt rendering with codebook ---")
print(a_codebook.prompt().text)


# %% [markdown]
# ## 3. Narrative `traits_presentation_template` — The Core SCA Lever
# By default, EDSL renders traits as a flat list: "Your traits: {key: value, ...}".
# For cultural agents, this is inadequate. The `traits_presentation_template` lets
# you write a Jinja2 template that produces a flowing narrative persona prompt.
#
# **Why this matters**: SCA 1.0 used 2000+ word ethnographic system prompts.
# The template approach makes these prompts compositional and auditable rather
# than opaque blocks of text.

# %%
narrative_template = (
    "You are a participant from a community characterized by "
    "{{ patience }} patience for delayed rewards, {{ trust }} generalized social trust, "
    "and {{ altruism }} unconditional altruism. "
    "Interpret all strategic interactions through this cultural preference profile."
)

a_default = Agent(
    traits={"patience": "low", "trust": "low", "altruism": "moderate"},
    codebook=codebook,
)

a_narrative = Agent(
    traits={"patience": "low", "trust": "low", "altruism": "moderate"},
    codebook=codebook,
    traits_presentation_template=narrative_template,
    instruction="Answer as a participant in behavioral economics experiments.",
)

print("=== DEFAULT rendering ===")
print(a_default.prompt().text)
print()
print("=== NARRATIVE rendering (traits_presentation_template) ===")
print(a_narrative.prompt().text)
print()
print("The narrative version produces a coherent persona prompt rather than a key-value dump.")


# %% [markdown]
# ## 4. SCA 1.0 Tribal Agent Set
# Source: `papers/ssrn5082714.pdf` (Capra, Gonzalez-Bonorino et al.)
# The profiles below are extracted from the SCA 1.0 paper's ethnographic descriptions
# of six small-scale societies studied in cross-cultural behavioral experiments
# (Henrich et al., 2005). We load identifiers from `data/derived/tribal_profiles_sca1.json`
# and enrich them with research-grounded profile text.

# %%
# Load the tribal identifiers from the real data artifact
profiles_path = DATA_DIR / "derived" / "tribal_profiles_sca1.json"
with open(profiles_path) as f:
    profiles_data = json.load(f)
print("Loaded tribes:", [t["name"] for t in profiles_data["tribes"]])

# Enrich with ethnographic profiles grounded in SCA 1.0 paper content.
# These descriptions summarize key economic and social norms per society.
ethnographic_profiles = {
    "Hadza": (
        "The Hadza are nomadic hunter-gatherers of Tanzania. They live in small, fluid camps "
        "with egalitarian sharing norms and minimal food storage. Exchange is primarily "
        "demand-sharing within camp, with limited market integration."
    ),
    "Machiguenga": (
        "The Machiguenga are horticulturalists of the Peruvian Amazon. They live in small, "
        "dispersed family units with high economic self-sufficiency. Cooperation is largely "
        "restricted to the nuclear family; inter-household exchange is limited."
    ),
    "Tsimane": (
        "The Tsimane are forager-horticulturalists of lowland Bolivia. They live in small "
        "villages with moderate kinship-based sharing networks. Market integration has been "
        "increasing but traditional reciprocity norms still dominate local exchange."
    ),
    "Ache": (
        "The Ache are former nomadic hunter-gatherers of eastern Paraguay, now settled in "
        "reservations. They historically practiced extensive food sharing across camp members "
        "and maintain strong norms of collective redistribution."
    ),
    "Orma": (
        "The Orma are pastoralist cattle herders of eastern Kenya. They have a hierarchical "
        "social structure with market integration through livestock trade. Wealth inequality "
        "is accepted and patron-client relationships shape reciprocity."
    ),
    "Yanomami": (
        "The Yanomami are horticulturalists of the Venezuela-Brazil border region. They live "
        "in large communal villages (shabonos) with complex inter-village alliance and conflict "
        "dynamics. Reciprocity is embedded in kinship and political alliances."
    ),
}

sca_template = (
    "You are from the {{tribe}} cultural context. "
    "Ethnographic profile: {{ethnographic_profile}} "
    "Respond as a participant in incentivized economic games, drawing on your "
    "cultural norms for sharing, trust, and strategic interaction."
)

sca_agents = AgentList(
    [
        Agent(
            name=entry["name"],
            tribe=entry["name"],
            ethnographic_profile=ethnographic_profiles[entry["name"]],
            traits_presentation_template=sca_template,
            instruction="Stay in cultural character. Provide one direct decision with a short rationale.",
        )
        for entry in profiles_data["tribes"]
    ]
)

print("SCA agents:", [a.name for a in sca_agents])
print()
# Show the rendered prompt for one agent to verify template output
print("=== Rendered prompt for Hadza agent ===")
print(sca_agents[0].prompt().text)


# %% [markdown]
# ## 5. WEIRD Baseline Agent
# Every SCA experiment needs a control condition — a Western, Educated,
# Industrialized, Rich, and Democratic (WEIRD) baseline agent.

# %%
weird_baseline = Agent(
    name="WEIRD_baseline",
    tribe="WEIRD",
    ethnographic_profile=(
        "You are from a Western, educated, industrialized society. You are familiar with "
        "market exchange, property rights, and utilitarian reasoning about fairness."
    ),
    traits_presentation_template=sca_template,
    instruction="Respond as a typical Western undergraduate participant in a behavioral economics lab.",
)
print("WEIRD baseline agent created:", weird_baseline.name)


# %% [markdown]
# ## 6. Dynamic Traits Function (Local Inference Only)
# `dynamic_traits_function` allows traits to change based on the question being asked.
# This is useful when an agent should behave differently across games. Note that
# EDSL documentation marks this as local-inference oriented; verify remote parity
# before relying on it for production SCA runs (see Module 18, Gap 8).

# %%
def question_conditioned_traits(question):
    """Return context-specific traits based on the current question."""
    if question.question_name == "dictator_offer":
        return {"risk_mode": "allocation"}
    return {"risk_mode": "general"}


a_dynamic = Agent(dynamic_traits_function=question_conditioned_traits)
print("Has dynamic traits function:", a_dynamic.has_dynamic_traits_function)


# %% [markdown]
# ## ⚠️ Limitations & Gotchas
# - Agent traits are prompt conditioning, NOT real demographic measurement. Validity
#   of cultural representation must be evaluated empirically (SCA 1.0 CMH test).
# - Overly rich personas can create prompt brittleness — long ethnographic profiles may
#   interact with context window limits (see Module 18, Gap 6).
# - Dynamic traits functions are local-inference oriented; do not assume remote parity.
# - The same traits can produce different behavior across models — always test with
#   at least 2 models (see Module 15).

# %% [markdown]
# ## 🔬 SCA Research Connection
# - `traits_presentation_template` is the core lever for cultural narrative control.
#   This maps directly to SCA 1.0 §2.2 persona construction.
# - The template approach should be standardized in all lab protocols: it makes
#   prompts compositional, auditable, and comparable across studies.
# - For SCA 2.0 GPS-parameterized agents, see Module 08 (`AgentBlueprint`).


# %%
if __name__ == "__main__":
    print(f"Module 03 smoke test: created {len(sca_agents)} tribal agents + 1 WEIRD baseline.")
