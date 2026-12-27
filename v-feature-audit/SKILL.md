---
name: v-feature-audit
description: "How much of this product works? Verify promised features end to end, identify mock data, unfinished controls and missing persistence."
---

# Verify product completeness

Build the inventory from the requested scope, accepted requirements, user-visible entry points and enabled flags. Deduplicate alternate routes to the same outcome. State the role, environment and build checked. Keep an audit read-only. Use disposable fixtures for authorized write tests, never real purchases or external messages.

For each outcome trace the control, handler, request, authorization, backend, storage and visible result as applicable. Check for hardcoded responses, placeholder actions and optimistic success hiding a failure. Distinguish intended demo mode and disabled features from defects. For persisted state verify a fresh read after reload. Use v-test for targeted reproduction and reuse its evidence.

Return one row per feature with evidence and a verdict. Verified requires an observed outcome. Partial names the working and missing steps. Demo identifies the data source. Broken requires a reproduced failure or proven reachable contradiction. Unverified explains what prevented checking. Mark irrelevant layers N/A. Give counts with the inventory denominator, separate unknowns and avoid extrapolating from a sample.

For each confirmed bug show trigger, frequency and impact (1–10 with reasons), product score and confidence. Defer below 5 once unless project policy sets another threshold. Fix only authorized eligible findings and retest the affected flow.
