# Evidence and continuous improvement

## What to trust

1. Explicit employer instructions and actual correspondence settle the immediate process.
2. A randomized applicant-to-employer comparison measuring interviews would be strong evidence about wording. The saved research does not establish a universal winning formula.
3. Platform data can describe hiring ownership. A founder on a listing does not establish that emailing founders causes more interviews.
4. Practitioner guidance and self-reported wins and failures help generate alternatives. They rarely isolate the subject, body or timing.
5. Marketing and survey experiments may be credible in their own setting. Treat transfer to career outreach as uncertain.

The original research briefs supplied the candidate background, writing preferences and questions. Prior discussion summaries supplied the working sequence, body structure and local timing defaults. Some earlier links could not be recovered. The new body weights and example wording are editorial additions. See [subject-line-research.md](subject-line-research.md) for named sources, opposing findings and direct links.

## Outcome definitions

| Outcome | Record when |
|---|---|
| Open or read | Observable, otherwise unknown |
| Any reply | A human answers, including declines |
| Positive reply | Expresses interest or invites a useful next step |
| Meaningful conversation | A substantive exchange about work, fit or a concrete opportunity |
| Introduction | A real connection or referral is made |
| Interview | An interview invitation arrives |
| Opportunity | A specific potential role or offer is discussed |

Record each milestone independently, once per contact. An automated acknowledgment is not engagement. Count a rejection as a reply only. Don't count a forwarded résumé as an interview.

## Minimum log

Use an internal contact ID, company ID, segment, hiring status, recipient function, prior relationship, role, applied date, variant, subject mode, body version, evidence choice, total words, rubric version and ratings, send date, recipient-local time, follow-up dates, delivery status, outcomes with dates and stop reason. Keep private message content out of shared analytics.

## Test design

- Preselect one change. For example compare role plus qualification with role plus project for hiring managers. Keep both versions consistent with the fixed body. Test timing separately.
- Assign comparable opportunities randomly within hiring state and function. Prefer one contact per company or randomize by firm. Do not send both versions to one recipient.
- Primary outcome is at least one meaningful conversation, introduction, interview or concrete opportunity within 30 days per assigned contact. Also compare interview invitations by day 60. Count each contact once for the composite.
- Track delivery separately. Report raw counts, denominators, percentage-point differences and uncertainty. A personal batch of 30 is useful for qualitative review. It rarely settles small differences.
- Review individual failures for targeting, delivery, eligibility, timing and weak proof before blaming wording. High response and few opportunities may indicate a question that is easy to answer but poorly aligned with the goal.
- Use blinded scoring, held-out firms and a later time period before changing weights. Compare with equal weights. Keep a version history with reasons for changes. The appendix gives sample-size assumptions, reliability checks and models for larger datasets.

No scheduled testing or outreach is implied by this guide.


## Working record

Use existing authorized project writers and IDs. Otherwise return proposed rows in chat. Keep identifiers pseudonymous and raw evidence private. Reconcile by contact, firm, opportunity and event ID before adding events. Update the same event on correction. Preserve prior decisions, opt-outs and history.

```text
assignment_id,contact_id,firm_id,role_id,segment,hiring_state,function,relationship,applied_at,assigned_at,variant,subject_mode,body_version,evidence_id,words,rubric_version,profile,ratings
assignment_id,event_id,stage,event_type,occurred_at,recipient_zone,delivery,stop_reason
```

Use dated events for actual sends, reminders, redirects, delivery changes and each milestone. Keep scheduled, sent, delivered, bounced and unknown distinct. For experiments freeze the time origin before assignment (default assignment date). Report pending windows separately and keep failed deliveries in the assigned denominator. For historical outreach without assignments use first actual send and label the comparison observational. Show the delivered subset separately. For example, one referral followed by an interview, one decline, one bounce and one silent delivery among four mature assignments yield 1/4 meaningful, 1/3 among delivered if all three deliveries are confirmed. Report one referral and one interview. Propose one next test. Never change weights silently.
