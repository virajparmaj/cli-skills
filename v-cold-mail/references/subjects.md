# Select independently of the body score

Freeze the body or ask for it if needed to judge a promise. Without it, label options provisional. Reject prohibited contact, fake reply prefixes, wrong recipients, false applications or introductions, intrusive details, fake urgency or incidents, unsupported results, missing promised work and misleading curiosity. Flag a fixed mismatch outside the copy.

Follow required format verbatim (X), then preserve a real same-request thread (T). Neither needs competing options. For new mail choose one mode. Use R for a posted role (ID for routing, proof for a manager), N for a real networking tie, P for a sample or method, D for business or job inquiries, U when unclear. Make a speculative job ask recognizable. Do not reward names, demographics, stage or length alone.

Compare at least two distinct truthful options unless constrained. Use the [rubric and reusable prompt](subject-line-research.md#rubric) for anchors and the [framework](subject-line-framework.json) for the 30 cases. Rate intent, relevance, forwardability and readability from 0–4. Run [score_subject.py](../scripts/score_subject.py) from the skill root, for example

```sh
python3 scripts/score_subject.py --mode R --candidate '{"subject":"Risk Analyst A17","ratings":[4,3,4,4]}' --candidate '{"subject":"Risk Analyst — model validation","ratings":[4,4,3,4]}'
```

The helper computes supplied judgments only. Without it sum weight × rating / 4 using the guide. Report provisional editorial fit separately from body quality. In a full subject review show facts, assumptions, deciding mode, weights, ratings, near ties, trade-off, confidence and what would reverse the choice. Return the recommendation verbatim. For a single requested line show only that line.
