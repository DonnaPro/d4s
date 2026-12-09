import sys, os, re, glob, json
sys.path.insert(0, 'E:/DonnaProSEO/docs/research/olivia-review')
from review_data import FACTS_DONNAPRO, FACTS_MARKET
ASTRO = 'E:/DonnaProAstro/src'
files = [f.replace(os.sep, '/') for f in glob.glob(ASTRO + '/**/*', recursive=True)
         if os.path.isfile(f) and f.endswith(('.mdx', '.md', '.ts', '.astro', '.json'))
         and 'firecrawl-' not in f and 'node_modules' not in f]
out = []
for fact, say, retire, rx in FACTS_DONNAPRO + FACTS_MARKET:
    if not rx:
        continue
    n = 0
    fl = set()
    for f in files:
        t = open(f, encoding='utf8', errors='ignore').read()
        for m in re.finditer(rx, t, flags=re.I):
            n += 1
            fl.add(f)
            ln = t.count('\n', 0, m.start()) + 1
            out.append(dict(fact=fact, file=f[len(ASTRO) + 1:], line=ln, match=m.group(0),
                            ctx=t[max(0, m.start() - 100):m.end() + 100].replace('\n', ' ')))
    print(f'{fact:32s} {n:4d} hits {len(fl):3d} files')
json.dump(out, open(sys.argv[1], 'w', encoding='utf8'), ensure_ascii=False, indent=0)
