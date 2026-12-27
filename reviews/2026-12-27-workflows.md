# Individual skill review, 27 December 2026

Reviewed 37 primary workflows and five nested UI specialists. Each row records the request used to examine scope and the change made. The checks column distinguishes helper tests from instruction review. Tests cover code behavior, not implicit model selection.

## Reproduced issues and fixes

Frequency rates how commonly the triggering input arises in these workflows. Impact rates the consequence on a ten-point scale. These are engineering estimates, separate from confidence. All rows have high confidence from local fixtures. All scores met the threshold of 5.

| Skill and trigger | Frequency and reason | Impact and reason | Score | Fix |
| --- | --- | --- | --- | --- |
| v-dataset, a blank in just one CSV split changed integer inference | 5, sparse columns recur | 7, overlap went undetected | 5 × 7 = 35 | Compare CSV pairs as decoded text with sorted columns. |
| v-run-ledger, first log in a clean checkout | 4, once per new ledger | 4, false dirty marker | 4 × 4 = 16 | Capture state before creating the file. |
| v-provenance, uppercase suffixes and downloaded names such as snapshot (1).csv | 4, common download conventions | 4, valid cards reported missing | 4 × 4 = 16 | Parse emitted quoted paths first and recognize extension case. |
| v-duckdb-layer, a candidate tuple contains a null | 3, some nullable composite keys | 5, changed records disappeared from comparison | 3 × 5 = 15 | Serialize the complete tuple. Refresh prior key fingerprints before comparing. |
| v-baselines, unsorted Parquet DatetimeIndex | 4, time-indexed exports | 8, temporal validation could become shuffled CV | 4 × 8 = 32 | Sort the index and use temporal splitting. |
| v-baselines, numeric time_spent column | 4, duration features recur | 6, feature removed and wrong splitter used | 4 × 6 = 24 | Skip implicit numeric date detection. Numeric timestamps need explicit selection. |
| v-baselines, an existing ledger in the working directory without --repo | 3, comparisons in tracked experiment projects | 5, unsolicited appends including empty custom-schema rows | 3 × 5 = 15 | Require --repo and check the header before appending. |
| v-backtest-report, reversed or repeated dates | 5, newest-first exports recur | 7, drawdown depends on order | 5 × 7 = 35 | Reject unordered and duplicate dated periods. |
| v-backtest-report, unrelated or shorter weights history | 3, independent exports | 6, misleading turnover | 3 × 6 = 18 | Require matching periods and row counts. |
| v-backtest-report, a missing position silently became zero | 4, incomplete weight exports | 6, invented position changes distort turnover | 4 × 6 = 24 | Reject missing and nonfinite weights. |
| v-regression-diagnostics, commented out prior fit | 5, routine during experiments | 3, misleading fit and covariance inventory | 5 × 3 = 15 | Exclude comment tokens while preserving line references. |

## Review by skill

| Skill | Example request | Improvement | Verification |
| --- | --- | --- | --- |
| [v-auth](../v-auth/SKILL.md) | Check who may update a shared record | Trace owner, other user and signed-out requests to enforcement, separating read and write permissions. | Discovery smoke test |
| [v-chrome-extension](../v-chrome-extension/SKILL.md) | Review the release package | Compare shipped files and permissions with development settings. Source alone leaves store acceptance unknown. | 1 helper tests |
| [v-security](../v-security/SKILL.md) | Review a suspected exposed configuration value | Trace the build boundary without quoting credentials. Reuse access findings from v-auth. | Discovery smoke test |
| [v-supa-migrate](../v-supa-migrate/SKILL.md) | Preview a schema change | Keep preview read-only, verify actual ownership rules and preserve existing functions. The new timestamp-only trigger template runs as invoker. | Migration inventory smoke test, no database execution |
| [v-scaffold](../v-scaffold/SKILL.md) | Create a web project under an existing repo | Prevent a second Git initialization and omit completed setup commands. | 3 helper tests |
| [v-phase](../v-phase/SKILL.md) | Check whether phase 3 is complete | Keep verification read-only and update completion only after all required checks pass. | 2 helper tests |
| [v-reset-usage](../v-reset-usage/SKILL.md) | Preview safe housekeeping | Distinguish repository cleanup from quota questions and skill analytics. Avoid checkpoints in previews. | 32 helper tests |
| [v-venv-doctor](../v-venv-doctor/SKILL.md) | Resolve an import error | Check the failing interpreter before recommending environment changes. Remove the generic reinstall recipe. | 2 helper tests |
| [v-backtest-audit](../v-backtest-audit/SKILL.md) | Check for same-bar lookahead | Reconstruct one fill through realized P&L, including fees and timing. | 5 helper tests |
| [v-backtest-report](../v-backtest-report/SKILL.md) | Report a returns series with weights | Validate unique chronological periods, matching weight records and finite positions in both loaders. | 7 helper tests |
| [v-baselines](../v-baselines/SKILL.md) | Compare candidate models | Preserve duration features, honor temporal indexes and require explicit opt-in for logging. Qualify observed lift. | 7 helper tests |
| [v-dataset](../v-dataset/SKILL.md) | Check split overlap | Compare decoded CSV fields consistently and separate matching rows from verified leakage. | 5 helper tests |
| [v-duckdb-layer](../v-duckdb-layer/SKILL.md) | Compare repeated ingests | Keep nullable tuples in key fingerprints. Separate matching keys from payload integrity. | 2 helper tests |
| [v-metric-math](../v-metric-math/SKILL.md) | Check custom Sharpe calculations | Check each fixture outcome, unresolved names and module side effects before interpreting the process status. | 6 helper tests |
| [v-ml](../v-ml/SKILL.md) | Review scoring parity | Replay a trusted input through both transformation paths and check class order and fallbacks. | 2 helper tests |
| [v-notebook](../v-notebook/SKILL.md) | Review or clear selected notebooks | Separate repeated text from interchangeable cells. Restrict cleanup to named files. | 4 helper tests |
| [v-provenance](../v-provenance/SKILL.md) | Verify downloaded snapshots | Read emitted paths with parentheses and uppercase extensions. Separate matching bytes from source evidence. | 5 helper tests |
| [v-regression-diagnostics](../v-regression-diagnostics/SKILL.md) | Inventory fitted regressions | Exclude commented Python fits and preserve line references. Check covariance at the reported fit. | 3 helper tests |
| [v-run-ledger](../v-run-ledger/SKILL.md) | Log a training run | Capture Git state before creating the ledger. Qualify rankings across different data and splits. | 4 helper tests |
| [v-timeseries-leakage](../v-timeseries-leakage/SKILL.md) | Audit lagged predictors | Compare data release and label availability to the first validation decision across irregular observations. | 3 helper tests |
| [v-notes](../v-notes/SKILL.md) | Create project documentation | Protect existing notes and route handoff requests separately. | Discovery smoke test |
| [v-notes-update](../v-notes-update/SKILL.md) | Refresh documentation after renames | Trace changed claims back to code, preserve unchanged files and check links. | 1 helper tests |
| [v-readme](../v-readme/SKILL.md) | Update CLI installation instructions | Prefer an actual usage example when there is no visual product. Verify commands and preserve unrelated sections. | Detector smoke test |
| [v-shots](../v-shots/SKILL.md) | Refresh README images | Check final identity and rendered content before replacing existing assets. Reuse a matching local server. | 2 helper tests |
| [v-design](../v-design/SKILL.md) | Deliver a campaign carousel | Check exported crops, edge text and the standalone call to action. | Contrast helper smoke test |
| [v-frontend](../v-frontend/SKILL.md) | Investigate a repeated React request | Compare production behavior before attributing development-only work to a regression. | Probe smoke test |
| [v-perf](../v-perf/SKILL.md) | Investigate a slow interaction | Separate field and lab observations, cold and warm paths, and actual shifts from missing attributes. | 2 helper tests |
| [v-post-launch](../v-post-launch/SKILL.md) | Review public search readiness | Separate production responses, property data and paid estimates. Reuse evidence under the Treg cost rules. | 9 helper tests |
| [v-vibe](../v-vibe/SKILL.md) | Audit maintainability | Replace the style checklist with evidence about tasks, recovery and change cost. | 1 helper tests |
| [v-vibe-app](../v-vibe-app/SKILL.md) | Review an API for release | Check actual precision, timeout budgets and retention requirements. Skip dashboard styling for API-only work. | 3 helper tests |
| [v-vibe-web](../v-vibe-web/SKILL.md) | Verify public routes | Compare the homepage, a deep link and a missing route. Distinguish crawler policy from live indexing. | 8 helper tests |
| [v-vibe-ml](../v-vibe-ml/SKILL.md) | Check an AI product | Trace permissions, retrieval isolation, streaming applicability and evaluation outcomes. | 2 helper tests |
| [v-vibe-macos](../v-vibe-macos/SKILL.md) | Review a Mac release | Check the selected update channel, persistence mechanism, wakeups and object lifetime. | 4 helper tests |
| [v-cold-mail](../v-cold-mail/SKILL.md) | Write a first introduction | Separate first contact from prior exchanges. Respect campaign holds and recorded delivery. | Shared timing CLI smoke test |
| [v-follow-up-mail](../v-follow-up-mail/SKILL.md) | Decide when to remind someone | Start from confirmed sent events, resolve holds before timing and separate scheduled mail. | 12 helper tests |
| [v-resume-review](../v-resume-review/SKILL.md) | Review pasted resume text | Leave unavailable document and job-specific checks unscored. Keep the comparison rubric constant. | 6 helper tests |
| [v-writing-style](../v-writing-style/SKILL.md) | Polish copy without changing a commitment | Compare factual details and preserve quoted text and technical identifiers. | Instruction review |
| [v-boardui](../v-ui/v-boardui/SKILL.md) | Use an installed dashboard component | Check the installed export first. Preserve customizations and avoid installation during a review. | Instruction review |
| [v-component-gallery](../v-ui/v-component-gallery/SKILL.md) | Choose between drawer and dialog | Compare focus, background interaction, dismissal and unsaved state before recommending a pattern. | Instruction review |
| [v-easyui-components](../v-ui/v-easyui-components/SKILL.md) | Add an interactive button | Check keyboard, touch, reduced motion and the rendering boundary. | Instruction review |
| [v-good-css](../v-ui/v-good-css/SKILL.md) | Fix a responsive layout | Allow intentional physical coordinates, check compiled utilities and preserve keyboard and touch access. | Instruction review |
| [v-stageshow](../v-ui/v-stageshow/SKILL.md) | Produce a staged product still or loop | Separate still and motion checks. Inspect the poster and loop seam and keep demo actions synthetic. | CSS check, TypeScript and production build |

## Verification limits

The complete collection passed 166 tests with no skips. The validator checked 59 skills and 114 scripts. Stageshow passed its CSS namespace check on 81 files, type check and production build in a temporary copy. No live store submissions, paid research, deployments, email actions or database migrations ran. The review did not verify interactive behavior in a host application or third-party registry availability.

Backtest dates use a recognized column containing ISO dates or timestamps, YYYY-MM or numeric period IDs. Undated rows rely on supplied order. Convert other formats on a copy before analysis. The optional XGBoost model was unavailable. DuckDB tests require the DuckDB Python package.

## Deferred issues

No new below-threshold findings in this scope. The earlier nested-Parquet limitation in v-data-diff belongs to a different pass.
