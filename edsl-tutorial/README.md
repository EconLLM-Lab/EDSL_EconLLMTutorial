# EDSL Tutorial for EconLLM Lab (ASU)

A research-oriented starter tutorial for **EDSL (Expected Parrot DSL)** focused on computational social science and Synthetic Cultural Agents (SCAs).

This project is designed for Python-proficient researchers who are new to EDSL and want to evaluate:
- EDSL's scientific usefulness for behavioral economics
- Gaps that merit open-source contributions
- Reproducibility workflows for publishable SCA experiments

## Repository Layout

- `../edsl/`: local source-of-truth EDSL codebase used to verify APIs
- `./data -> ../data`: symlink to real lab datasets (GPS, WVS, questionnaires)
- `./papers -> ../papers`: symlink to reference papers and proposals

## Prerequisites

- Python 3.10+
- `pip install -r requirements.txt`
- API keys in `.env` (copy from `.env.example`)
- Optional: local Ollama for open-source local inference

## Data Collection

Raw datasets are not committed to GitHub in this tutorial (size + source licensing).  
Download them locally and place them in the paths below.

1. Create the expected folders:
   ```bash
   mkdir -p data/GPS/GPS_dataset_country_level data/GPS/GPS_dataset_individual_level data/WVS
   ```
2. Download GPS materials from the official Global Preferences Survey page: [Global Preferences Survey (briq)](https://www.briq-institute.org/global-preferences/home)
3. Place GPS files with these exact names:
   - `data/GPS/GPS_dataset_country_level/country_v11.dta`
   - `data/GPS/GPS_dataset_individual_level/individual_v11_new.dta`
   - `data/GPS/GPS_English_UnitedStates.pdf`
   - `data/GPS/GPS_Spanish_Argentina.pdf`
4. Download WVS Wave 7 materials from the official World Values Survey documentation/download pages:
   - [WVS documentation/download hub](https://www.worldvaluessurvey.org/WVSDocumentationWV7.jsp)
   - [WVS data archive portal](https://www.worldvaluessurvey.org/WVSContents.jsp)
5. Place WVS files with these exact names:
   - `data/WVS/WVS_Cross-National_Wave_7_stata_v6_0.dta`
   - `data/WVS/MasterQuestionnaire.pdf`
   - `data/WVS/Codebook.pdf`
6. Keep `data/derived/*` as lightweight derived artifacts used by modules 10 and 14.

Quick check:
```bash
ls data/GPS/GPS_dataset_country_level/country_v11.dta data/WVS/WVS_Cross-National_Wave_7_stata_v6_0.dta
```

### Additional Datasets/APIs Worth Trying With EDSL

- [World Bank Indicators API](https://api.worldbank.org/): macro context variables for scenario conditioning.
- [FRED API](https://fred.stlouisfed.org/docs/api/fred/): time-series shocks (inflation, rates, unemployment) for policy experiments.
- [OECD Data API](https://www.oecd.org/en/data/insights/data-explainers/2024/09/api.html): cross-country institutional and socio-economic comparators.
- [GDELT 2.0](https://www.gdeltproject.org/): event/news streams for dynamic scenario generation.

### Two Concrete Tutorial Extensions Requiring Custom Integration

1. Multi-game SCA pipelines (Module 16): EDSL has no first-class multi-survey game object, so the tutorial runs each game (dictator/ultimatum/endowment) as separate jobs and merges outputs with custom pandas code.
2. Repeated-trial protocols (Modules 07 and 16): EDSL has no native `n_repetitions` shortcut at survey level, so the tutorial creates explicit `trial_id` scenarios (`ScenarioList.from_list`) and uses that custom indexing layer to manage repetitions and downstream analysis.

## How to Use

1. **Sequential path** (recommended): setup -> foundations -> intermediate -> applications -> assessment
2. **Jump path**: open any module directly by topic
3. `.py` files are literate programs using VS Code interactive cell markers (`# %%`)

## Module Index

| Module | File | Focus |
|---|---|---|
| 00 | `00_setup/00_installation_and_config.md` | Install, key setup, inference modes |
| 01 | `01_foundations/01_questions.py` | Question types, validation, `Question.available()` |
| 02 | `01_foundations/02_scenarios.py` | Scenario ingestion, templating, looping |
| 03 | `01_foundations/03_agents.py` | Traits, codebook, templates, SCA tribal agents |
| 04 | `01_foundations/04_surveys.py` | Flow logic, piping, stop/skip rules |
| 05 | `01_foundations/05_models.py` | Model providers, ollama/cloud open models |
| 06 | `01_foundations/06_results.py` | Namespaced columns and analysis verbs |
| 07 | `01_foundations/07_composition.py` | `.by()` composition and Jobs |
| 08 | `02_intermediate/08_agent_blueprints.py` | `Dimension`, `AgentBlueprint`, GPS population generation |
| 09 | `02_intermediate/09_advanced_surveys.py` | Advanced branching and followups |
| 10 | `02_intermediate/10_data_labeling.py` | Real-data labeling workflows |
| 11 | `02_intermediate/11_caching_reproducibility.py` | Cache strategy and `gold_standard()` |
| 12 | `03_applications/12_dictator_game.py` | SCA-style dictator game replication |
| 13 | `03_applications/13_ultimatum_game.py` | Ultimatum game replication design |
| 14 | `03_applications/14_cross_cultural_survey.py` | GPS country populations + WVS-style survey |
| 15 | `03_applications/15_cross_model_robustness.py` | Robustness across provider/model choices |
| 16 | `03_applications/16_sca_replication.py` | Capstone pipeline (6 tribes x 3 games) |
| 17 | `04_assessment/17_edsl_strengths.md` | Internal strengths memo |
| 18 | `04_assessment/18_gap_analysis.md` | Source-backed limitations and gaps |
| 19 | `04_assessment/19_contribution_roadmap.md` | OSS contribution roadmap |

## Lab Paper Mapping

| Topic | Primary Source |
|---|---|
| SCA 1.0 game replication framing | `papers/SCA1_Forthcoming.pdf` |
| SCA 2.0 GPS/structural roadmap | `papers/SCA2_Project_Proposal.pdf` |
| EDSL ecosystem context | `papers/GeneralSocialAgents_Horton.pdf`, `papers/AutomatedSocialScience_Manning.pdf` |

## Important Notes

- `papers/Lab_mission.md` is not present in this workspace; mission principles in assessment modules are taken from project prompt context and available papers.
- This tutorial targets the local EDSL snapshot in `../edsl/` (currently `1.0.7.dev1`).
- Unlike prior outdated analyses, this snapshot **does include** `edsl.comparisons`.
