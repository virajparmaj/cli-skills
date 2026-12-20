# Evidence Base, ATS Behavior, Safeguards, and Known Gaps

## Key Research Findings & Limits

- **Criterion validity limits (Zhang et al., 2025, AoM abstract)**: Recruiter resume ratings showed low estimated correlation with subsequent job performance or turnover (~0.04–0.07) across US nursing and Chinese sales samples; structuring assessments did not eliminate the gap. Treat resume scores as communication/evidence checks, not job-performance predictions.
- **Six-second rule qualification**: Not a universal screening constant. A 2023 study of 221 CS graduate recruiters found experience and education viewing behavior informative for advancement (experimental AUC 0.767), supporting clear, readable experience and education sections.
- **Technical skills need applied evidence (Harvard SEAS, UCSF)**: Evaluate technical candidates on technical/domain knowledge, problem complexity, execution/completion, communication, and leadership/initiative rather than technology count.
- **Substance vs reviewer inference (Chen et al., 2011; 62 interviewers, 30 firms)**: Resume information drives hiring recommendations partly through interviewer inferences (professional knowledge, interpersonal skills, general mental ability). Separate explicit resume evidence from reviewer inferences.
- **Indirect signals & holistic inconsistency (Frontiers in Psychology, 2022; US MSPB)**: Holistic reviews can reward irrelevant detail and produce inconsistent decisions; evaluate concrete evidence against job requirements rather than mimicking subjective holistic impressions.
- **Writing quality matters independently (The Signals That Matter, 2025; 183 Canadian co-op students)**: Greater detail, clarity, and structure correlated with more interviews and faster acquisition controlling for several content factors (observational; treat communication as its own dimension without assuming identical US fintech effect sizes).
- **Recruiter screening capacity & clarity (Shane Price, People Data Labs, 2025; F2)**: Reported 1,400+ applications with ~100 initially reviewed; top rejections were unclear work descriptions, missing domain background, and generic applications. Clarity of actual work outweighed minor formatting/grammar issues, and finite capacity means qualified applicants can still miss interviews.
- **Decision ownership vs tool listing (Conor Larkin, Harnham; F2)**: Credit-risk screening looks for what the candidate owned, changed, and achieved (`decision -> data -> method -> trade-off -> outcome`), with SQL/Python/ML demonstrated through work. Keep seniority boundaries strict: do not require commercial portfolio size or revenue from graduate research candidates.
- **Quant & investment research evidence separation**: Erin McDonald (Selby Jennings; F2) shows systematic-equities mandates can accept comparable research-intensive environments while specialty mandates (e.g. rates derivatives, 5+ yrs) differ sharply — never generalize one quant JD across subfields. Equity research practitioner reports (Reddit/WSO; F1) emphasize defensible 3-statement models and stock pitches assessed across multiple team roles rather than bare project titles or certificates.
- **Analytics & fraud operational judgment**: Hiring-manager threads (Reddit; F1) highlight business problem solving, data cleaning/validation, SQL/DAX correctness, experimentation/A/B testing, and stakeholder communication as differentiators over generic ML tool lists. Fraud ML roles (Straive, Enova; O) require decisioning with operational feedback loops, though production MLOps/low-latency scoring benchmarks apply to senior (2–6+ yr) roles, not new grads.
- **Automated & reviewer bias safeguards**: Automated resume evaluation and retrieval systems exhibit documented race- and gender-associated biases. Scoring must be invariant to names, nationality, photos, age, inconsequential formatting, and equivalent bullet reordering; evaluate international education by technical/academic substance and separate work authorization from capability. Separate US-market evidence from international discussions and candidate self-reports from recruiter/HM accounts.

## Documented ATS Behavior (Stage 3)

Separate five distinct operations — never treat them as one universal ATS algorithm:
1. **Parsing**: Extracting document text into structured candidate fields.
2. **Filtering**: Applying configured eligibility requirements or recruiter filters (e.g. knockout questions such as work authorization).
3. **Matching**: Comparing extracted fields against job requirements (exact and/or semantic).
4. **Ranking**: Ordering candidates by system-configured criteria.
5. **Human evaluation**: Recruiters and hiring managers deciding progression.

Synthesized post-submission workflow (employer-dependent, not universal): Application submission -> Resume parsing -> Eligibility checks -> Candidate matching/prioritization -> Recruiter review -> Hiring manager review -> Interview selection.

### Vendor Comparison (Official Docs & Audits)

| Platform | Resume extraction | Matching / ranking evidence | Automatic rejection evidence | Key documented details |
| --- | --- | --- | --- | --- |
| **Workday** | Yes | AI matching documented in Workday's own hiring (`Exceeds` / `Meets` / `Does not meet`) | Configuration-dependent | Format and word order affect parsing; avoid images/image-based styling. Separate Candidate Skills Match tool is marked for retirement (not a universal ranking rule). |
| **Greenhouse** | Yes | Optional Real Talent Matching add-on | Not by Talent Matching itself | Feb 2026 FAQ: fine-tuned LLMs extract skills, titles, years, dates, employers, and sometimes industry; matches exact + semantically similar skills; excludes names/contact info from matching; recruiters decide. |
| **Lever** | Yes | Not established by parsing docs | Not established | Supports DOC/DOCX/PDF/RTF/HTML/OpenDocument; cannot parse JPG/PNG ("test if text can be highlighted"). Form answers (e.g. location) can override resume fields. |
| **iCIMS** | Yes | Candidate Ranking algorithm | Ranking alone is not proof of auto-rejection | Feb 2025 BABL AI bias audit (Nov 2023–Nov 2024 data, gender & race/ethnicity): compares resume vs JD via proprietary skills/titles taxonomy for similarity scores & ranked list; recruiters make subsequent decisions. |
| **SmartRecruiters** | Yes | Configurable screening and prioritization | Winston Screen can auto-progress candidates meeting configured criteria | Nov 2026 docs: knockout screening removes ineligible applicants (e.g. work auth); Winston Screen uses AI-suggested questions/answers, then rule-based weights and scoring. |

### ATS Myths vs Documented Reality

| Claim | Verdict |
| --- | --- |
| Every ATS rejects resumes with columns | Not established (single-column is a risk-reduction default, not a universal rule) |
| PDFs cannot be parsed | False (selectable-text PDFs are supported; avoid image-only scanned PDFs) |
| Word documents are always better | Not established |
| Every ATS uses literal keyword matching | False (Greenhouse uses semantic similarity; iCIMS uses a skills/titles taxonomy; accurate terminology still helps software and humans) |
| White-text keyword stuffing improves ranking | No credible supporting evidence |
| Specific ATS keyword density is required | Unsupported |
| Every ATS gives a numerical score / uses AI | False |
| Successful parsing guarantees human review | False |
| One format optimizes every ATS | Unsupported |

## Research Source Register

| Source | Class | Contribution |
| --- | --- | --- |
| Zhang et al., 2025, Academy of Management | R | Resume-rating criterion validity limits |
| Paronto, 2008, Portland State University | R | Structured resume assessment and consistency |
| Resumes vs. Application Forms, 2022 (PMC9365962) | R | Limits of indirect resume signals |
| The Signals That Matter, 2025 (IJSA) | R | Writing quality and job-search outcomes |
| Chen et al., 2011 (IJSA) | R | Interviewer inferences from resume cues |
| Workday administrator documentation | O | Parsing variability by format/order; avoid images |
| Greenhouse AI guidance | O | Matching as prioritization, not autonomous hiring |
| Harvard FAS & SEAS | O | Specificity, factual claims, applied skill evidence |
| Yale Career Strategy | O | Contribution vs responsibility in bullets |
| UCSF Career Guidance | O | Five data-science evaluation dimensions |
| Quant Recruiting Guide | A | Project scrutiny and methodological defense |
| Reddit r/datascience hiring-manager thread, 2020 | F1 (self-reported) | Meaningful problem-solving vs tutorial projects |
| Conor Larkin, Harnham (LinkedIn) | F2 (high for recruiter view) | Ownership, decisions, and impact in credit-risk resumes |
| Shane Price, People Data Labs (LinkedIn) | F2 (high for personal experience) | Work clarity, domain relevance, and screening capacity limits |
| Erin McDonald, Selby Jennings (LinkedIn) | F2 (high for stated mandates) | Quant research vs specialty seniority boundaries |
| Anonymous bank quant manager (Reddit) | F1 (anonymous, limited) | Internship & deeper method-extension expectations |
| Analytics hiring managers (Reddit, 2 threads) | F1 (self-identified, moderate) | Business problems, data validation, experimentation, stakeholder clarity |
| Equity research practitioners (Reddit / WSO) | F1 (self-reported, moderate) | Defensible 3-statement models, stock pitches, multi-interviewer scrutiny |
| Man Group / Straive / Enova postings (LinkedIn) | O (high for posted reqs) | Portfolio analytics hybrid skills; senior fraud ML & ops-loop benchmarks |
| Workday Recruitment Privacy Statement (Jun 2026) & Candidate Skills Match | O | Workday internal AI grading; Candidate Skills Match marked for retirement |
| Greenhouse Talent Matching Data Processing FAQ (Feb 2026) | O | Fine-tuned LLM field extraction, semantic skill match, name/contact exclusion |
| Lever Resume Parsing documentation | O | Supported formats, image limitations, form-override behavior |
| iCIMS BABL AI Bias Audit Summary (Feb 2025) & Developer Docs | Independent audit / O | Proprietary taxonomy similarity ranking; extracted-text retrieval |
| SmartRecruiters Screening Guide (Nov 2026) | O | Knockout filtering vs rule-based Winston Screen prioritization |

Classes: `R` academic research, `O` official documentation/university guidance/job specs, `A` secondary recruiting guide, `F2` verified recruiter/screener firsthand post, `F1` self-identified or anonymous practitioner account (provisional).

## Explicit Research Gaps & Calibration Targets

Do **not** fill these gaps with invented statistics:
1. Direct US investment-research hiring-manager screening evidence (current evidence is partly community-reported).
2. Direct US quant recruiter resume-rejection examples across subfields.
3. Dedicated early-career credit-risk recruiter benchmarks (avoid transferring senior benchmarks to new grads).
4. Portfolio manager screening perspectives distinguishing research from portfolio decision-making.
5. Before-and-after resume experiments establishing causal interview-conversion gains and AI-vs-human inter-rater agreement.

Stage 4 calibration tests required to guard against inflated or inconsistent scoring: repeatability under equivalent edits/reordering, inter-rater agreement, separating rigorous academic work from superficial clones, penalizing keyword stuffing, detecting under-communicated skills, cross-role sensitivity (e.g. quant vs fraud ML), and separating substance from writing polish. Interview-probability calibration requires representative outcome data.
