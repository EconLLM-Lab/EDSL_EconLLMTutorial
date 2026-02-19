# Module 00: Installation and Configuration

## Learning Objectives

- Install EDSL and scientific dependencies
- Configure API keys for remote and direct provider inference
- Understand remote vs local inference modes
- Run a minimal verification job

## Install

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

## API Key Configuration

Copy and edit env template:

```bash
cp .env.example .env
```

Minimum recommended variables:

- `EXPECTED_PARROT_API_KEY` for unified remote access
- Provider-specific keys if running direct provider routes:
  - `OPENAI_API_KEY`
  - `ANTHROPIC_API_KEY`
  - `GOOGLE_API_KEY`
  - `TOGETHER_API_KEY`
  - `GROQ_API_KEY`

## Inference Modes

- **Remote inference**: easiest setup through Expected Parrot key
- **Direct provider inference**: your own provider keys and costs
- **Local inference**: via ollama endpoint for open-source models

## Ollama Quick Setup

```bash
# install ollama (platform-specific)
ollama pull llama3
```

EDSL usage example:

```python
from edsl import Model
m = Model("llama3", service_name="ollama")
```

## Verification Smoke Test

```python
from edsl import QuestionFreeText, Model

q = QuestionFreeText(
    question_name="policy_tradeoff",
    question_text="In one sentence, explain a trade-off between inflation control and unemployment reduction."
)

# ⚡ API CALL
results = q.by(Model("gpt-4o", service_name="openai")).run()
print(results.select("answer.policy_tradeoff"))
```

If you do not want to use paid calls yet, verify imports only:

```python
from edsl import QuestionFreeText, Survey, Agent, ScenarioList, Model
print("EDSL import OK")
```

## Common Issues

- Missing dependency (`python-dotenv`, pandas, etc.): reinstall from `requirements.txt`
- Empty model list: keys missing or invalid
- Ollama model not found: run `ollama pull <model_name>` first
- Non-deterministic results despite fixed parameters: expected for many API providers

## Conceptual Overview: 6 Objects x 1 Composition Pattern

EDSL experiments are composed through `.by()` and `run()`:

- `Question` -> `Survey`
- `Agent` / `AgentList`
- `Scenario` / `ScenarioList`
- `Model` / `ModelList`
- `Results`
- `Jobs` (composed runnable object)

Pattern:

```python
results = survey.by(scenarios).by(agents).by(models).run()
```
