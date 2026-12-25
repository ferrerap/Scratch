# Launch record: Fable run, 2026-12-25

Workstream ID: CAPINC-FABLE-2026-12-25 (independent investigation, "Track B"; continues CAPINC-OPUS-2026-12-24)
Task class: research evaluation and extension. Materiality: high for the project's main finding; no external action depends on it yet.
Objective: have a different, stronger model (a) check yesterday's main finding independently and (b) extend it with new evidence on the lines the Research Decision Memo ranked highest.

## Authorization
- Owner's instruction, 2026-12-25: "Figure out a way to have Fable progress this task, this research further." The owner switched this session's model to Fable before repeating the instruction.
- The owner set no limits for this run. The limits below are planned by the agent, chosen to be conservative, and carried over from the 24 December launch where they exist.
- Still in force from the 24 December launch: subscription resources only; no paid APIs, purchased resets or scope expansion; Track A is not consulted; earlier files are preserved; the "wrap" command.

## Planned configuration (agent's plan)
- Orchestrator: this session (Fable). Design, pre-fixed plans, blind coding, audits and analysis of judgement calls use Fable. Bulk collection and data handling use Opus sub-agents and deterministic code, because the routing protocol asks for the least expansive configuration likely to pass.
- At most 3 agents at once. No Workflow tool (UltraCode is off).
- Ceiling: 3.5 hours from launch (07:40 UTC), closeout started by 07:10 UTC. Early stop when marginal value is low.
- Stop at once if the session reports overage use or a rate-limit status other than "allowed".
- Checkpoint about every 25 minutes and at milestones, to Drive and to the git branch.

## Actual configuration (observed, session metadata read 04:09 UTC)
- Model and effort: see the Drive copy of this record. UltraCode flag: off. Permission mode: auto.
- Environment: Claude cloud container (Linux), same session and files as the 24 December run.

## Usage telemetry at launch (observed 04:09 UTC)
- Rate-limit type "seven_day", status "allowed", overage not in use, window resets 2026-12-28 04:00 UTC.
- Session counters since 24 December 06:39 UTC: input 5,336,154 tokens; output 2,040,210; cache read 146,678,567; cache write 10,062,046. The metadata also shows a list-price equivalent of 120.86 US dollars for the session so far. That is an estimate reported by the tool, not a charge.
- Unavailable: percentage of the weekly allowance used, account-wide or by model.

## Work packages and acceptance tests
| ID | Package | Acceptance test (fixed in the plan before work starts) |
|---|---|---|
| F1 | Does the main finding survive a different judge? Two blind Fable coders redo the key judgement on the stored blind files | 11_F1_CROSS_MODEL_RECODE_PLAN.md |
| F1b | Kit for the human check (60 outcomes, instructions, sealed key) | Kit exists, key separate, sample drawn by fixed seed |
| F2 | Reversed conflict: when the basis of payment changes, does "who now gains if this gets worse" predict which outcomes worsen and which improve? Fresh studies | 12_F2_REVERSED_CONFLICT_PLAN.md |
| F3 | Link to shared prosperity: how much of the US bottom half's gains arrive through conflict-prone sectors | 13_F3_SHARED_PROSPERITY_LINK_PLAN.md |
| F4 | Independent review of the 24 December run under the routing protocol, section 4 | Six dimensions marked, samples declared |

## Data boundaries
Public sources only. Nothing about the owner or the project is sent to outside services. Agents stop when a site refuses access.

## Next owner gate
Review of the Fable update memo. Anything beyond this envelope needs the owner's approval.
