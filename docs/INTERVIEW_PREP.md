# Interview Preparation — `business-operations-ai-benchmark`

- **Category:** Business and Project Management
- **Target Role:** Business & Project Ops Expert
- **Architecture:** Source-to-target migration completeness, duplicate, and mismatch audit.
- **Key Design Decision:** Validating key uniqueness, missing keys, and exact record equality.
- **Testing & Quality:** Automated unit/integration tests run offline without paid API keys (`1/1` passing).
- **Limitations:** Baseline deterministic heuristics are designed for reproducible benchmarking and should be paired with human expert review in production.
- **Common Interview Question:** *How would you extend `business-operations-ai-benchmark` for production scale?* Add persistent storage (PostgreSQL), async worker queues, configurable rubric weights, and human-in-the-loop audit logs.
