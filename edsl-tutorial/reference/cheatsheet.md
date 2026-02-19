# EDSL Cheatsheet (EconLLM Lab)

## Core Pattern

```python
results = survey.by(scenarios).by(agents).by(models).run()
```

## Questions

```python
from edsl.questions import Question
Question.available(show_class_names=True)
```

## Scenarios

```python
ScenarioList.from_list("trial_id", [1,2,3])
ScenarioList.from_source("dta", "data/GPS/GPS_dataset_country_level/country_v11.dta")
ScenarioList.from_source("pdf", "data/WVS/MasterQuestionnaire.pdf")
```

## Agents

```python
Agent(traits={...}, codebook={...}, traits_presentation_template="...")
AgentList.from_list("culture", ["Hadza", "Orma"])
```

## Surveys

```python
survey.add_rule("q0", "{{ q0.answer }} == 'yes'", "q2")
survey.add_stop_rule("q0", "{{ q0.answer }} == 'no'")
survey.show_rules()
survey.show_flow()
```

## Models

```python
Model.services()
Model.available()
Model.check_working_models()
Model("llama3", service_name="ollama")
```

## Results

```python
results.columns
results.select("answer.offer", "agent.culture")
results.filter("offer >= 5")
results.sort_by("offer")
results.mutate("high_offer = 1 if offer >= 5 else 0")
results.sql("select * from self limit 5")
```

## Reproducibility

```python
gold = survey.gold_standard({...})
results = survey.by(...).run(cache=Cache())
```
