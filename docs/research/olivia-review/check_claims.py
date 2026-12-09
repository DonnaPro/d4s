"""Check that every approved claim from claims-review.md is present in its article (fuzzy: 70% of the
claim's words in order-insensitive bag inside one window of the file)."""
import re, glob, os, json, sys
D = 'E:/DonnaProSEO/docs/research/olivia-review/drafts/claims-review.md'
A = 'E:/DonnaProAstro/src/content/articles/'
slug2file = {}
for f in glob.glob(A + '**/*.mdx', recursive=True):
    m = re.search(r'^publicSlug:\s*(\S+)', open(f, encoding='utf8').read(3000), re.M)
    if m:
        slug2file.setdefault(m.group(1).strip("'\"/"), []).append(f.replace(os.sep, '/'))


def words(s):
    s = s.replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"')
    return re.findall(r"[a-z0-9%€£]+", s.lower())


lines = open(D, encoding='utf8').read().split('\n')
url = None
ok = bad = skip = 0
for i, l in enumerate(lines):
    if l.startswith('### '):
        m = re.search(r'\((https://donnapro\.com[^)]+)\)', lines[i + 1])
        url = m.group(1) if m else None
        title = l[4:]
        continue
    if not (l.startswith('| ') and url) or l.startswith('| Section') or l.startswith('|---'):
        continue
    cells = [c.strip() for c in l.strip().strip('|').split(' | ')]
    if len(cells) < 5:
        continue
    sec, cur, oli, sug, why = cells[:5]
    if sug.startswith('No claim'):
        skip += 1
        continue
    text = sug
    if sug.startswith('Same as Olivia'):
        text = oli.split('⏎Olivia')[0]
    slug = url.rstrip('/').split('/')[-1]
    fs = slug2file.get(slug, [])
    body = ' '.join(open(f, encoding='utf8').read() for f in fs)
    bw = words(body)
    cw = words(text)
    # best window match
    best = 0
    n = len(cw)
    if n and bw:
        need = set(cw)
        for s in range(0, max(1, len(bw) - n + 1)):
            win = bw[s:s + n + 5]
            sc = len(need & set(win)) / len(need)
            if sc > best:
                best = sc
                if best == 1:
                    break
    if best >= 0.7:
        ok += 1
    else:
        bad += 1
        print(f'MISSING {best:.2f} [{slug}] {sec[:40]} :: {text[:110]}')
print(f'ok {ok}  missing {bad}  skipped {skip}')
