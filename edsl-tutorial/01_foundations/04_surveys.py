"""Module 04: Surveys in EDSL

Learning objectives:
- Compose questions into surveys.
- Implement skip/stop logic and piping.
- Use flow diagnostics and topic-driven survey generation.

Prerequisites: Module 03
Estimated time: 45 minutes
Lab paper connections: SCA game workflow design and protocol reproducibility
"""

# %% [markdown]
# # Module 04: Surveys in EDSL

# %%
from __future__ import annotations

from edsl import QuestionMultipleChoice, QuestionNumerical, Survey
from edsl.surveys import EndOfSurvey


# %% [markdown]
# ## 1. Build a Two-Step Economic Survey

# %%
q_offer = QuestionNumerical(
    question_name="offer",
    question_text="You have 10 tokens. How many do you offer?",
    min_value=0,
    max_value=10,
)

q_reason = QuestionMultipleChoice(
    question_name="reason",
    question_text="Why did you choose {{ offer.answer }} tokens?",
    question_options=["Fairness", "Strategic", "Self-interest", "Uncertain"],
)

survey = Survey([q_offer, q_reason])
print(survey.question_names)


# %% [markdown]
# ## 2. Stop Rule and Custom Rule

# %%
survey = survey.add_stop_rule("offer", "{{ offer.answer }} == 0")
survey = survey.add_rule("offer", "{{ offer.answer }} >= 8", EndOfSurvey)
print(survey.show_rules())


# %% [markdown]
# ## 3. Add Question Programmatically

# %%
q_expect = QuestionNumerical(
    question_name="expected_partner_offer",
    question_text="How many tokens do you expect your partner would offer?",
    min_value=0,
    max_value=10,
)
survey = survey.add_question(q_expect)
print(survey.question_names)


# %% [markdown]
# ## 4. Flow Visualization

# %%
try:
    survey.show_flow()
except Exception as exc:
    print("show_flow() requires optional graph tooling:", type(exc).__name__)


# %% [markdown]
# ## 5. LLM-Assisted Survey Generation

# %%
# ⚡ API CALL
# generated = Survey.generate_from_topic(
#     topic="trust and reciprocity in repeated exchange",
#     n_questions=4,
# )
# print(generated.question_names)


# %% [markdown]
# ## ⚠️ Limitations & Gotchas
# - Branching logic can become non-obvious when multiple rules overlap.
# - Piping depends on stable question names; rename operations can break templates.
# - LLM-generated surveys require manual review for construct validity.

# %% [markdown]
# ## 🔬 SCA Research Connection
# - Survey rule logic allows game protocol abstraction while preserving reproducibility.
# - Piping enables economically meaningful multi-step elicitation (offer -> reason -> belief).


# %%
if __name__ == "__main__":
    print("Module 04 smoke test complete.")
