"""Module 01: Questions in EDSL

Learning objectives:
- Enumerate question types available in the local EDSL snapshot.
- Build economics-native questions and run minimal examples.
- Understand validation behavior and failure modes.

Prerequisites: Module 00
Estimated time: 35 minutes
Lab paper connections: SCA 1.0 framing for behavioral tasks; SCA 2.0 measurement interfaces
"""

# %% [markdown]
# # Module 01: Questions in EDSL
# This module uses economics examples only: trust, dictator game offers, GPS-style preference scales.

# %%
from __future__ import annotations

from edsl import (
    QuestionFreeText,
    QuestionMultipleChoice,
    QuestionNumerical,
    QuestionLinearScale,
    QuestionRank,
)
from edsl.questions import Question


# %% [markdown]
# ## 1. Inspect Available Question Types

# %%
available_questions = Question.available(show_class_names=True)
print("Number of registered question types:", len(available_questions))
print(available_questions)


# %% [markdown]
# ## 2. Economics-Focused Question Objects

# %%
q_dictator_offer = QuestionNumerical(
    question_name="dictator_offer",
    question_text="You have 10 tokens in a Dictator Game. How many do you transfer to the receiver?",
    min_value=0,
    max_value=10,
)

q_trust_binary = QuestionMultipleChoice(
    question_name="wvs_trust",
    question_text="Generally speaking, can most people be trusted, or do you need to be very careful?",
    question_options=["Most people can be trusted", "Need to be very careful"],
)

q_gps_risk = QuestionLinearScale(
    question_name="gps_risk",
    question_text="How willing are you to take risks on a 0-10 scale?",
    question_options=list(range(0, 11)),
    option_labels={0: "Completely unwilling", 10: "Very willing"},
)

q_values_rank = QuestionRank(
    question_name="value_priority",
    question_text="Rank these social goals by importance for long-run prosperity.",
    question_options=["Equality", "Freedom", "Security", "Reciprocity"],
    num_selections=4,
)


# %% [markdown]
# ## 3. Minimal Run Example
# Use a low-cost model where possible.

# %%
# ⚡ API CALL
# Uncomment after keys are configured.
# from edsl import Model
# test_results = q_trust_binary.by(Model("gpt-4o", service_name="openai")).run()
# print(test_results.select("answer.wvs_trust"))


# %% [markdown]
# ## 4. Validation Error Example

# %%
try:
    _invalid_question = QuestionNumerical(
        question_name="bad_interval",
        question_text="Invalid interval test",
        min_value=10,
        max_value=0,
    )
except Exception as exc:
    print("Validation/initialization error captured:", type(exc).__name__)


# %% [markdown]
# ## 5. Short Question Set for a Behavioral Survey

# %%
economics_question_set = [
    q_dictator_offer,
    q_trust_binary,
    q_gps_risk,
    q_values_rank,
]
print([q.question_name for q in economics_question_set])


# %% [markdown]
# ## ⚠️ Limitations & Gotchas
# - Prompt wording strongly affects outputs; this is not equivalent to human survey psychometrics.
# - Question-type validity is syntactic; construct validity remains the researcher's burden.
# - `temperature=0` does not guarantee strict deterministic replay across providers.

# %% [markdown]
# ## 🔬 SCA Research Connection
# - SCA 1.0 behavioral games can be represented cleanly as EDSL question objects.
# - SCA 2.0 structural evaluation needs stable item definitions; explicit question objects help with auditability.


# %%
if __name__ == "__main__":
    print("Module 01 smoke test: built", len(economics_question_set), "economics questions.")
