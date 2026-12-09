"""Build the two review drafts (Markdown for build_doc.py) from Olivia's parsed docs + review_data.py.

usage: python build_review.py <parsed.json> <out_dir>
"""
import json, os, re, sys, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from review_data import *  # noqa

parsed = json.load(open(sys.argv[1], encoding='utf8'))
OUT = sys.argv[2]
ASTRO = 'E:/DonnaProAstro/src'
REPORT = 'https://docs.google.com/document/d/1QUqBStfa530NrCJ0z-r9CDcp04pXoYCyYHZkrSAMTuo/edit'
OLIVIA_A = 'https://docs.google.com/document/d/1wEyAycCq4XkFcUZiRjgnm_LnTozbWbV47LDEgbf0aWQ/edit'
OLIVIA_B = 'https://docs.google.com/document/d/1AfCsfTiyHB5HagTs7kGJvrzcW6Ux2-yEtPx2Trkd0rs/edit'
problems = []


def clean(s):
    s = s or ''
    s = re.sub(r'\\([\[\]~#$*_.\-&|()])', r'\1', s)
    s = s.replace('|', '/').replace('\n', ' ').replace('$$', '$').strip()
    return s.replace('>>', '⏎')


def slug(url):
    return url.rstrip('/').split('/')[-1]


# ---------------------------------------------------------------- live "where to fix" counts
files = [f for f in glob.glob(ASTRO + '/**/*', recursive=True)
         if os.path.isfile(f) and f.endswith(('.mdx', '.md', '.ts', '.astro', '.json'))
         and 'firecrawl-' not in f and 'node_modules' not in f]
texts = {f: open(f, encoding='utf8', errors='ignore').read() for f in files}


def where(rx):
    if not rx:
        return '-'
    hits = []
    for f, t in texts.items():
        n = len(re.findall(rx, t, flags=re.I))
        if n:
            name = os.path.splitext(os.path.basename(f))[0]
            if name == 'index':
                name = os.path.basename(os.path.dirname(f)) + ' page'
            if name == 'rank-math':
                name = 'SEO titles (rank-math.json)'
            hits.append((n, name))
    if not hits:
        return 'None left'
    hits.sort(reverse=True)
    names = ', '.join(h[1] for h in hits[:6]) + (f' and {len(hits) - 6} more' if len(hits) > 6 else '')
    return f"{len(hits)} file{'s' if len(hits) > 1 else ''}: {names}"


def fact_table(rows):
    out = ['| Fact | Say it like this, on every page | Retire these versions | Files to check (site source, 8 Dec) |', '|---|---|---|---|']
    for fact, say, retire, rx in rows:
        out.append(f'| **{clean(fact)}** | {clean(say)} | {clean(retire)} | {where(rx)} |')
    return '\n'.join(out)


FRONT = '---\ntitle: {title}\neyebrow: Report\nmeta: Review of Olivia\'s {date} doc · Prepared for Zoran · 8 Dec 2026\nfooter: DonnaPro · Internal\n---\n\n'

BIG_PICTURE = f'''## The bigger picture
Olivia's work is careful and well sourced, and most of it should go live. But these are clean-up docs. They do not touch the reason AI calls dropped: ChatGPT answers from memory and does not know DonnaPro ([organic and AI calls report]({REPORT})).

The two connect in one place: **consistency**. ChatGPT and Google build their picture of a company from facts that repeat in the same words across many pages. Today the site gives three acceptance rates, three onboarding times and five UK in-house costs. Cleaning that up is the on-site half of being remembered. The off-site half is to use the same fact set on LinkedIn, Crunchbase, Wikidata, review profiles and in PR.

**The rules I applied to every row**
1. **One fact set.** Every DonnaPro fact and market figure is said the same way on every page (table below).
2. **Facts repeat, stories do not.** A figure like "91% stay after the trial" should appear everywhere. A founder's story appears on one page only; a story told twice looks templated.
3. **Name DonnaPro in every fact sentence.** AI answers lift single sentences. "91% of our clients" loses the brand when lifted; "91% of DonnaPro clients" keeps it.
4. **No call counts.** We never publish how many sales calls we take: not the 13-call sample, not the total. Patterns only ("on my sales calls", "founders often tell me").
5. **First-person lines need their author.** About 80 claims were drafted by AI in Filip's or Dulguun's voice. Each one is approved by that person before it goes live. Olivia already caught one false line, so this is a real risk.
6. **Real prices stay.** No placeholders: buyers and AI answers look for the price. One price set, matching /pricing/.
7. **No hours and no clients per assistant on DonnaPro.** Time clients get back (60+ hours a month) is fine; an hour package or "2-3 executives" is not.
8. **Market figures are sourced and dated**, and the sum is shown. One UK cost basis, one exchange rate, one recruiter fee range.
9. **Noindex pages.** Index the buyer-facing ones (first-time user, multiple ventures, layoffs, 60 hours); master the art stays noindex; keep the recruitment ones noindex (deep work, career growth, freelance EAs).
10. **Do not change URLs** of pages that rank, even where a word like "outsource" is off-brand.

## How to read this doc
This is a copy of Olivia's doc with my column added. Olivia's original is untouched: [{{olivia_title}}]({{olivia_url}}).
- **Current**: the text on the live page today. I checked every quote against the site source on 8 Dec 2026; all are still live.
- **Olivia**: her proposed text, with her flag after "Olivia's note".
- **Suggested**: my version. "Same as Olivia" means I agree as written.
- **Why**: the reason, in one or two lines.
'''

FACTS = f'''## The one fact set
Every row below applies to the whole site, not only the pages in this doc. The last column lists the files in the site source (articles, country pages, FAQ, SEO titles) that still carry a version to retire, found by search on 8 Dec. Some hits may be in a context that is fine; check each one when applying the fix.

### DonnaPro facts
{fact_table(FACTS_DONNAPRO)}

### Market figures
{fact_table(FACTS_MARKET)}
'''

HEAD = '| Section | Current | Olivia | Suggested | Why |\n|---|---|---|---|---|'


def row(sec, cur, oli, sug, why):
    return f'| {clean(sec)} | {clean(cur)} | {clean(oli)} | {clean(sug)} | {clean(why)} |'


def same(s):
    return s.startswith('Same as Olivia')


def art_head(a, extra=''):
    lab = a['author'] and f"Author: {clean(a['author'])}" or clean(a['label'])
    return f"### {clean(a['title'])}\n[{a['url']}]({a['url']}) · {lab}{extra}\n"


# ---------------------------------------------------------------- doc A: claims
def build_claims():
    arts = parsed['expertise']
    md = [FRONT.format(title='DonnaPro - Expertise Claims (2026 refresh) - Review', date='3 Dec'),
          BIG_PICTURE.replace('{olivia_title}', 'DonnaPro - Expertise Claims (2026 refresh)').replace('{olivia_url}', OLIVIA_A), FACTS]
    stats = {'same': 0, 'changed': 0, 'removed': 0}
    section = None
    for a in arts:
        if not a['url']:
            continue
        if a['section'] != section:
            section = a['section']
            md.append(f'## {section}')
        s = slug(a['url'])
        md.append(art_head(a))
        mine = {i: (sug, why) for i, sug, why in CLAIMS.get(s, [])}
        if a['rows']:
            md.append(HEAD)
            for i, r in enumerate(a['rows']):
                if i not in mine:
                    problems.append(f'claims: no suggestion for {s} row {i}')
                    sug, why = '?', '?'
                else:
                    sug, why = mine[i]
                cur = r[1]
                m = re.search(r'New sentence after: (.+)$', clean(cur))
                cur = f'Nothing yet. Goes after: {m.group(1)}' if m else cur
                oli = r[2] + (f'>>Olivia\'s note: {r[4]}' if len(r) > 5 and r[4].strip() else '')
                md.append(row(r[0], cur, oli, sug, why))
                stats['removed' if sug.startswith('No claim') else 'same' if same(why) else 'changed'] += 1
            md.append('')
        else:
            note = ' '.join(a['notes'])
            md.append(f'**Olivia:** {clean(note)}\n')
            md.append(f"**Suggested:** {clean(CLAIM_NOTES.get(s, 'Same as Olivia: no claim.'))}\n")
    md.insert(2, f'''## What changed from Olivia's version
Of Olivia's 80 claims, I keep **{stats['same']}** with at most a small edit (usually naming DonnaPro in the sentence), rewrite **{stats['changed']}** and drop **{stats['removed']}**. The rewrites do four things: remove counts from the 13-call sample, stop stories appearing on two pages, name DonnaPro in the fact sentence, and replace the "Joshua" pseudonym, because Joshua Stalets is a real client with a named testimonial on our site.
''')
    md.append(ORDER)
    return '\n'.join(md)


# ---------------------------------------------------------------- doc B: refresh
def is_price(r):
    t = ' '.join(r)
    return 'donnapro price' in t.lower() or 'real donnapro price' in t.lower()


def build_refresh():
    arts = parsed['refresh2027']
    md = [FRONT.format(title='DonnaPro - 2027 Updates (content refresh) - Review', date='4 Dec'),
          BIG_PICTURE.replace('{olivia_title}', 'DonnaPro - 2027 Updates (content refresh)').replace('{olivia_url}', OLIVIA_B), FACTS]
    stats = {'same': 0, 'changed': 0}
    section = None
    used = set()
    for a in arts:
        if not a['url']:
            continue
        if a['section'] != section:
            section = a['section']
            md.append(f'## {section}')
        s = slug(a['url'])
        md.append(art_head(a))
        ovs = REFRESH.get(s, [])
        rows_out = []
        for i, r in enumerate(a['rows']):
            sec, cur, oli, src, flag = (r + [''] * 6)[:5]
            hit = None
            for k, sug, why in ovs:
                if k in clean(sec) or k in clean(cur):
                    cands = [j for j, rr in enumerate(a['rows']) if k in clean(rr[0]) or k in clean(rr[1])]
                    if len(cands) > 1:
                        cands = [j for j, rr in enumerate(a['rows']) if k in clean(rr[0])] or cands
                    if len(cands) != 1:
                        problems.append(f'refresh: ambiguous key "{k}" on {s}: {len(cands)}')
                    if cands and cands[0] == i:
                        hit = (sug, why); used.add((s, k))
            if hit is None:
                if is_price(r):
                    hit = PRICE_KEEP
                elif sec.startswith('Page dates') or 'Updated date' in sec:
                    hit = ('Same as Olivia: set the real Updated date on the day the edits go live.', 'Agree.')
                else:
                    if oli.startswith('No change') and flag.strip() and not flag.strip().startswith(('Optional', 'Minor', 'None')):
                        problems.append(f'refresh: undecided {s} :: {sec[:50]} :: {flag[:80]}')
                    hit = ('Same as Olivia.', 'Agree.')
            sug, why = hit
            stats['same' if same(sug) else 'changed'] += 1
            oli_cell = oli + (f'>>Olivia\'s note: {flag}' if flag.strip() else '')
            rows_out.append(row(sec, cur, oli_cell, sug, why))
        for sec, cur, sug, why in EXTRA.get(s, []):
            rows_out.append(row(sec, cur, 'Not in Olivia\'s doc', sug, why)); stats['changed'] += 1
        if rows_out:
            if a['notes']:
                md.append(f"**Olivia:** {clean(' '.join(a['notes']))}\n")
            md.append(HEAD); md.extend(rows_out); md.append('')
            if s in REFRESH_NOTES:
                md.append(f'**Also:** {clean(REFRESH_NOTES[s])}\n')
        else:
            md.append(f"**Olivia:** {clean(' '.join(a['notes']))}\n")
            md.append(f"**Suggested:** {clean(REFRESH_NOTES.get(s, 'Same as Olivia.'))}\n")
    for s, ovs in REFRESH.items():
        for k, *_ in ovs:
            if (s, k) not in used:
                problems.append(f'refresh: unused key "{k}" on {s}')
    md.insert(2, f'''## What changed from Olivia's version
Of {stats['same'] + stats['changed']} rows, I agree with **{stats['same']}** as written and change **{stats['changed']}** (including {sum(len(v) for v in EXTRA.values())} rows Olivia's doc did not cover). Almost every change comes from five decisions:
1. **One UK in-house cost.** £80,000 salary (top of Robert Walters 2027) + NI + pension = about £92,600 a year (about £7,700 a month); about £108,000 to £114,000 in the first year. It replaces five monthly and four yearly figures.
2. **Real prices stay** (€2,700 / £2,350 / €6,500 / £5,660); no placeholders.
3. **One figure per fact**: top 1%, 9 days, two weeks of training, 91% after the trial, Asana 58% (2023), recruiter fee 15 to 20%, one exchange rate.
4. **No hours and no clients per assistant on DonnaPro**, including the comparison tables.
5. **No unsourced numbers**: the 60 to 70% industry average, 42 days, 30% bad-hire cost, Boldly's 3% and similar go unless a source is found.
''')
    md.append(DECISIONS)
    md.append(ORDER)
    return '\n'.join(md)


DECISIONS = '''## Olivia's five decisions: my answers
| # | Decision | My answer | Why |
|---|---|---|---|
| 1 | One UK in-house cost basis | £80,000 (top of Robert Walters 2027) + NI 15% above £5,000 + 3% pension = about £92,600 a year (about £7,700 a month); first year about £108,000 to £114,000. | Sourced, the sum is shown, and DonnaPro full-time (£67,920) is still 27% cheaper, and 37 to 40% cheaper in year one. |
| 2 | One in-house "true annual cost" range | About £42,000 to £114,000 in the first year, on every page. | Olivia's rebuild, with the recruiter fee at 15 to 20% like every other page. |
| 3 | One exchange rate and date | Only where a page converts a figure: ECB, 3 Dec 2026 (£1 = €1.20, $1 = £0.77, €1 = $1.08), named in the caption. DonnaPro prices are set per currency, and salaries stay in their source's currency. | Our fees do not move with exchange rates (Zoran, 9 Dec). |
| 4 | Real DonnaPro prices | Keep them. Fix the two that do not match (£25,200, "around £2,500"). The "€3,000 to €4,000" retainer is a market figure and stays. | Price is what buyers and AI answers look for. |
| 5 | One Asana figure | 58%, Anatomy of Work Index 2023. | The newest of the two, and most pages already cite 2023. |
'''

ORDER = '''## Order of work
1. **Today, no decision needed:** the leftover AI caption on the career growth blog; NI "13.8%" and "April 2026"; Clockwise; Boldly, Athena and Prialto terms; the wrong sums (€9,500, €125,000); "60 hrs (dedicated)" in our own comparison row.
2. **Once Zoran approves the fact set:** apply it site-wide in one pass, including pages outside these docs (country pages, FAQ page, VEA page). The "Still live" column lists them.
3. **Titles to 2027** on the pages marked "Year matters", with the real Updated date. Titles live in the Rank Math data (src/data/seo/rank-math.json) as well as the article files, and the Related Guides cards repeat old titles.
4. **Claims last:** after each author approves their first-person lines. Start with the money pages (cost guides and comparisons).
5. **Noindex:** index the buyer pages after their fixes; keep the recruitment pages noindex.

## Still open, for Filip
- The 20 to 30 year AI forecast in his name.
- The length of the selection process (30 days or about six weeks). Until then, no duration on any page.
- The ten-day holiday story: if it is Joshua Stalets, ask him to be named.
'''

os.makedirs(OUT, exist_ok=True)
for name, fn in (('claims-review.md', build_claims), ('refresh-2027-review.md', build_refresh)):
    open(os.path.join(OUT, name), 'w', encoding='utf8').write(fn())
print('\n'.join(problems) or 'no problems')
