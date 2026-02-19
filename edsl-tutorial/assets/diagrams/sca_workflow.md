```mermaid
flowchart LR
    P["SCA paper context"] --> T["Agent traits template"]
    G["GPS/WVS real data"] --> S["Scenario construction"]
    T --> J["EDSL job composition"]
    S --> J
    J --> O["Behavioral outputs"]
    O --> V["Stat tests + robustness"]
    V --> M["Assessment + contribution roadmap"]
```
