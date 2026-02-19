# EDSL Tutorial Project — Claude Code Drafting Prompt

## Context & Mission

You are writing a comprehensive starter tutorial on **EDSL** (Expected Parrot Domain-Specific Language), an open-source Python library for designing, conducting, and analyzing AI-powered surveys and experiments with LLM agents. The repository is at `https://github.com/expectedparrot/edsl`.

**Audience**: Python-proficient researchers who have never used EDSL. They work in a computational social science lab focused on Synthetic Cultural Agents (SCAs). The lab's goals are:
1. Evaluate EDSL's usefulness, scientific rigor, and limitations
2. Identify weak points and missing features they can contribute to via open-source PRs
3. Gain recognition in the Expected Parrot ecosystem (Horton et al., MIT)

**Tone**: Technically precise, pedagogically progressive (each module builds on the prior), with embedded critical analysis. Not a cheerleading tutorial — include honest assessment of limitations, gotchas, and where the library falls short for rigorous social science.

## IMPORTANT: Explore the Repository First

Before writing ANY content, thoroughly explore the local clone of `expectedparrot/edsl`. Key paths to examine:

- `edsl/agents/agent.py` — Agent class, traits, instructions, codebooks, dynamic_traits_function
- `edsl/agents/agent_list.py` — AgentList, from_list, from_vibes, cross product
- `edsl/scenarios/agent_blueprint.py` — AgentBlueprint, Dimension, weighted populations, naive_log_probability
- `edsl/scenarios/dimension.py` — Dimension class for blueprint construction
- `edsl/questions/__init__.py` — All question types and their parameters
- `edsl/questions/question_base.py` — QuestionBase interface
- `edsl/surveys/survey.py` — Survey class, add_rule, add_skip_rule, add_stop_rule, by(), run(), piping, generate_from_topic
- `edsl/language_models/model.py` — Model factory, available(), default_model, parameters
- `edsl/results/results.py` — Results class, select, filter, mutate, sort_by, to_pandas, sql
- `edsl/caching/cache.py` — Cache system, fetch, store, from_cache on models
- `edsl/comparisons/` — CompareResultsToGold, ResultPairComparison, metrics (ExactMatch, CosineSimilarity, Overlap)
- `edsl/comparisons/persona_improvement.py` — AgentPersonaImprover
- `edsl/comparisons/evaluate_agents_against_gold.py` — EvaluateAgentsAgainstGold
- `edsl/assistants/EDSL_SPECIFICATION.md` — Official question type specification
- `docs/mintlify-migration/en/latest/` — Official documentation source (agents.mdx, surveys.mdx, results.mdx, scenarios.mdx, questions.mdx, language_models.mdx)
- `docs/notebooks/` — Example notebooks (edsl_intro.ipynb, edsl_polling.ipynb, starter_tutorial, ces_data_edsl.ipynb)

## Folder Structure

Create this exact directory structure:

```
edsl-tutorial/
├── README.md
├── requirements.txt
├── 00_setup/
│   └── 00_installation_and_config.md
├── 01_foundations/
│   ├── 01_questions.py
│   ├── 02_surveys.py
│   ├── 03_agents.py
│   ├── 04_scenarios.py
│   ├── 05_models.py
│   ├── 06_results.py
│   └── 07_composition.py
├── 02_intermediate/
│   ├── 08_agent_blueprints.py
│   ├── 09_advanced_surveys.py
│   ├── 10_data_labeling.py
│   ├── 11_caching_reproducibility.py
│   └── 12_comparisons.py
├── 03_applications/
│   ├── 13_opinion_polling.py
│   ├── 14_cross_cultural_survey.py
│   ├── 15_agent_calibration.py
│   └── 16_contribution_roadmap.py
├── appendices/
│   ├── A_question_type_reference.md
│   ├── B_edsl_architecture.md
│   ├── C_api_cheatsheet.md
│   └── D_further_reading.md
└── assets/
    ├── diagrams/
    └── data/
```

## Module-by-Module Specifications

### `README.md`
- Project title, purpose, who it's for
- Navigation table linking to each module with 1-line descriptions
- Prerequisites (Python 3.10+, API keys)
- How to use (sequential reading vs. jump-to-topic)
- Note that .py files are meant to be read as literate programs (heavy docstrings/comments), not just executed

### `requirements.txt`
- `edsl`, `pandas`, `matplotlib`, `seaborn`, `numpy`

### `00_setup/00_installation_and_config.md`
- `pip install edsl`
- API key management: `EXPECTED_PARROT_API_KEY`, individual provider keys (OPENAI_API_KEY, ANTHROPIC_API_KEY, GOOGLE_API_KEY)
- Remote inference vs local inference explanation
- Verification script: create a QuestionFreeText, run it, print result
- Common setup issues and solutions

### `01_foundations/01_questions.py`
- Import and demonstrate EVERY question type: QuestionFreeText, QuestionMultipleChoice, QuestionCheckBox, QuestionLinearScale, QuestionNumerical, QuestionList, QuestionDict, QuestionMatrix, QuestionRank, QuestionYesNo, QuestionLikertFive, QuestionTopK
- Show `Question.available()` to list all types
- For each: construction, required params, optional params, example
- Show how questions self-validate (try invalid inputs)
- Show `q.run()` for a single question with default model
- **Critical note**: Discuss how question framing can influence LLM responses (ordering effects in MC, anchoring in numerical)

### `01_foundations/02_surveys.py`
- Creating Survey from list of questions
- Adding questions incrementally with `add_question()`
- `Survey.generate_from_topic()` — LLM-assisted survey creation
- Survey with sequential questions (default async behavior)
- `survey.show_flow()` visualization
- **Critical note**: Mention that question order can affect LLM responses differently than human respondents

### `01_foundations/03_agents.py`
- Basic Agent with traits dict
- Agent with kwargs shorthand: `Agent(age=30, occupation="doctor")`
- `instruction` parameter (system prompt override)
- `codebook` for human-readable trait labels
- `traits_presentation_template` with Jinja2
- AgentList construction: from list, from generator
- Agent combination with `+` operator
- Agent cross product with `*` on AgentLists
- `from_vibes()` — LLM-generated agent populations
- **Critical note**: How trait representation in prompts fundamentally determines LLM behavior; traits are NOT equivalent to human personality/demographics — they are prompt engineering

### `01_foundations/04_scenarios.py`
- Scenario as dict: `Scenario({"item": "coffee"})`
- ScenarioList from lists, dicts, CSVs
- `{{ placeholder }}` and `{{ scenario.key }}` syntax in questions
- `q.by(scenarios).run()` pattern
- `q.loop(scenarios)` — unrolling scenarios into separate questions
- ScenarioList from files: `from_csv`, `from_pdf`, `from_list`
- Combining scenarios with `+` and `*`
- **Critical note**: Scenario context length limits; very long scenarios may degrade response quality

### `01_foundations/05_models.py`
- `Model()` — default model inspection
- `Model("gpt-4o")`, `Model("claude-3-7-sonnet-20250219")`, `Model("gemini-1.5-flash")`
- `Model.available()` — browsing available models
- `Model.services()` — listing providers
- Model parameters: `temperature`, `max_tokens`, `top_p`
- ModelList for multi-model comparison
- `Model.check_working_models()` for diagnostics
- **Critical note**: Temperature=0 doesn't guarantee determinism; model versioning/API updates break reproducibility

### `01_foundations/06_results.py`
- Results object structure: Result objects with agent, model, scenario, answer, raw_model_response, etc.
- `results.columns` — listing all available fields
- `results.select("answer.*")` — column selection with wildcards
- `results.filter("expression")` — boolean filtering
- `results.sort_by("column")` — sorting
- `results.mutate("new_col = expression")` — derived columns
- `results.to_pandas()` — DataFrame conversion
- `results.sql("SELECT ...")` — SQL interface
- Method chaining: `results.filter(...).sort_by(...).select(...)`
- `results.sample(n)`, `results.shuffle()`, `results.limit(n)`
- **Critical note**: Results contain rich metadata (prompts, token counts, costs, cache keys) useful for auditing

### `01_foundations/07_composition.py`
- Full pipeline: `survey.by(scenarios).by(agents).by(models).run()`
- Explain that `.by()` creates a `Jobs` object
- Order of `.by()` calls doesn't matter
- Cross-product behavior: every combination of scenario × agent × model
- Estimating costs before running: show token/cost estimation if available
- Running with `verbose=False`, `progress_bar=True`
- **Critical note**: Cross-product explosion — 10 scenarios × 10 agents × 3 models × 5 questions = 1,500 API calls

### `02_intermediate/08_agent_blueprints.py`
- `Dimension` class: name, description, values (plain and weighted tuples)
- `AgentBlueprint.from_dimensions()` — constructing blueprints
- `AgentBlueprint.from_dimensions_dict()` — dict shorthand
- `blueprint.create_agent_list(n=20, strategy="permutation")` vs `strategy="probability"`
- Weighted dimensions: `[("18-25", 2), ("26-35", 3), ("36-45", 1)]`
- `naive_log_probability` and `implied_probability` — population-level reasoning
- Fluent API: `add_dimension`, `drop`, `add_dimension_value`
- **SCA connection**: This is the closest EDSL gets to structured population modeling. Discuss how to extend with cultural dimensions (individualism/collectivism, power distance, etc.)
- **Critical note**: Independence assumption in naive_log_probability — real demographic traits are correlated

### `02_intermediate/09_advanced_surveys.py`
- `add_skip_rule(question, expression)` — conditional skipping
- `add_stop_rule(question, expression)` — early termination
- `add_rule(question, expression, next_question)` — arbitrary jump logic
- `survey.show_flow()` — flow visualization
- Piping: `{{ q0.answer }}` in subsequent question text
- Memory plans and question context
- `EndOfSurvey` sentinel
- **Critical note**: Complex branching logic interacts with async execution in non-obvious ways

### `02_intermediate/10_data_labeling.py`
- Design pattern: questions about data records as scenarios
- Example: classifying text messages by topic
- ScenarioList from CSV with metadata columns
- Running labeling job with multiple models for inter-rater reliability
- Analyzing agreement across models
- **SCA connection**: Data labeling with culturally-situated agents — do agent cultural traits affect labeling decisions?

### `02_intermediate/11_caching_reproducibility.py`
- `Cache()` — creating and using caches
- `results.cache` — accessing result cache
- `cache.save("path")` / `Cache.load("path")` — persistence
- `model.from_cache(cache)` — offline replay mode
- Cache structure: model + parameters + prompts + iteration → deterministic key
- **Critical note for scientific use**: Caching is essential for reproducibility, BUT model API changes can invalidate cached experiments. Always record model version, date, and EDSL version.

### `02_intermediate/12_comparisons.py`
- `ResultPairComparison` — comparing two Result objects
- `CompareResultsToGold` — comparing against gold standard
- Metrics: `ExactMatch`, `CosineSimilarity`, `Overlap`, `SquaredDistance`
- `ComparisonFactory` — composing metric pipelines
- `AgentPersonaImprover` — iterative persona refinement
- `EvaluateAgentsAgainstGold` — batch evaluation
- **SCA connection**: This is the validation backbone. Extend with cultural fidelity metrics.

### `03_applications/13_opinion_polling.py`
**Full worked example**: Simulated public opinion poll
- Topic: Attitudes toward AI regulation
- Create 5 diverse agent personas with demographic traits
- Design 8-question survey (mix of MC, linear scale, free text)
- Run with 2 models
- Analyze: filter by demographics, compare model outputs, generate summary tables
- **Critical analysis**: Compare to known polling data if available; discuss where LLM "opinions" diverge from human populations

### `03_applications/14_cross_cultural_survey.py`
**Full worked example**: Cross-cultural value survey inspired by World Values Survey
- Create agents representing different cultural profiles (using Hofstede dimensions as traits)
- Design questions probing values: family, religion, governance, economic attitudes
- Use AgentBlueprint with weighted cultural dimensions
- Run survey, analyze cultural variation in responses
- **Critical analysis**: Do LLM agents actually exhibit culturally differentiated responses, or do they default to WEIRD (Western, Educated, Industrialized, Rich, Democratic) norms? Discuss limitations.
- **SCA connection**: Direct link to Synthetic Cultural Agents research agenda

### `03_applications/15_agent_calibration.py`
**Full worked example**: Calibrating EDSL agents against real survey data
- Take a subset of real survey questions with known response distributions
- Create EDSL agents and run the same questions
- Use the comparisons module to quantify deviation
- Iterate on agent traits/instructions to improve calibration
- **Methodology discussion**: What does "calibration" mean for synthetic agents? What's the appropriate loss function?
- **SCA connection**: Core methodology for SCA v2

### `03_applications/16_contribution_roadmap.py`
**Strategic document** (mostly markdown in docstrings):
- Gap analysis of EDSL from an SCA perspective:
  1. **Missing: Cultural trait ontology** — no structured way to specify cultural dimensions beyond ad-hoc traits
  2. **Missing: Calibration pipeline** — no built-in workflow for calibrating agents against empirical distributions
  3. **Missing: Trait correlation modeling** — AgentBlueprint assumes independence; real demographics are correlated
  4. **Missing: Response distribution analysis** — no tools for analyzing distributional properties of agent populations (beyond individual responses)
  5. **Missing: Cultural bias detection** — no systematic way to detect when LLM training data biases override agent traits
  6. **Weak: Validation metrics** — comparisons module has basic metrics but lacks domain-specific social science validation (e.g., Cronbach's alpha for internal consistency, cultural distance metrics)
- For each gap: describe the problem, propose a solution, estimate effort, identify relevant EDSL modules to extend
- PR strategy: which contributions would be most visible and valued by the Expected Parrot team

### Appendices

**A_question_type_reference.md**: Table with every question type, required params, optional params, response format, example. Reference actual class definitions in `edsl/questions/`.

**B_edsl_architecture.md**: ASCII/mermaid diagram of the class hierarchy. Explain Base → Question/Survey/Agent/Model/Results. Explain the by() → Jobs → run() → Results pipeline. Explain the caching layer. Explain the comparison module.

**C_api_cheatsheet.md**: Most common patterns in 1-2 lines each. Quick-copy reference.

**D_further_reading.md**:
- Horton (2023) "Large Language Models as Simulated Economic Agents" (NBER WP 31122)
- Manning, Zhu, Horton (2024) "Automated Social Science" (arXiv 2404.11794)
- EDSL documentation: https://docs.expectedparrot.com
- EDSL GitHub: https://github.com/expectedparrot/edsl
- Expected Parrot citation format

## Style Guidelines

1. **Python files (.py)**: Write as literate programs. Heavy use of docstrings, section comments with `# ═══════════════` dividers, inline comments explaining WHY not just WHAT. Include `if __name__ == "__main__":` blocks that run the examples.

2. **Markdown files (.md)**: Use clear headers, code blocks with language annotations, tables where appropriate, and callout boxes for warnings/notes.

3. **Critical analysis**: Every foundations module should end with a "Limitations & Gotchas" section. Be specific and cite actual EDSL behavior.

4. **SCA connections**: Where relevant, include "🔬 SCA Research Connection" callout boxes linking EDSL features to the lab's Synthetic Cultural Agents research program.

5. **Code that runs**: All Python examples should be executable. Use `Model("test")` or mock responses where actual API calls would be expensive. For the applications modules (13-15), include both the "runnable with API" version and a "cached/test" version.

6. **Cross-references**: Reference other modules by number, e.g., "See Module 03 for details on Agent construction."

## What NOT to Do

- Don't just paraphrase the official docs — add analytical depth, critical perspective, and research context
- Don't write toy examples that don't teach anything — every example should illuminate a concept or reveal a subtlety
- Don't skip error cases — show what happens when things go wrong and how to debug
- Don't assume the reader will set up API keys easily — provide troubleshooting
- Don't treat EDSL as a black box — reference source code paths for readers who want to go deeper