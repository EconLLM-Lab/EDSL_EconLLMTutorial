# Question Type Reference (Local Snapshot)

Source of truth: `../edsl/edsl/questions/__init__.py` and class constructors in `../edsl/edsl/questions/question_*.py`.

## Registry Discovery

```python
from edsl.questions import Question
Question.available(show_class_names=True)
```

## Constructor Signatures (abridged, source-verified)

- `QuestionFreeText(question_name, question_text, answering_instructions=None, question_presentation=None)`
- `QuestionMultipleChoice(question_name, question_text, question_options, include_comment=False, use_code=True, answering_instructions=None, question_presentation=None, permissive=False)`
- `QuestionCheckBox(question_name, question_text, question_options, min_selections=0, max_selections=None, include_comment=False, use_code=True, question_presentation=None, answering_instructions=None, permissive=False)`
- `QuestionNumerical(question_name, question_text, min_value=None, max_value=None, include_comment=False, question_presentation=None, answering_instructions=None, permissive=False)`
- `QuestionLinearScale(question_name, question_text, question_options, option_labels=None, answering_instructions=None, question_presentation=None, include_comment=False, weight=None)`
- `QuestionLikertFive(question_name, question_text, question_options=None, answering_instructions=None, question_presentation=None, include_comment=False)`
- `QuestionYesNo(question_name, question_text, question_options=None, answering_instructions=None, question_presentation=None, include_comment=False)`
- `QuestionTopK(question_name, question_text, question_options, min_selections=1, max_selections=1, question_presentation=None, answering_instructions=None, include_comment=False, use_code=True)`
- `QuestionRank(question_name, question_text, question_options, num_selections=None, question_presentation=None, answering_instructions=None, permissive=False, use_code=True, include_comment=False)`
- `QuestionBudget(question_name, question_text, question_options, budget_sum, include_comment=False, question_presentation=None, answering_instructions=None, permissive=False)`
- `QuestionDemand(question_name, question_text, prices, include_comment=False, question_presentation=None, answering_instructions=None)`
- `QuestionList(question_name, question_text, include_comment=False, max_list_items=None, min_list_items=None, answering_instructions=None, question_presentation=None, permissive=False)`
- `QuestionDict(question_name, question_text, answer_keys, value_types=None, value_descriptions=None, include_comment=False, question_presentation=None, answering_instructions=None, permissive=False)`
- `QuestionMatrix(question_name, question_text, question_items, question_options, option_labels=None, include_comment=False, answering_instructions=None, question_presentation=None, permissive=False)`
- `QuestionExtract(question_text, answer_template, question_name=None, answering_instructions=None, question_presentation=None)`
- `QuestionDropdown(question_name, question_text, question_options, question_options_details=None, sample_indices=None, max_options_shown=20, top_k=5, include_comment=False, use_code=True, answering_instructions=None, question_presentation=None, permissive=False)`
- `QuestionInterview(question_name, question_text, interview_guide=None, answering_instructions=None, question_presentation=None)`
- `QuestionRandom(question_name, question_text, question_presentation=None, answering_instructions=None)`
- `QuestionMarkdown(question_name, question_text, answering_instructions=None, question_presentation=None)`
- `QuestionFileUpload(question_name, question_text, answering_instructions=None, question_presentation=None)`
- `QuestionEDSLObject(question_name, question_text, expected_object_type=None, answering_instructions=None, question_presentation=None)`
- `QuestionPydantic(question_name, question_text, pydantic_model=None, pydantic_model_schema=None, answering_instructions=None, question_presentation=None)`
- `QuestionFunctional(question_name, func, question_text=None, requires_loop=False, function_source_code=None, function_name=None, unsafe=False)`
- `QuestionCompute(question_name, question_text=None, answering_instructions=None, question_presentation=None)`
