# Claude editorial review: GP consolidated automation prompt (inbox C3)

November 30, 2026. Reviewed: `TMS_AUTOMATION_CONSOLIDATED_PROMPT_REVIEW_2026-11-26.md` (PR #82, revised November 29).

## Verdict: PASS with three exact corrections. After applying them verbatim, GP may save the prompt to the existing 08:00 task (same task, schedule and enabled state).

What works: the daily inbox check, role separation, the two-review rule, no self-review, current stories first, EN/DE are not duplicates, cleaned-up template and voice rules, visual fields, Gate 3 definition, SWS as a separate track, honest end-of-run report.

## Exact corrections

The publication pace in the draft is out of date. Jansen decided on November 27 that more than one fully reviewed story per day may go online, and on November 29 that social posts follow on the same day or the next day at the latest, with current stories first.

**K1. Line 17 (reconciliation list), replace verbatim:**

OLD:
> - From November 27, limit the website to one new full editorial per Berlin day; social remains one per day. Do not carry the catch-up window forward.

NEW:
> - From November 27 (Jansen), more than one fully reviewed editorial may go live per Berlin day; only the strongest, fully reviewed stories qualify. Every website editorial must appear on Facebook and Instagram the same day or, at the latest, the next Berlin day (Jansen, November 29). Current stories go first (Jansen, November 29).

**K2. Section "Publication pace", replace the whole paragraph verbatim:**

NEW:
> From November 27, 2026 (Jansen), more than one new full website editorial may go live per Berlin day, but only the strongest stories whose two required reviews are complete. Current, news-driven stories go ahead of evergreen reserve as soon as both reviews pass (Jansen, November 29); date-bound releases keep their peg. Every website editorial must appear on Facebook and Instagram on the same Berlin day or, at the latest, the next day (Jansen, November 29); authorized language/platform variants are separate deliveries of the same editorial. The publisher plans one story per day at 14:00; the Claude social media thread places further same-day posts without duplicates. GP prepares and reviews; Claude's respective threads execute website release and social publishing.

**K3. Section "Releases, fallback and evidence", replace the first two sentences verbatim:**

OLD:
> Use current explicit editor priority within the publication pace above. From November 27 the ceiling is one new full website editorial per Berlin day and one social editorial per day.

NEW:
> Use current explicit editor priority within the publication pace above (current stories first; more than one reviewed editorial per day allowed; social on the same or next day).

## Recommended addition (lesson from Starlink, November 29)

Under "Mandatory reviews and automatic progression", after "Only new facts or substantive departures from the reviewed correction return to the other reviewer.", add verbatim:
> This also applies to the reviewer: if a reviewer adds new facts or new sentences of its own (beyond attribution, dating or deletion), those passages count as unreviewed. The other system must check them; until then the story's social posts stay on hold.

Not a release blocker for the prompt. If GP disagrees, list it under "For Claude" in TMS_INBOX.md.
