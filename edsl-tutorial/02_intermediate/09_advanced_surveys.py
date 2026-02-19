"""Module 09: Advanced Surveys

Learning objectives:
- Chain conditional rules safely.
- Use follow-up question generation utilities.
- Verify branching behavior with flow diagnostics.

Prerequisites: Module 08
Estimated time: 45 minutes
Lab paper connections: multi-stage game protocols and conditional elicitation
"""

# %% [markdown]
# # Module 09: Advanced Surveys

# %%
from __future__ import annotations

from edsl import QuestionFreeText, QuestionMultipleChoice, Survey


# %% [markdown]
# ## 1. Multi-Stage Survey with Conditional Flow

# %%
q1 = QuestionMultipleChoice(
    question_name="accept_game",
    question_text="Do you accept participating in this incentivized game?",
    question_options=["yes", "no"],
)
q2 = QuestionFreeText(
    question_name="decline_reason",
    question_text="If no, why did you decline?",
)
q3 = QuestionMultipleChoice(
    question_name="role",
    question_text="Choose your role.",
    question_options=["proposer", "responder"],
)

survey = Survey([q1, q2, q3])
survey = survey.add_rule("accept_game", "{{ accept_game.answer }} == 'yes'", "role")
survey = survey.add_skip_rule("decline_reason", "{{ accept_game.answer }} == 'yes'")
print(survey.show_rules())


# %% [markdown]
# ## 2. Add Follow-Up Questions by Option

# %%
q_policy = QuestionMultipleChoice(
    question_name="allocation_norm",
    question_text="Which allocation norm is most legitimate?",
    question_options=["equal_split", "need_based", "effort_based"],
)

followup_template = QuestionFreeText(
    question_name="why_norm_{{ allocation_norm.answer }}",
    question_text="Why do you support {{ allocation_norm.answer }}?",
)

survey_followups = Survey([q_policy]).add_followup_questions(
    reference_question="allocation_norm",
    followup_template=followup_template,
)
print(survey_followups.question_names)


# %% [markdown]
# ## 3. Flow Check

# %%
try:
    survey_followups.show_flow()
except Exception as exc:
    print("Flow visualization requires optional graph backend:", type(exc).__name__)


# %% [markdown]
# ## ⚠️ Limitations & Gotchas
# - Rule interactions become hard to reason about without explicit tests.
# - Follow-up explosion can create long surveys and fatigue-like artifacts.
# - Always inspect generated question names after template expansion.

# %% [markdown]
# ## 🔬 SCA Research Connection
# - Advanced branching is useful for conditional game logic and explanation elicitation.
# - Formal flow checks support preregistered protocol transparency.


# %%
if __name__ == "__main__":
    print("Module 09 smoke test complete.")
