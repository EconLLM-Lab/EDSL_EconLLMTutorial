```mermaid
flowchart TD
    A["survey.by(scenarios)"] --> B[".by(agents)"]
    B --> C[".by(models)"]
    C --> D["run()"]
    D --> E["results.select/filter/mutate/sql"]
```
