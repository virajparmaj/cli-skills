# Rubrics, Role Models, and Structuring Rules

## 0–4 Criterion Rating Scale

Rate every rubric dimension from 0 to 4. Convert to weighted points via:

$$\text{Points} = \frac{\text{Rating}}{4} \times \text{Weight}$$

| Rating | Definition |
| --- | --- |
| 0 | Absent or contradicted |
| 1 | Asserted but unsupported |
| 2 | Partially demonstrated |
| 3 | Clearly demonstrated with credible evidence |
| 4 | Strongly demonstrated with depth, context, and independently understandable evidence |

## Claim Confidence Classification

Assign confidence to every assessed claim; never turn a `Low` claim into a strong achievement by rewriting.

| Confidence | Standard |
| --- | --- |
| High | Explicitly supported by a detailed accomplishment, metric, methodology, or project |
| Medium | Plausible and partially supported, but missing important context |
| Low | Asserted without sufficient evidence or dependent on ambiguous wording |

## Overall 100-Point Resume Quality Rubric

| Dimension | Key | Weight |
| --- | --- | --- |
| Role relevance and alignment | `role_relevance` | 15 |
| Technical credibility and depth | `technical_credibility` | 18 |
| Experience and project quality | `experience_project_quality` | 15 |
| Achievement and outcome evidence | `achievement_outcomes` | 12 |
| Skills relevance and substantiation | `skills_substantiation` | 8 |
| Education and foundational qualifications | `education_foundation` | 5 |
| Communication and readability | `communication_readability` | 10 |
| ATS and document integrity | `ats_integrity` | 5 |
| Problem-to-decision evidence | `problem_to_decision` | 12 |
| **Total** | | **100** |

**Problem-to-decision evidence (`Problem -> Analysis -> Decision -> Outcome`)**: Evaluates whether the candidate connects technical work to a real problem and decision. Academic/graduate projects earn strong credit via sound methodology, meaningful conclusions, and explaining what decision the results could inform — never penalize an early-career candidate for lacking commercial revenue or portfolio size. Penalize ambiguity, not lack of commercial impact.

## Three Reviewer Perspectives

Evaluate separately:
1. **Recruiter**: Can a time-constrained screener recognize target relevance, qualifications, and clarity immediately? (Clarity of work beats minor formatting polish; high application volume means even qualified candidates face capacity bottlenecks.)
2. **Hiring manager**: Is there credible proof of analytical judgment, problem-solving, data quality rigor, and usable insights rather than generic tool lists?
3. **Technical interviewer**: Can every claim withstand interrogation (why this model, baseline, metric, validation, leakage/cost controls, deployed vs prototype)?

## Role-Specific 100-Point Suitability Models

These weights are initial calibration hypotheses, not empirically validated industry constants.

| Dimension | Key | Quant research | Investment research | Portfolio analytics | Credit / fraud ML | Data science |
| --- | --- | --- | --- | --- | --- | --- |
| Role/domain alignment | `role_domain_alignment` | 15 | 15 | 10 | 10 | 10 |
| Technical/methodological depth | `technical_methodological_depth` | 25 | 15 | 15 | 20 | 20 |
| Research/model/project quality | `research_model_project_quality` | 20 | 15 | 15 | 15 | 20 |
| Business/investment/risk relevance | `business_investment_risk_relevance` | 10 | 20 | 20 | 20 | 10 |
| Programming and implementation | `programming_implementation` | 15 | 10 | 15 | 15 | 15 |
| Evidence and measurable outcomes | `evidence_measurable_outcomes` | 10 | 15 | 15 | 15 | 15 |
| Communication and presentation | `communication_presentation` | 5 | 10 | 10 | 5 | 10 |
| **Total** | | **100** | **100** | **100** | **100** | **100** |

## Material-Defect Deductions (Cap: 15 Points)

Never double-count the same underlying defect. Flag suspected fabrication for verification rather than automatically treating it as proven misconduct.

| Problem | Deduction |
| --- | --- |
| Fabricated or materially misleading achievement | 5–15 |
| Unsupported ownership or leadership claim | 2–5 |
| Misrepresented model performance | 3–8 |
| Repetitive or redundant bullets | 1–3 |
| Irrelevant technical keyword stuffing | 1–3 |
| Unexplained critical acronyms | 1–2 |
| Material readability or parsing defect | 1–5 |

## Score Interpretation Bands

Descriptive labels for resume quality only — **never** hiring thresholds or interview probabilities.

| Score | Label | Interpretation |
| --- | --- | --- |
| 85–100 | Strong resume evidence | Strong alignment and demonstrated capabilities; remaining weaknesses specific and limited |
| 70–84 | Competitive presentation | Credible qualifications, but some relevant capabilities or achievements under-communicated |
| 55–69 | Needs targeted improvement | Noticeable evidence gaps, weak positioning, or insufficient technical depth for the target role |
| 40–54 | Material weaknesses | Significant deficiencies in role alignment, evidence, or presentation |
| Below 40 | Not sufficiently demonstrated | Does not establish required capabilities convincingly |

## Target-Role Primary Evidence Maps

Preliminary competency maps to refine against the specific job description and seniority level (never apply senior benchmarks such as 5+ years, production MLOps ownership, or portfolio revenue to new-grad/early-career candidates unless required by the target JD):

- **Quantitative research & quant finance**: Distinguish four non-interchangeable evidence types: (1) mathematical foundations, (2) applied quantitative research, (3) financial-market research, and (4) professional industry experience. Prioritize research originality, probability/statistics/math foundations, numerical computing (Python/C++), backtesting/statistical robustness, and market relevance. Recognize comparable research-intensive academic work where relevant, while noting specialty differences (e.g., systematic equities vs rates derivatives). Be prepared to defend every paper, internship, and project (model choice and alternatives).
- **Investment research & equity research**: Financial statement analysis; 3-statement modeling where relevant; valuation methodology; investment thesis with bull/bear arguments, catalysts, and risks; company/industry understanding; clear written investment judgment. A bare title like "Equity Research Project" earns no credit — pitches must be independently understood and defensible across associate, senior analyst, adjacent analyst, sales, and research director lenses.
- **Portfolio analytics & asset management**: Portfolio construction and optimization; risk measurement and attribution; performance analysis; time-series analysis; accounting and financial statement fluency; Python, SQL, and communicating between technical and nontechnical audiences. Strong ML alone does not establish portfolio-management readiness.
- **Credit risk, fraud & financial ML**: Evaluate as a **decision-making narrative** (`risk/fraud decision supported -> info analyzed -> method -> trade-off -> observed result`), not just an algorithm narrative. Early-career credit: imbalanced classification, precision/recall/AUC/KS, false-positive analysis, calibration, validation, feature engineering, explainability, and understanding the operational decision. Reserve extra credit for production deployment, low-latency scoring, ops-investigator feedback loops, and MLOps/monitoring only when actually demonstrated.
- **General data science & ML**: Business problem definition; data cleaning, quality checking, and validation; SQL/DAX correctness; statistics, experimentation, and A/B testing; independent non-tutorial projects; model validation and deployment/monitoring where relevant; translating findings into stakeholder-usable decisions. Tools alone (`Python`, `SQL`, `XGBoost`, `Spark`, `TensorFlow`) are not differentiators.

## Skills Evaluation & Proficiency Classification

Evaluate skills across three dimensions: **Relevance** (matters for target role), **Evidence** (actual usage example), and **Depth** (meaningful understanding, e.g. cross-validation, calibration, error analysis, deployment vs mere tool mention).

Recommended categories (include only skills backed by actual capability):

- **Programming**: Python, SQL, R, C++
- **Statistical methods**: Regression, hypothesis testing, Bayesian statistics, time series
- **Machine learning**: XGBoost, scikit-learn, classification, clustering
- **Financial methods**: Credit risk modeling, portfolio optimization, financial modeling
- **Data engineering**: Pandas, NumPy, Spark, APIs
- **Tools**: Git, Docker, FastAPI, cloud platforms

Internal proficiency tiers (only `Demonstrated` and `Applied` drive strong skills credit; never present `Familiar` as professional proficiency):

- **Demonstrated**: Used in a substantial project or professional assignment.
- **Applied**: Used in a limited but verifiable context.
- **Familiar**: Studied or experimented with, without substantial application.
- **Unsupported**: Cannot provide a credible example or explanation.

## Requirement Coverage Table Format

Required for every JD-backed review:

| Requirement | Importance | Resume evidence | Assessment |
| --- | --- | --- | --- |
| Python | Essential | Research project | Demonstrated |
| SQL | Essential | Skills section only | Unverified |
| Model validation | High | Cross-validation and holdout evaluation | Demonstrated |
| Financial risk knowledge | High | Credit-risk research | Partially demonstrated |
| Production deployment | Preferred | API deployment | Demonstrated |

## Length, Education, and Formatting Rules

- **Length**: Early-career default is 1 page; substantial relevant experience justifies 2 pages; research-heavy candidates may justify additional space where publications/research are relevant. Cut unrelated activities and repetitive coursework used only to fill space.
- **Education (early-career order of importance)**: (1) Degree and institution, (2) Specialization or relevant concentration, (3) Competitive/relevant GPA, (4) Research and academic distinctions, (5) Relevant coursework only when establishing knowledge not already shown through research or work experience.
- **Conservative format defaults** (risk-reduction compatibility recommendations, not mandatory universal ATS rules):
  - **Layout**: Single column (avoid decorative graphics, images, and image-based styling).
  - **File format**: Selectable-text PDF (follow employer-requested format when specified; never submit image-only scanned PDFs).
  - **Font & bullets**: Conventional readable font; ordinary bullet points.
  - **Standard section labels**: `EDUCATION`, `PROFESSIONAL EXPERIENCE`, `RESEARCH EXPERIENCE`, `PROJECTS`, `TECHNICAL SKILLS`, `PUBLICATIONS` (if applicable).

## 10-Point Resume Document QA Checklist

Report document-integrity QA separately from JD requirement matching (never invent a simulated Workday/Greenhouse/iCIMS percentage score; passing 10/10 does not guarantee parsing on every system):

1. **Selectable text**: All resume text can be selected and copied (not rasterized).
2. **Extraction integrity**: Copied/extracted text preserves the intended reading order.
3. **Contact information**: Email, phone, and LinkedIn extract cleanly.
4. **Section identification**: Standard headings (`EDUCATION`, `EXPERIENCE`, `PROJECTS`, `SKILLS`) are recognizable.
5. **Employment chronology**: Company names, titles, and dates stay correctly associated.
6. **Education extraction**: Institution, degree, and graduation date are identifiable.
7. **Skills extraction**: Technical skills are visible and spelled accurately.
8. **Special characters**: Mathematical symbols, accents, and bullets survive text extraction.
9. **File integrity**: PDF/DOCX opens cleanly without corrupted or missing pages.
10. **Human readability**: A recruiter can scan and understand the work quickly.

## Consistency & Work-Authorization Checks

- **Resume vs application form**: When both are provided, check consistency across employment dates, degree completion dates, job titles, locations, skills, and work-authorization answers (application fields such as location can override resume text). Flag discrepancies for the candidate to resolve — never guess which source is correct.
- **International candidates (US applications)**: Separate (1) professional qualification fit, (2) employer work-authorization acceptance, and (3) truthful sponsorship-question answers on the form. Do not force unnecessary immigration details onto the resume.
