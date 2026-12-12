# Daily research and publishing

Run daily at 09:00 Asia/Shanghai. Read this file and WATCHLIST.md at the start of each run. The daily deliverable is one standard edition in the existing bilingual reader, generated from source JSON. Open index.html without query parameters to read the latest edition. The date selector lists YYYY-MM-DD. Earlier editions remain available in that same file.

## Research and selection

1. Check the latest successful earlier edition, workspace watchlist and new nominations in the digest chat. Search from the day after that edition through today, with a two-day overlap for late indexing. Independently search the last 21 calendar days for missed work, including monthly archives on both sides of a month boundary. Search unresolved nominations without a date limit and retain their received date, title, aliases and author clues.
2. Cover Agentic Coding, programming agents and software-engineering research. Search arXiv cs.SE, cs.AI and cs.CL independently, relevant proceedings, official GitHub releases, original engineering research and lab posts. Cover repository and long-horizon development, runtimes, context management, benchmarks, cost, code quality, review and developer outcomes. Record actual queries, listing pages, URLs, daily and rolling windows, and coverage gaps as research proceeds.
3. Select substantive contributions with verifiable quantitative results, tests, reproducible examples or CI evidence. Include as many supported findings as the scan yields, up to 20. Verify the original publication date, revision date and release date separately. Preserve the exact published title in both language views. Attribute reported evidence and record benchmark/version, model, harness, sample size, budget, baseline and omitted conditions in method_details.
4. Deduplicate against editions, guides and discovery using canonical work_id, title, aliases and companion repository or post. Use normalized arXiv IDs across versions. A repeat needs a new version, entry ID and dated substantive update. Label older verified misses with backfill: reader or backfill: discovery. Keep nominations open when the match is ambiguous and carry verified overflow to the next run.

## Cards and original media

Each new card includes a bilingual summary, problem, method, outcome, caveat, method_details, primary sources, topics and rating. Use editions/2026-12-12.json as the current format example. Preserve this project's work_id, version, update and results-table fields.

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

## Publish to GitHub main

The user has authorized daily publication directly to this project's GitHub main. This supersedes the earlier dated-branch and draft-PR convention. Check local Git status and remote main before editing and again before publication. Preserve unrelated changes. Commit only the relevant source JSON, original assets, templates, renderer, workflow and generated reader.

After validation, safely fast-forward or reconcile with new remote changes, push main without force, and verify that the remote commit matches the published commit. Reuse same-day records on retries. If credentials, branch protection or a conflict blocks publication, retain the verified local deliverable and report the specific blocker. Return an absolute reading link to index.html, the edition date, commit SHA, validation results and material coverage gaps.
