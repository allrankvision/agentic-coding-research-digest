# Daily research and publishing

## Publication calendar from January 2027

At 09:00 Asia/Shanghai read WORKFLOW.md and the watchlist. Run `python3 scripts/publication_plan.py` before the steps below. An optional YYYY-MM-DD argument previews a date. This calendar governs all subsequent drafting, rendering and publishing instructions.

- Every day, search from the last successful scan cutoff with two days of overlap and an independent 21-day review. Start from the latest verified edition if state is missing. Merge into private `.digest-state/scans/YYYY-MM-DD.json` by canonical work and version. Save cutoff, sources, evidence, decisions, gaps and unresolved nominations. Retry incomplete windows. On scan-only days stop here without changing the reader, committing or sending a routine report.
- On Wednesday and Saturday (`edition=true`), merge all pending scans since the last verified publication, including older unresolved leads. Reconcile with the archive and rank the combined pool. Aim for 10–15 verified studies. Allow fewer and skip empty issues. Lead with links to the best three available cards, compare with earlier work, explain engineering implications and next experiments. Keep bilingual depth, original figures and evidence checks. Use one edition and discovery pair per issue date.
- On the last calendar day, even Sunday, a non-null `monthly` requests a separate bilingual topic review at `monthly/YYYY-MM/index.html`. Update `monthly/index.html` and link from the repository. Cover the month through the actual scan cutoff, including late additions since the prior cutoff. Compare technical approaches, trends, limitations and opportunities with links to cards and primary sources. Distinguish synthesis from measured results. Check both languages, links and mobile layout. This review requires no new edition.
- When both are due, publish both in one verified main update and report both links together. Preserve unrelated work. Verify Pages and the remote commit. Track successful scans, editions and monthly reviews separately in `.digest-state/`. On retry check published dates and months first, reuse existing artifacts and complete only missing work. Keep failed and deferred candidates for later review.

Open index.html for the latest bilingual edition. Earlier dates remain available in the reader.

## Research and selection

1. Check the latest successful earlier edition, workspace watchlist and new nominations in the digest chat. Search from the last successful scan cutoff through today, with a two-day overlap for late indexing. Independently search the last 21 calendar days for missed work, including monthly archives on both sides of a month boundary. Search unresolved nominations without a date limit and retain their received date, title, aliases and author clues.
2. Cover Agentic Coding, programming agents and software-engineering research. Search arXiv cs.SE, cs.AI and cs.CL independently, relevant proceedings, official GitHub releases, original engineering research and lab posts. Cover repository and long-horizon development, runtimes, context management, benchmarks, cost, code quality, review and developer outcomes. Record actual queries, listing pages, URLs, daily and rolling windows, and coverage gaps as research proceeds.
3. Select substantive contributions with verifiable quantitative results, tests, reproducible examples or CI evidence. Include as many supported findings as the scan yields, up to 15. Verify the original publication date, revision date and release date separately. Preserve the exact published title in both language views. Attribute reported evidence and record benchmark/version, model, harness, sample size, budget, baseline and omitted conditions in method_details.
4. Deduplicate against editions, guides and discovery using canonical work_id, title, aliases and companion repository or post. Use normalized arXiv IDs across versions. A repeat needs a new version, entry ID and dated substantive update. Label older verified misses with backfill: reader or backfill: discovery. Keep nominations open when the match is ambiguous and carry verified overflow to the next run.

## Cards and original media

Each new card includes a bilingual summary, problem, method, outcome, caveat, method_details, primary sources, topics and rating. Use editions/2026-12-17.json as the current format example. Preserve this project's work_id, version, update and results-table fields.

Check author affiliations on the covered version's author block or PDF title page. For posts and releases, use the original byline, official bio or team page. Record affiliations.organizations as distinct bilingual credited organizations, with affiliations.source pointing to the supporting source index. Use an empty organizations list when the checked source supplies no verifiable affiliation. Hosting platforms, hardware vendors and funders establish no authorship by themselves. Earlier cards may omit this field until verified.

Lead every new card with one to four author figures or official demos, followed by a sourced results table. Inspect the original paper or project before selecting media. Preserve the full composition, axes, legends, panels, precision and units. Include bilingual title, caption, alt text and author credit, the covered version and a source index to the exact figure or demo. Captions tell the reader where to look.

Use image with a local asset in figures/ when reuse terms allow it, retaining the license. Use hosted_image with a direct HTTPS preview_url for an author-hosted asset, or demo with the official poster and a source link to the actual demonstration. Keep the original source accessible when online media fails. Defer new candidates whose representative media cannot be verified and log the missing source. Older records with documented visual_gap remain readable. Images fill the card's available width at their original aspect ratio.

Score evidence, contribution and software-engineering relevance from 0 to 5, weighted 50%, 30% and 20%. Explain the strength and limitation supporting the score. Use registered topics from topics.json. Add today's briefing with links to entries from the same edition.

## Reading guidance for each research card

Use the expanded December 12 cards as examples. Keep the summary short. Write two to four connected sentences per field in English and Simplified Chinese, with equivalent facts, letting the available evidence determine length. Each field should explain its point independently and avoid repeating the results table.

- **Problem** describes the concrete software-engineering difficulty or tradeoff, why it matters for programming agents, and the question tested.
- **Method** explains the mechanism and comparison design, including what varies between conditions, what is held fixed and which cohort or subset is measured.
- **Outcome** ties the main result to its setting, baseline, units and denominator. Check arithmetic, distinguish percentage points from relative differences and explain the finding in plain language. Attribute reported results to the authors.
- **Caveat** identifies a specific limitation, the conclusion it restricts and the additional measurement needed to resolve it. Label editorial interpretations or proposed validation explicitly and keep them distinct from the authors' findings.

Verify each added factual claim at the covered primary-source version and link the relevant section or table. Keep functional correctness, benchmark utility, code-quality measures and repository activity distinct. Review the four fields in both languages at desktop and phone widths, along with date selection and archive search. The daily 09:00 run reads this workflow before drafting and applies this standard to new entries and same-day editorial revisions.

## Daily records and reader

Save editions/YYYY-MM-DD.json and discovery/YYYY-MM-DD.json. Discovery records retain candidate ID, canonical work_id, original title/date, version for selected entries, primary URL, channels, topics, decision, reason and original visual sources. Reconcile selected records with edition IDs, versions and topics.

Coverage statuses reflect the actual work: checked, partial, unavailable, not_checked or unknown. Record zero-result checks and failed access. A successful scan with no qualifying work stays in the private scan log. If access prevents a reliable scan, preserve the latest successful edition, save the incomplete discovery record and report the gap.

On a same-day retry, reuse the existing edition and reconcile discovery by candidate ID. Merge verified additions or editorial corrections in place. Retain prior editions and avoid a second issue, supplement or duplicate work for the same date.

Run:

- python3 render_digest.py --expect-latest YYYY-MM-DD
- python3 render_digest.py --check
- python3 -m unittest discover -s tests

Use the current Beijing edition date. The existing renderer validates data and atomically refreshes index.html. A validation failure preserves the last good reader. Check that a query-free opening selects the latest date and the dropdown contains date-only labels. Verify both languages, full card text, exact titles, affiliations and source links, original-media load and enlargement, results tables, scores, topic filters, briefing links and earlier editions at desktop and phone widths.

Full-library search runs offline across all editions, guides and unselected discovery candidates. Searchable text includes titles, authors, organizations, methods, results and bilingual topics. Check a cross-edition result, an unselected candidate, result navigation and the clear button. Verify local assets offline and original source links when hosted previews fail.

Every edition publication reply includes both the local reader and the [online reader](https://allrankvision.github.io/agentic-coding-research-digest/). Check the served online edition date and state it explicitly when it differs from today's local edition. If the online reader cannot be verified, report that status instead of implying today's draft is online. After successful publishing, include the commit SHA and verify that the online reader serves the same validated archive as the local reader. If publishing or deployment fails, name the last verified online edition and the concrete blocker.

## Reconcile before publishing

Publish verified scheduled outputs automatically to main and Pages. Check [main](https://github.com/allrankvision/agentic-coding-research-digest) in a separate reference directory, preserving unrelated uncommitted local work. Reconcile the union of local and main editions, including older local-only dates, before publication. Keep an existing published entry ID and archive date when duplicate versions are reconciled, preserve verified editorial improvements and substantive updates, and keep unresolved nominations. Record remote outages in discovery.

Use [PUBLISHING.md](PUBLISHING.md) for the connected GitHub fallback when local Git credentials are unavailable or the embedded reader exceeds the connector's upload size. Build large readers on a temporary branch, verify the exact object, and publish only the complete validated tree.

1. Run `python3 scripts/daily_review.py START END --peer /path/to/reference` with ISO dates covering the overlapping editions. Include additional validated draft checkouts with repeated `--peer` options. Start with the union, reconcile earlier hits, inspect normalized title collisions and companion releases, and keep an existing published ID and date when the evidence agrees. Preserve newer evaluations when an old draft reappears. Every genuine update needs its own version, ID and dated bilingual change summary.
2. Run `python3 scripts/track_labs.py /tmp/coding-links-DATE.json` and inspect the links, including the official release or paper behind a post. Check labs, benchmark teams and engineering blogs independently of arXiv. Compare task versions, model checkpoints, tool budgets, test harnesses, cost and developer outcomes. Distinguish code changes from proxy tasks such as tool memory. Record unanswered leads. A lab match only aids discovery and carries zero score.
3. From December 18 onward, record every channel in `scan_sources.json` in coverage. Under `review.scans[channel]` record both `daily` and `rolling` with actual `urls`, deduplicated canonical work `ids`, `total` and `flagged`. Include listing pagination and all flagged IDs for each window. A known count must match the retrieved set. Use null for unknown totals, explain incomplete searches and retry them. Every flagged work needs a candidate decision with that channel. Do not claim full coverage for a partial feed.
4. Use December 17 discovery as the example for `lab-watch`, `review.labs` and `review.shortlists`. Store each lab ID, URL, status and matching link count, with failures visible. Track verified organizations using `matching_labs` from `scripts/track_labs.py`. Never infer the author's affiliation from hosting or link discovery. Each eligible candidate gets its source lists in `origins`, a rating, bilingual rationale and total. Preserve the same resolved ID across source lists. Keep reasons for other decisions. Select up to 15 by evidence (50%), contribution (30%) and relevance (20%), then newer publication date and stable ID. Mark overflow lower_priority. Rebuild links and verify both languages and candidate search.
5. Fetch main again before every push and reconcile any new remote additions in an isolated checkout. Run the reader checks above and commit only the related archive, assets, renderer output and workflow changes. Push a fast-forward update to main; never force-push or discard unrelated changes. Wait for deployment and actually retrieve the served [Pages reader](https://allrankvision.github.io/agentic-coding-research-digest/). Compare its bytes with the validated HTML and compare its complete date set, entry IDs and latest edition with the source archive; a matching latest date alone is insufficient. Synchronize the same validated archive into the local reader while preserving unrelated work. If a scan, build, push or deployment fails, retain the last valid reader and report the exact blocker; do not create empty issues to disguise failed runs. Report the before/after main SHAs, local and online links, coverage gaps and counts.
