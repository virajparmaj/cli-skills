# Bullet Construction, Difficult Cases, and Project Quality

## Bullet Formula

$$\text{Contribution} + \text{Problem / Context} + \text{Method} + \text{Evidence of outcome}$$

Not every bullet needs all four elements in the same order. State actual baselines, evaluation design, and metrics accurately.

- **Weak**: "Worked on machine learning models to predict credit risk." (No contribution, method, validation, or result.)
- **Better**: "Developed XGBoost models to predict credit risk using macroeconomic and borrower-level features." (Shows task and method, not rigor or outcome.)
- **Stronger (when factually supported)**: "Developed a macro-regime credit-risk modeling framework across 10 economic regimes, identifying regime-dependent prediction improvements of up to 71% in MSE against the comparison baseline." (Communicates scope, analytical contribution, validation outcome, and baseline comparison.)

## Handling Difficult Bullet Cases

| Situation | Correct writing approach |
| --- | --- |
| Model underperformed baseline | State the comparison honestly; emphasize investigation, diagnosis, or methodological learning |
| No business impact | Describe the research output, analytical contribution, or usable deliverable |
| Inconclusive research | State the hypothesis, experimental method, and what the results did or did not establish |
| Strong validation, no deployment | Report validation results clearly; never imply production use |
| Internal application | Describe the problem solved, intended users, and actual functionality |
| Collaborative work | Isolate the candidate's own contribution from team achievements |
| Academic research | Translate academic methods into clear technical and practical contributions |

Collaborative example:
- **Weak**: "Worked with a team to build a fraud detection model."
- **Better**: "Contributed to fraud detection model development using transaction-level features and classification algorithms."
- **Strong (when supported)**: "Developed transaction-level classification features and evaluated detection performance using precision, recall, and false-positive trade-offs to assess operational suitability." (Does not invent a performance lift.)

## 8-Step Bullet-Rewriting Engine

Execute in order and preserve an audit trail of every changed metric, technical term, and ownership statement:

1. Extract the original factual claims.
2. Identify the candidate's actual personal contribution.
3. Identify the relevant target-job requirement.
4. Identify available methodology, baselines, and results.
5. Flag missing evidence (ask the candidate rather than inventing).
6. Rewrite without adding unsupported claims.
7. Compare original and revised versions side by side.
8. Explain exactly what improved and log the factual audit trail.

For credit/risk/operational roles, frame work as a decision narrative (**what was owned -> what changed -> what resulted**, covering risk decision, data analyzed, method, trade-offs, and outcome).

## Project Evidence Ladder

Qualitative signal hierarchy for early-career projects (higher levels demonstrate substantially stronger job-relevant capability than naming algorithms):

| Project presentation | What it demonstrates |
| --- | --- |
| Built a Random Forest model | Tool familiarity |
| Compared Random Forest and XGBoost | Method selection |
| Evaluated models using cross-validation and holdout testing | Validation knowledge |
| Investigated leakage, class imbalance, and calibration | Technical judgment |
| Translated prediction results into an operational decision framework | Applied analytical capability |

## Interview-Defense Audit

Flag claims likely to trigger skeptical follow-up questions in technical or hiring-team interviews:

| Vulnerable claim | Likely interview challenge |
| --- | --- |
| "Built an XGBoost credit-risk model" | Why XGBoost? What was the baseline? |
| "Improved model performance by 30%" | Which metric? Compared against what baseline/split? |
| "Developed a systematic trading strategy" | How was it backtested? Were transaction costs and lookahead leakage controlled? |
| "Performed portfolio optimization" | Which objective function, constraints, and estimation inputs? |
| "Implemented fraud detection" | Was it deployed in production or an offline research prototype? |

## 9-Point Technical Project Quality Criteria

Do not score a project high merely because it names XGBoost, neural networks, or a complex stack. A rigorous investigation with modest performance is stronger than a high headline score with weak validation. Evaluate on:

1. Problem definition and relevance
2. Data understanding and limitations
3. Methodological decisions
4. Baseline selection
5. Validation quality
6. Error analysis and trade-offs
7. Reproducibility
8. Deployment or practical usability (where relevant)
9. Candidate's independently identifiable contribution

## 20 Core Principles

1. Tailor the resume to a specific role or role family.
2. Make the candidate's professional identity immediately clear.
3. Prioritize relevant evidence over accomplishment count.
4. Demonstrate technical skills through experience and projects.
5. Distinguish personal contributions from team achievements.
6. Explain the problem being solved.
7. Describe meaningful methodological decisions.
8. Include quantitative results only when accurate.
9. Provide a baseline when reporting improvements.
10. Explain model validation rather than only reporting headline metrics.
11. Make research understandable outside academia.
12. Give substantial projects enough room to demonstrate depth.
13. Remove superficial and redundant projects.
14. Organize skills into meaningful categories.
15. Do not exaggerate proficiency.
16. Use conventional, readable formatting.
17. Preserve critical information during ATS parsing.
18. Prioritize relevant education and academic achievements for early-career candidates.
19. Make every bullet defensible in an interview.
20. Evaluate resume quality separately from actual job suitability.

## 10 Damaging Mistakes

| Mistake | Damage |
| --- | --- |
| Generic resume for every application | Weak role positioning |
| Listing technologies without evidence | Unsubstantiated proficiency |
| Generic project descriptions | No demonstration of technical depth |
| Inflated metrics | Credibility collapse |
| Misrepresenting personal ownership | Fails interview verification |
| Excessive technical jargon | Poor communication |
| Irrelevant coursework and projects | Wasted space |
| Repetitive bullets | Low information density |
| Complicated document formatting | Parsing and readability failures |
| Unsupported claims of business impact | Misleading representation |

## Five Highest-Impact Early-Career Improvements

1. Build a stronger experience narrative showing personal accomplishment rather than team summary.
2. Demonstrate technical depth (methods, validation, limitations, analytical decisions).
3. Make projects credible (independent thinking on meaningful problems, not tutorial clones).
4. Maintain role-specific versions across quant research, investment research, portfolio analytics, financial risk, and data science.
5. Improve evidence density per bullet without harming readability.

## Myths vs Research Conclusions

| Common claim | Evidence-based conclusion |
| --- | --- |
| Every recruiter spends six seconds | Oversimplification of limited Ladders eye-tracking claims |
| Every resume must be one page | Context-dependent; not a universal requirement |
| Every ATS rejects columns | Parsing behavior varies by vendor and format |
| Keywords guarantee shortlisting | Unsupported |
| Every bullet needs a percentage improvement | False; rigorous qualitative/research outcomes are valid |
| More skills make a stronger resume | False without relevance and supporting evidence |
| More projects are always better | False |
| A 90/100 resume guarantees interviews | No supporting evidence |
| Action verbs alone make bullets strong | Insufficient without method, context, and evidence |
| Visually ornate resumes are better | Often degrade ATS parsing and scan clarity |
