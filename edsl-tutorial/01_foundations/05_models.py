"""Module 05: Models in EDSL

Learning objectives:
- Discover supported services and models.
- Configure provider-specific and open-source model routes.
- Diagnose model availability and discuss reproducibility limits.

Prerequisites: Module 04
Estimated time: 35 minutes
Lab paper connections: SCA 2.0 model robustness and open-model deployment workflows
"""

# %% [markdown]
# # Module 05: Models in EDSL

# %%
from __future__ import annotations

from edsl import Model, ModelList


# %% [markdown]
# ## 1. List Services and Available Models

# %%
print(Model.services())
print(Model.available(output_format="scenario_list"))


# %% [markdown]
# ## 2. Build Explicit Models

# %%
m_openai = Model("gpt-4o", service_name="openai", temperature=0.2, max_tokens=400)
m_anthropic = Model("claude-sonnet-4-6", service_name="anthropic", temperature=0.2)
models_cloud = ModelList([m_openai, m_anthropic])
print(models_cloud)


# %% [markdown]
# ## 3. Open-Source Model Routing via Ollama

# %%
m_ollama = Model("llama3", service_name="ollama", temperature=0.2)
print(m_ollama)


# %% [markdown]
# ## 4. Open-Source Cloud Alternatives

# %%
# Example patterns (model names will vary by provider catalogs):
# Model("meta-llama/Llama-3.1-70B-Instruct", service_name="together")
# Model("meta-llama/Meta-Llama-3.1-8B-Instruct", service_name="deep_infra")
# Model("llama-3.1-70b-versatile", service_name="groq")


# %% [markdown]
# ## 5. Check Working Models (Coop Metadata)

# %%
# ⚡ API CALL
# print(Model.check_working_models(output_format="scenario_list"))


# %% [markdown]
# ## ⚠️ Limitations & Gotchas
# - `temperature=0` does not guarantee strict determinism across API updates.
# - Model versioning and backend routing may shift silently over time.
# - Custom fine-tuned LoRA models must be served externally (ollama/vLLM) before EDSL can call them.

# %% [markdown]
# ## 🔬 SCA Research Connection
# - Cross-model robustness is necessary for claims about cultural structure vs provider artifacts.
# - Open-model routes support reproducibility and local compliance constraints.


# %%
if __name__ == "__main__":
    print("Module 05 smoke test complete.")
