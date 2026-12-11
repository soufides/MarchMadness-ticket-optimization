# Parts A and B. Model formulation and baseline solution

Part A presents the mathematical model for ticket planning across the 15-game bracket. Integer variables represent Team Pass allocations and single-game ticket quantities; binary variables indicate which games are selected for expert predictions. A signed seat-balance variable captures both individual tickets sold and Team Pass holders displaced when demand exceeds capacity.

Part B implements and solves the baseline model in PuLP. The baseline uses 16 teams, a 10,000-seat capacity for each game, and exactly three perfectly accurate expert predictions. The objective maximizes Team Pass and single-game ticket revenue minus compensation paid to displaced pass holders.

## Files

| File | Description |
| --- | --- |
| `phase1_model.pdf` | Mathematical formulation and model constraints |
| `baseline_model.py` | PuLP implementation of the baseline optimization model |
