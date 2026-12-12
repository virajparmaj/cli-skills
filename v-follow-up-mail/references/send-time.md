# Choosing an email delivery time

Use this shared guide for cold email, application email and follow-ups. It recommends times only. Never send, schedule or change a tracker on the strength of a recommendation.

## Decide the date first

1. Check the actual thread, company instructions, stage, attempts and who owes the next step. A stop or redirect ends reminders to that person. Preserve agreed dates, hours and zones. Reply promptly to active requests and keep interview thanks within about 24 hours. A real offer, interview or application deadline takes priority over weekday preferences. An earlier factual deadline notice is a separate action from a routine reminder.
2. Use the recipient’s stated zone or verified working city. For a remote recipient, the role location can be misleading. If needed, use the company headquarters zone as an **explicit, low-confidence assumption** or ask for the city. With neither, give a conditional local window and leave the conversion unresolved. Use the sender’s actual zone when supplied. Viraj’s default is Champaign, Illinois (`America/Chicago`).
3. Convert the relevant event to the recipient’s calendar before counting. Exclude day zero. Check local holidays, company closures and known absences. Supply every unavailable date, excluding a stated day back if available then. When only the return time constrains delivery, keep the elapsed interval and use that instant as a lower bound. Disclose unverified calendar assumptions.
4. Apply the stage interval before choosing an hour. Never move an ordinary follow-up earlier to hit a preferred weekday. A promised update **by Friday** allows all of Friday. An invitation to **contact me Friday** permits Friday itself.

## Pick a time and convert it

Prefer Tuesday–Thursday **08:00–11:00** recipient local time, then **11:00–12:00** as an alternative. Monday is fine, Friday secondary. Avoid weekends, late evenings and overnight sends by default. Keep a due Monday or Friday when the commitment calls for it. Use date-aware IANA zones for both clocks. For example, 08:30 in San Francisco on December 15, 2026 is 10:30 in Champaign. Never apply a fixed CST or PST offset year-round.

Run `scripts/send_time_optimizer.py` from either installed mail skill (Python 3.9+). Examples use a fixed as-of instant for reproducibility. Omit it for live planning.

```sh
python3 scripts/send_time_optimizer.py initial --recipient America/Los_Angeles --as-of 2026-12-11T16:00-06:00
python3 scripts/send_time_optimizer.py reminder --anchor 2026-12-15 --recipient America/New_York --closed 2026-12-25 --as-of 2026-12-18T08:00-06:00
python3 scripts/send_time_optimizer.py promised --anchor 2026-12-11 --hq America/Denver --closed 2026-12-14 --as-of 2026-12-12T13:00-06:00
```

| Mode | Date input and meaning |
| --- | --- |
| `initial` or `application` | First email or submission email. Never delay a portal submission to optimize the email. |
| `reminder` | `--anchor` = actual introduction date. Default 5–7 business days. Use `--days FIRST LAST` for the applicable stage or user interval, e.g. `--days 7 10` for application-only status. |
| `second` | Only if justified and permitted. Anchor on the **first reminder**, default 7–10 business days later. Respect any stricter stage limit. |
| `promised` | Anchor on the last day of the latest update window. Next working day by default. Use `--days 1 2` for a final interview when appropriate. |
| `due` | Anchor on an already determined contact date, e.g. an invitation or an agreed return with work. Only that day is considered. |

- Supply `--recipient` or the labeled fallback `--hq`. Override `--sender` if needed. Repeat `--closed YYYY-MM-DD` for holidays and absences. The script assumes Monday–Friday unless given ISO working days, e.g. `--workdays 7 1 2 3 4`. It does not retrieve calendars.
- Use offset-bearing instants for `--as-of`, `--not-before` (such as a 48-hour wait) and `--deadline` (exclusive). With a deadline, the first eligible day takes priority. For a specific agreed hour, convert that exact instant directly. If no morning fits, honor a live deadline promptly within the allowed period. For an elapsed reminder window, reassess relevance before suggesting the next working date. Never backdate or stack reminders.
- Give the recommended weekday, date, time and zone on **both** clocks, one feasible alternative if available, the anchor or constraint that selected the date, and confidence with its basis. Separate reliable calendar arithmetic from uncertainty about outcomes. Explain any assumptions outside the email. Honor copy-only or date-only requests.

## Evidence and experiments

These are hypotheses from the supplied December 11, 2026 research notes. The studies concern commercial outreach. They cannot establish the best hour for a job seeker. Check original populations, dates, denominators and time zones before quoting statistics.

| Source in the notes | What it can inform |
| --- | --- |
| [Belkins 2026](https://belkins.io/blog/best-time-to-send-email) · 7.5M B2B emails | Morning replies and meetings, slight midweek advantage. |
| [Sales.co, December 2026](https://sales.co/research/best-time-to-send-cold-email) · 1.33M emails | Broad weekday performance and follow-up contributions. Eastern timestamps lack recipient zones, so local-hour rankings remain unknown. |
| [CIENCE](https://www.cience.com/blog/best-time-to-send-cold-emails-and-get-replies/) · 6M emails | Early local morning and Wednesday as candidates to test. A share of replies differs from a reply rate per delivery. |
| [Belkins 2024 benchmarks](https://7292705.fs1.hubspotusercontent-na1.net/hubfs/7292705/Email%20marketing/All%20downloadables%20-%202024/B2B%20email%20benchmarks%20-%202024%20report.pdf) | Recipient-zone methodology and hourly comparisons. |
| [Emailchaser](https://www.emailchaser.com/cold-email-benchmarks) | When replies arrived. Reply time alone cannot identify the best send time. |
| [OutreachCompare](https://outreachcompare.com/best-day-and-time-to-send-cold-email/) | Secondary comparison. Check underlying studies for overlapping samples. |

For optional tests, try 07:30–10:00 for a founder or CEO, 08:00–10:00 for a COO, 08:30–11:00 for recruiting or HR, and 09:00–11:00 for senior peers. Keep 08:00–11:00 for CTOs, CFOs, department heads and hiring managers. These are unproven starting ranges. A title alone never establishes availability.

Prefer an expressed contact preference. When relevant and allowed, compare repeated public posts, comment replies or a dated hiring event with the thread. Identify verified activity separately from industry benchmarks and guessed availability. Use a consistent pattern only to break a tie. A single timestamp says little, and even repeated public activity cannot reveal private inbox habits.

Test one change across comparable roles, stages and channels. Record local send time separately from opens and reply timestamps. Compare human replies, positive replies, meetings and interviews separately per delivered email, with counts, equal observation periods and unanswered messages included. Keep automatic replies separate. Avoid causal claims from small or observational samples.
