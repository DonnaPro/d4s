# Brief: apply the approved fact set + expertise claims to the DonnaPro site

Site source: `E:\DonnaProAstro` (Astro, MDX articles in `src/content/articles/`). Zoran (DonnaPro's operator) approved on 9 Dec 2026:
1. **The fact set**: one wording for every DonnaPro fact and market figure, site-wide.
2. **The first-person expertise claims** (Filip's / Dulguun's voice): approved, add them.
3. **The step-1 corrections** (no decision was ever needed).

Year/title updates (2026 -> 2027 in titles, meta titles, H1s, headings, "in 2026" body phrases, Updated labels) are **NOT** in scope: they go live in January. Leave every year as it is unless the year is part of a fact-set source label (e.g. "Robert Walters UK salary survey 2027" replacing an older salary source).

Several agents work in parallel, each on its own file list. **Edit only the files on your list.** Do not run `npm run build`, deploys, or git commands that write (no commit/add/stash/checkout). `npm test` (source-level, no build) and read-only commands are fine. The lead agent builds, tests, deploys to staging and commits.

## Sources (read these)
- `E:\DonnaProSEO\docs\research\olivia-review\review_data.py`: `FACTS_DONNAPRO` and `FACTS_MARKET` = (fact, say it like this, retire these versions, regex of retired versions). This is the fact set.
- `E:\DonnaProSEO\docs\research\olivia-review\drafts\claims-review.md`: the claims. One `###` section per article (title, then a line with the live URL). Table: `Section | Current | Olivia | Suggested | Why`.
- `E:\DonnaProSEO\docs\research\olivia-review\drafts\refresh-2027-review.md`: same layout, the 2027 refresh. Use it ONLY for rows that implement the fact set or a step-1 correction (see below). Skip pure year/title rows and rows that refresh other statistics outside the fact set.
- `C:\Users\benca\AppData\Local\Temp\claude\5f3f1fe7e6b741f5\65985901-7dd8-40e6-9d93-5c07cdcafeef\scratchpad\fact_hits.json`: every regex hit of a retired fact version, as of now: `{fact, file (relative to src/), line, match, ctx}`. Filter it to your files. Re-run the regexes on your files at the end to confirm.

Map an article to its file with the `publicSlug:` frontmatter (= last URL segment).

## Fact set: how to apply
- For each hit: if the sentence states a **DonnaPro** fact in a retired version, rewrite it with the "say it like this" wording, keeping the sentence natural. **Name DonnaPro in the fact sentence** ("At DonnaPro, 91% of clients stay after the 60-day trial", not "91% of our clients") where it reads naturally.
- If a hit is about competitors, freelancers, VAs in general, the market, or quotes a third party, and is true in that context, **leave it** (e.g. "freelancers juggle multiple clients" is fine; "a DonnaPro EA supports 2-3 executives" is not). Note what you left and why.
- Key DonnaPro facts: Part-time €2,700 / £2,350 a month (€32,400 / £28,200 a year); Full-time €6,500 / £5,660 a month (€78,000 / £67,920 a year). Never mention Part-time Enhanced. Assistant starts within 9 days of signing up. Top 1% of applicants, six-stage selection, **no duration** for selection. Two weeks of training before any client work. 91% of clients stay after the 60-day trial (no "annual retention", no "60-70% industry average"). 60+ hours a month back is fine in articles, never as an hours package. Available throughout DonnaPro business hours, 08:00 to 16:00 CET (not "your business hours"/"your time zone" when promised by DonnaPro). Clients per assistant: never stated; a full-time assistant has no other client. Assistants are "from the EU" / "EU assistants", never "based in the EU", never a headcount. Filip has worked with an EA since 2016. **No sales-call counts** ever ("on my sales calls", "founders often tell me").
- **Keep as is:** "EU-based" (Zoran: leave it), "110+ industries" (stays), the "€3,000 to €4,000" managed EA retainer when it is a market figure (word it as a market figure if it could read as our price).
- Market figures: replace retired figures with the fact-set figures and **recompute everything derived in the same passage** (monthly <-> yearly, totals, savings, ROI %, table rows, captions, FAQ answers that repeat the number). Name the source where the fact set names one. Salaries stay in their source currency; only add a converted figure where the page already converts, using ECB 3 Dec 2026 (£1 = €1.20, $1 = £0.77, €1 = $1.08), named in the caption. Check your arithmetic twice.
- Frontmatter `faq:` answers feed the page's FAQPage schema, so fixing them fixes the schema. Keep the YAML valid (quote answers containing `: `). Fix fact hits in frontmatter `title`/`description` too, but never change a year there.
- `src/data/seo/rank-math.json` (SEO titles/descriptions/schema) belongs to one agent only. If you are not that agent, don't edit it.

## Claims: how to apply (claims-review.md)
- Use the **Suggested** column. If it says "Same as Olivia", use the Olivia column text (stop before "⏎Olivia's note"). "Same as Olivia, DonnaPro named" = Olivia's text with DonnaPro named in the fact sentence. `⏎` = line break inside the cell (usually just ignore it).
- **Current = "Nothing yet. Goes after: "<anchor>""** -> insert the Suggested text right after that anchor sentence, in the same paragraph. The anchor may differ slightly (curly quotes, small edits): find the closest match in that section. If it is genuinely gone, put the claim where it fits best in the named Section and report it.
- **Current = existing page text** -> replace that text with Suggested.
- Suggested starting with "No claim" -> skip.
- Instructions inside the **Why** column ("Also remove X from this page", "Also change Y to Z") are approved: apply them. Same for the `**Suggested:**` notes under articles without a table, where they contain an instruction.
- Don't add a claim twice. Stories appear on one page only.

## Step-1 corrections (apply wherever they are in your files; the refresh doc has the row text)
The leftover AI caption on the career growth blog; NI "13.8%" -> 15% and "April 2026" -> April 2025 (NI: 15% above £5,000 a year since April 2025); Clockwise (product shut down: follow the refresh doc row); Boldly, Athena and Prialto terms (follow the refresh doc rows); the wrong sums (€9,500, €125,000; follow the refresh doc rows); "60 hrs (dedicated)" in our own comparison row.

## Writing rules
- No em dashes or en dashes as punctuation in text you write (use commas, colons, full stops). Plain, direct, no hype.
- Keep each file's existing spelling (UK/US), markup and components (e.g. `<Price />`, `CompareTable` props, AnswerBox). Follow how that file already writes prices.
- Don't change URLs, slugs, headings' years, or links you weren't asked to change.
- For every article whose **visible content** you changed, set frontmatter `updatedDate: '2026-12-09'`.

## Report back (keep it under ~60 lines)
Per file: one line of what changed (facts fixed, claims added/replaced). Then: hits you deliberately left and why; anything you could not apply (anchor not found, unclear row, arithmetic you were unsure of). Finally re-run the fact regexes on your files and give the remaining hit count with a reason for each.
