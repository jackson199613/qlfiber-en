"""python3 apply_batch.py N  -> reads batches/bN.txt lines 'index|English', writes zh_en_bN.json keyed by the Chinese segment."""
import json, sys, os
B = os.path.dirname(os.path.abspath(__file__))
seg = json.load(open(f'{B}/segments.json', encoding='utf8'))
n = sys.argv[1]
out = {}
for line in open(f'{B}/batches/b{n}.txt', encoding='utf8'):
    line = line.rstrip('\n')
    if not line.strip() or line.startswith('#'): continue
    i, en = line.split('|', 1)
    out[seg[int(i)]['zh']] = en
json.dump(out, open(f'{B}/zh_en_b{n}.json', 'w', encoding='utf8'), ensure_ascii=False, indent=0)
print(len(out), 'entries')
