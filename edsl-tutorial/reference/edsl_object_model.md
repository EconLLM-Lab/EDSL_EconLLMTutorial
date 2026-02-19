# EDSL Object Model (Conceptual)

## Core Objects

- `Question`: atomic elicitation unit
- `Survey`: ordered + conditional collection of questions
- `Agent` / `AgentList`: respondent personas
- `Scenario` / `ScenarioList`: contextual variables and trial factors
- `Model` / `ModelList`: inference endpoints
- `Jobs`: composed runnable survey + components
- `Results`: structured output panel

## Composition Flow

1. Build questions
2. Assemble survey
3. Define agents, scenarios, models
4. Compose with `.by(...)`
5. `run()` -> `Results`
6. Analyze with `select/filter/sort_by/mutate/sql`

## Why This Matters for SCA

- Separation of concerns improves auditability.
- Factorized composition maps cleanly to experimental design matrices.
- Prompt, agent, scenario, and model metadata are preserved for post-hoc diagnostics.
