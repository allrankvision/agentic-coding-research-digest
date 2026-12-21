# Daily research and publishing

Run daily at 09:00 Asia/Shanghai. Read this file and WATCHLIST.md at the start of each run. The daily deliverable is one standard edition in the existing bilingual reader, generated from source JSON. Open index.html without query parameters to read the latest edition. The date selector lists YYYY-MM-DD. Earlier editions remain available in that same file.

## Research and selection

1. Check the latest successful earlier edition, workspace watchlist and new nominations in the digest chat. Search from the day after that edition through today, with a two-day overlap for late indexing. Independently search the last 21 calendar days for missed work, including monthly archives on both sides of a month boundary. Search unresolved nominations without a date limit and retain their received date, title, aliases and author clues.
2. Cover Agentic Coding, programming agents and software-engineering research. Search arXiv cs.SE, cs.AI and cs.CL independently, relevant proceedings, official GitHub releases, original engineering research and lab posts. Cover repository and long-horizon development, runtimes, context management, benchmarks, cost, code quality, review and developer outcomes. Record actual queries, listing pages, URLs, daily and rolling windows, and coverage gaps as research proceeds.
3. Select substantive contributions with verifiable quantitative results, tests, reproducible examples or CI evidence. Include as many supported findings as the scan yields, up to 20. Verify the original publication date, revision date and release date separately. Preserve the exact published title in both language views. Attribute reported evidence and record benchmark/version, model, harness, sample size, budget, baseline and omitted conditions in method_details.
4. Deduplicate against editions, guides and discovery using canonical work_id, title, aliases and companion repository or post. Use normalized arXiv IDs across versions. A repeat needs a new version, entry ID and dated substantive update. Label older verified misses with backfill: reader or backfill: discovery. Keep nominations open when the match is ambiguous and carry verified overflow to the next run.

## Cards and original media

Each new card includes a bilingual summary, problem, method, outcome, caveat, method_details, primary sources, topics and rating. Use editions/2026-12-17.json as the current format example. Preserve this project's work_id, version, update and results-table fields.

Use the December 21 cards as examples of the expected research depth. Start each section with the essential finding so readers can scan it. Include enough verified context to explain how the finding was obtained.

- Research question states the comparison, what the work measures, and why the answer matters for coding agents.
- Method identifies the actual tasks or observations, model and harness, baseline, budget or repetitions, and scoring procedure wherever the source discloses them. Use named method details for definitions or protocol decisions that affect interpretation.
- Results & evidence report the main measurements with units and denominators, identify the exact figure, table or section, and explain at least one informative comparison when supported. Identify author-reported estimates, observational findings and projected values where they appear.
- Evidence limits explain which conclusions the evaluation supports and which remain untested. Prefer concrete boundaries such as a restricted sample, a proxy metric, uncontrolled variables, or lack of replication.

Link the primary source locations for the main comparison and any important secondary result. Keep the short summary and the full author figure in their existing reading order.

Check author affiliations on the covered version's author block or PDF title page. For posts and releases, use the original byline, official bio or team page. Record affiliations.organizations as distinct bilingual credited organizations, with affiliations.source pointing to the supporting source index. Use an empty organizations list when the checked source supplies no verifiable affiliation. Hosting platforms, hardware vendors and funders establish no authorship by themselves. Earlier cards may omit this field until verified.

Lead every new card with one to four author figures or official demos, followed by a sourced results table. Inspect the original paper or project before selecting media. Preserve the full composition, axes, legends, panels, precision and units. Include bilingual title, caption, alt text and author credit, the covered version and a source index to the exact figure or demo. Captions tell the reader where to look.

Use image with a local asset in figures/ when reuse terms allow it, retaining the license. Use hosted_image with a direct HTTPS preview_url for an author-hosted asset, or demo with the official poster and a source link to the actual demonstration. Keep the original source accessible when online media fails. Defer new candidates whose representative media cannot be verified and log the missing source. Older records with documented visual_gap remain readable. Images fill the card's available width at their original aspect ratio.

Score evidence, contribution and software-engineering relevance from 0 to 5, weighted 50%, 30% and 20%. Explain the strength and limitation supporting the score. Use registered topics from topics.json. Add today's briefing with links to entries from the same edition.

## Daily records and reader

Save editions/YYYY-MM-DD.json and discovery/YYYY-MM-DD.json. Discovery records retain candidate ID, canonical work_id, original title/date, version for selected entries, primary URL, channels, topics, decision, reason and original visual sources. Reconcile selected records with edition IDs, versions and topics.

Coverage statuses reflect the actual work: checked, partial, unavailable, not_checked or unknown. Record zero-result checks and failed access. A successful scan with no qualifying work produces an empty edition. If access prevents a reliable scan, preserve the latest successful edition, save the incomplete discovery record and report the gap.

On a same-day retry, reuse the existing edition and reconcile discovery by candidate ID. Merge verified additions or editorial corrections in place. Retain prior editions and avoid a second issue, supplement or duplicate work for the same date.

Run:

- python3 render_digest.py --expect-latest YYYY-MM-DD
- python3 render_digest.py --check
- python3 -m unittest discover -s tests

Use the current Beijing edition date. The existing renderer validates data and atomically refreshes index.html. A validation failure preserves the last good reader. Check that a query-free opening selects the latest date and the dropdown contains date-only labels. Verify both languages, full card text, exact titles, affiliations and source links, original-media load and enlargement, results tables, scores, topic filters, briefing links and earlier editions at desktop and phone widths.

Full-library search runs offline across all editions, guides and unselected discovery candidates. Searchable text includes titles, authors, organizations, methods, results and bilingual topics. Check a cross-edition result, an unselected candidate, result navigation and the clear button. Verify local assets offline and original source links when hosted previews fail.

## Reconcile before publishing

The 09:00 Shanghai run writes a local edition. Check [main](https://github.com/allrankvision/agentic-coding-research-digest) in a separate reference directory, preserving uncommitted local work. A remote outage should be recorded in discovery. Keep the latest validated local history and any pending nominations. Publish to GitHub only when requested for a specific run.

1. Run `python3 scripts/daily_review.py START END --peer /path/to/reference` with ISO dates covering the overlapping editions. Include additional validated draft checkouts with repeated `--peer` options. Start with the union, reconcile earlier hits, inspect normalized title collisions and companion releases, and keep an existing published ID and date when the evidence agrees. Preserve newer evaluations when an old draft reappears. Every genuine update needs its own version, ID and dated bilingual change summary.
2. Run `python3 scripts/track_labs.py /tmp/coding-links-DATE.json` and inspect the links, including the official release or paper behind a post. Check labs, benchmark teams and engineering blogs independently of arXiv. Compare task versions, model checkpoints, tool budgets, test harnesses, cost and developer outcomes. Distinguish code changes from proxy tasks such as tool memory. Record unanswered leads. A lab match only aids discovery and carries zero score.
3. From December 18 onward, record every channel in `scan_sources.json` in coverage. Under `review.scans[channel]` record both `daily` and `rolling` with actual `urls`, deduplicated canonical work `ids`, `total` and `flagged`. Include listing pagination and all flagged IDs for each window. A known count must match the retrieved set. Use null for unknown totals, explain incomplete searches and retry them. Every flagged work needs a candidate decision with that channel. Do not claim full coverage for a partial feed.
4. Use December 17 discovery as the example for `lab-watch`, `review.labs` and `review.shortlists`. Store each lab ID, URL, status and matching link count, with failures visible. Track verified organizations using `matching_labs` from `scripts/track_labs.py`. Never infer the author's affiliation from hosting or link discovery. Each eligible candidate gets its source lists in `origins`, a rating, bilingual rationale and total. Preserve the same resolved ID across source lists. Keep reasons for other decisions. Select up to 20 by evidence (50%), contribution (30%) and relevance (20%), then newer publication date and stable ID. Mark overflow lower_priority. Rebuild links and verify both languages and candidate search.
5. For an authorized release, fetch main again before pushing. Reconcile new remote additions, run the reader checks above, push a fast-forward update and compare the served [Pages reader](https://allrankvision.github.io/agentic-coding-research-digest/) with the validated HTML. Retain the previous reader on failure. Report the two SHAs, coverage gaps and counts.
