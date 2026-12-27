---
name: v-resume-review
description: "Evaluate resumes objectively against evidence standards and target roles, audit JD requirement coverage, and produce truthful, audit-trailed revisions without inventing metrics, skills, or ownership."
---

# Objective Resume Review

Evaluate what the resume actually demonstrates, not how impressive it sounds. Keep four outcomes strictly separate:

- **Resume quality**: how accurately and clearly the candidate communicates qualifications.
- **Role suitability**: how closely verified capabilities match the target role.
- **Screening effectiveness**: whether relevant evidence is readable and recognizable to recruiters, hiring managers, and ATS parsers.
- **Interview outcomes**: whether the application converts to an interview (cannot be inferred from a rubric score without outcome data).

A 90/100 score is **not** a 90% interview probability.

## Non-negotiable safeguards

Never:
- Invent metrics, baselines, or outcomes.
- Inflate model performance or imply production deployment from offline validation.
- Turn team achievements into individual ownership.
- Claim skill proficiency from keyword presence alone (`Python`, `SQL`, `XGBoost`, `Spark`, `TensorFlow` are not achievements).
- Penalize early-career/academic candidates for lacking commercial revenue, portfolio size, or senior production scale — penalize ambiguity, not lack of commercial impact.
- Assume an unlisted skill is absent from the candidate's actual capabilities.
- Let names, demographics, nationality, photos, age, work-authorization status, or inconsequential formatting/ordering differences alter technical or academic ratings. Evaluate international credentials by actual technical and academic evidence, and keep professional suitability separate from work-authorization eligibility or sponsorship form answers.
- Confuse an ATS parsing/matching check with recruiter suitability, invent a simulated ATS percentage score, or report interview-odds predictions.

When an improvement depends on unstated facts, flag `[MISSING FACT: ...]` and ask focused questions rather than guessing.

## Evaluation workflow

1. **Extract facts** — Parse education, experience, projects, skills, metrics, dates, and explicit claims from the supplied resume, alongside the target job description (JD), seniority level, and role family if provided.
2. **Verify evidence & three reviewer lenses** — Classify every assessed claim by confidence (`High` = supported by detailed method, metric, and context; `Medium` = plausible/partial, missing context; `Low` = asserted or ambiguous). Never rewrite a `Low` claim into a strong achievement. Classify skills as `Demonstrated`, `Applied`, `Familiar`, or `Unsupported`; only the first two drive strong skills-section credit. Assess separately from the **Recruiter** (clarity, domain fit, rapid recognition), **Hiring manager** (analytical judgment, problem-to-decision logic, data rigor), and **Technical interviewer** (defensibility under follow-up questioning) perspectives. See [references/rubrics-and-roles.md](references/rubrics-and-roles.md).
3. **Score objectively** — Rate each rubric criterion `0–4` (`0` absent/contradicted, `1` asserted/unsupported, `2` partially demonstrated, `3` clearly demonstrated, `4` strongly demonstrated with depth, context, and independent clarity). Use the **overall 9-dimension rubric** (including `problem_to_decision`: `Problem -> Analysis -> Decision -> Outcome`) for resume quality and, when a target role applies (`quant_research`, `investment_research`, `portfolio_analytics`, `credit_fraud_ml`, `data_science`), the **role-specific 7-dimension rubric** for suitability. Apply material-defect penalties (max **15 points**, no double counting; flag suspected fabrication for verification rather than asserting misconduct). Compute exact scores with:
   ```sh
   python3 scripts/score_resume.py --model overall --ratings '...' --deductions '...'
   ```
   See [references/rubrics-and-roles.md](references/rubrics-and-roles.md) for all weights, penalty ranges, and score bands.
4. **Audit coverage, projects, ATS QA, and consistency** — Map every JD requirement to resume evidence (`Essential`/`High`/`Preferred` vs `Demonstrated`/`Partially demonstrated`/`Unverified`/`Missing`). Evaluate technical projects on the 9-point project standard and project evidence ladder (tool familiarity < method selection < validation < technical judgment < operational decisioning). Flag claims vulnerable to interview interrogation (missing model rationale, baseline, metric/split, leakage/cost controls, or prototype-vs-production status). Run the 10-point Document QA checklist separately from requirement matching (single-column, selectable-text PDF default, standard labels, ordinary bullets; never claim 10/10 guarantees parsing across every ATS). When application-form answers are also supplied, flag any date, title, location, skill, or authorization discrepancies without guessing which source is right. See [references/bullets-and-projects.md](references/bullets-and-projects.md) and [references/evidence-and-safeguards.md](references/evidence-and-safeguards.md).
5. **Revise with an audit trail** — Run the 8-step bullet engine for weak or targeted bullets: extract original factual claims -> isolate personal contribution -> map to JD requirement -> extract available method and results -> identify missing evidence -> rewrite using `Contribution + problem/context + method + evidence of outcome` (and decision-narrative / difficult-case rules) without adding unsupported claims -> compare original vs revised -> explain what improved and log every changed metric, technical term, or ownership claim.

If no target posting was supplied, keep job-specific coverage and scoring unassessed. With plain text alone, leave layout and PDF extraction checks unverified. Separate missing evidence from missing experience. For before-and-after scoring hold the target and rubric fixed and explain which verified evidence changed the result.

## Required output format

Deliver all 12 sections below for a full review (for narrow requests, return only the requested section while preserving all safeguards):

1. **Overall resume quality score** — 0–100 score, descriptive band, 0–4 breakdown across all 9 dimensions (including `Problem -> Analysis -> Decision -> Outcome`), and any capped deductions (note that score measures resume evidence, not interview odds).
2. **Target-role suitability score** — Role-specific weighted score (or role-alignment verdict if outside the five finance/data tracks) kept distinct from resume quality and calibrated to target seniority.
3. **Technical credibility & reviewer-lens assessment** — Method, baseline, validation rigor, claim confidence (`High`/`Medium`/`Low`), Recruiter vs Hiring Manager vs Technical Interviewer takeaways, and interview-defense questions on vulnerable claims.
4. **ATS & document integrity assessment** — Reproducible 10-point Document QA result, layout/length/section order, and resume-vs-application discrepancies (kept separate from JD matching and without fake ATS scores).
5. **Up to five evidenced strengths** — Backed by specific resume evidence.
6. **Up to five evidenced weaknesses** — Prioritized by impact on screening and technical credibility.
7. **Missing job requirements** — Requirement Coverage table (`Requirement | Importance | Resume evidence | Assessment`).
8. **Bullet-by-bullet recommendations** — Weak/improvable bullets with diagnosis, revised wording (using verified facts only), audit trail of changes, and focused questions where facts are missing.
9. **Skills to add, remove, or substantiate** — Mapped to `Demonstrated` / `Applied` / `Familiar` / `Unsupported`.
10. **Sections to shorten or expand** — Concrete space-allocation edits.
11. **Revised resume** — Complete, copy-ready revision using strictly verified candidate facts (mark unresolved gaps with `[MISSING FACT: ...]` instead of fabricating).
12. **Before-and-after score comparison & evidence warnings** — Original vs revised scores (keeping unverified gaps uncredited) plus unsupported-claim and verification flags.
