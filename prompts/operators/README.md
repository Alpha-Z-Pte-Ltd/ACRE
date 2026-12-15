# Operator prompts

From generation 1 onwards, module three proposes one candidate algorithm per
operator in every generation. These files contain the English text each
operator receives.

| File | Operator |
|---|---|
| `00_goal_header.md` | Header shared by all six operators |
| `O0_independent_generation.md` | Independent generation |
| `O1_improve_leader.md` | Improve the leading algorithm |
| `O2_replace_framework.md` | Replace the leading framework |
| `O3_fusion.md` | Fusion |
| `O4_strong_weak_contrast.md` | Strong-weak contrast |
| `O5_global_survey.md` | Global survey |

An operator prompt is the goal header followed by the operator's instruction.
The listed materials are placed in the agent's working directory. The agent
never receives the feasibility check, the objective function or the evaluation
instances, only the mathematical model and scored feedback.
