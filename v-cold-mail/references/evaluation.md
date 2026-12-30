# Context-adjusted review v1

Use this provisional editorial rubric for initial messages and the adaptations below for eligible follow-ups. These numerical body weights are an implementation choice for this guide. They have not been calibrated against interview outcomes. Score the subject independently with [subjects.md](subjects.md). Do not average the two.

## Gates before scoring

Reject or correct fabricated facts, false endorsements, misleading subjects, wrong recipients, confidential material and explicit instruction violations. Hold a draft if it depends on an unverified fact, missing promised file or unresolved placeholder. Stop a follow-up if the thread indicates refusal. A high score never overrides these checks.

## Select one column

Use routing for recruiters and formal application questions, manager for job fit, technical for a work sample or method, founder for a business inquiry and peer for genuine networking. A founder handling a formal application may need routing. When unclear use general. Age, stage and location do not stack extra points.

| Criterion | General | Routing | Manager | Technical | Founder | Peer |
|---|---:|---:|---:|---:|---:|---:|
| Recipient and opportunity fit | 20 | 25 | 20 | 15 | 20 | 20 |
| Opening and genuine context | 15 | 10 | 15 | 10 | 20 | 25 |
| Identity and positioning | 10 | 15 | 10 | 5 | 5 | 10 |
| Relevant proof | 20 | 15 | 25 | 30 | 20 | 10 |
| Meaning for the reader | 10 | 5 | 10 | 20 | 15 | 5 |
| One answerable ask | 15 | 15 | 10 | 10 | 10 | 20 |
| Voice and readability | 5 | 5 | 5 | 5 | 5 | 5 |
| Supporting material and forwardability | 5 | 10 | 5 | 5 | 5 | 5 |

## Adapt the anchors before reading variants

Freeze the goal, reader, facts, channel and profile. State which facts change the choice and what is unknown. [Strategy](strategy.md) gives sector and size examples. Size and funding guide the ownership check only. A seed founder screening an advertised job by ID needs routing. The same founder considering an unadvertised hire needs business relevance. A bank with several similar vacancies needs disambiguation. Do not infer hiring from investment, or penalize a small team for lacking requisition IDs.

- Fit evaluates whether the selected reader can act on this specific request. A known owner alone cannot rescue an unrelated pitch. For routing, a clear process question and identifying details can provide full proof.
- For technical evaluation look for a meaningful baseline and limitations. For business or sales use the decision affected. For regulated sectors keep adjacent experience distinct from actual deployment. A credible negative finding counts.
- For a prior introduction credit accurate shared context. For a referral check permission, demonstrated fit and an easy way to decline. Never treat an alumni tie as endorsement. For peer learning credit a precise observation and genuine question instead of a résumé.
- For a permitted follow-up use the same decision profile with stage-specific anchors. Fit checks the current owner, opening recalls the exchange, identity needs only enough to place the sender, proof is an accurate reminder or the required new evidence, meaning explains why now, ask matches the next step, materials avoid repetition. Exclude ask for pure thanks. Never score a stopped sequence as actionable.

## Observable anchors

Score 0 for absent or contradictory, 1 for weak, 2 for adequate, 3 for strong and 4 for exceptional. Use the following landmarks and intermediate ratings when appropriate.

| Criterion | 0 | 2 | 4 |
|---|---|---|---|
| Fit | Wrong team | Right function | Owns the specific decision |
| Opening | Empty flattery | Names role or topic | Verified detail explains the contact |
| Identity | Unclear | Degree or role | Concise identity tied to need |
| Proof | Unsupported assertion | Relevant task | Personal contribution and interpretable finding |
| Meaning | Disconnected | Connection implied | Clear transfer without overclaiming |
| Ask | Missing or conflicting | One broad request | Easy next action within reader's authority |
| Voice | Confusing | Understandable | Natural, direct and easy to scan |
| Materials | Unusable | Appropriate | Self-contained, easy to forward, no unnecessary material |

Calculate 100 × sum(weight × rating) ÷ (4 × sum of applicable weights). Exclude a truly irrelevant criterion and document why. Never exclude a missing required element. Do not penalize the same issue twice. A networking note can earn full proof credit with a genuine, concrete reason for the question.

## Score and repair

For each rating, point to text or a known fact. Reserve 4 for demonstrated performance at the top anchor. An unverified ownership assumption cannot earn full fit. Unknowns lower confidence. Give conditional judgments where facts could materially change the result. Do not fabricate scores for absent text, backsolve ratings for a desired total or award points for polish alone.

Check each 4 against the next lower anchor. In particular, “I’d like to test that in credit” names a field but leaves the decision implicit. A 4 for meaning would explain how the team could use the comparison, for example to check whether retraining changes which applications go to review. Use that example only if relevant. A polished result with an unclear comparison earns at most 3 for proof. Never demand a metric when a concrete qualitative finding answers the question.

Use [score_body.py](../scripts/score_body.py) from v-cold-mail. The table above is its source. Each argument is a draft in table order. Use - only for justified exclusions shared across drafts.

```sh
python3 scripts/score_body.py manager 43433444 43434444
```

Without Python use the formula above. The first example gives 87.5 before rounding. Present whole points with profile, rating vector, decisive evidence and confidence. These provisional totals describe fit only. If one plausible one-step change can erase a lead, call a near tie and favor clarity. The helper tests all steps conservatively. Show the disputed criterion and what could change the decision.

For a full review give a verdict, what to keep, then rank up to three specific fixes. Quote the original phrase, explain its effect on this reader and show the smallest replacement. Provide a clean rewrite and a distinct alternative when useful or requested (e.g. lead with the finding vs the role). Score original and alternatives independently with the same evidence and exclusions. Explain the trade-off and recommend one. Keep subjects separate and fixed during a body test. Respect review-only, fixed-copy and no-rewrite requests. For blocked copy explain the gate, then score only a truthful correction if appropriate.
