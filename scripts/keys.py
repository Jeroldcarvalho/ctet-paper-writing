import re, json
def parse(path, set_, subj):
    L=open(path).read().split('\n'); out={}; on=False
    for l in L:
        if l.startswith('Set :-'):
            on = bool(re.match(rf'Set :- {set_} PAPER-II.*{re.escape(subj)}', l)); continue
        if on:
            for q,a in re.findall(r'(\d+)\s+([1-4A-FZ])\s*(?=\|)', l): out[int(q)]=a
    return out
D='pp/14dbe0dd-CTET-answer-Key-Paper-II-14-Dec-2024-1.txt'; F='pp/f6113bca-Paper-2_07Feb2026.txt'
k={'F_math':parse(D,'F','(MATH)'),'F_eng':parse(D,'F','01-ENGLISH'),'F_hin':parse(D,'F','02-HINDI'),
   'Y_math':parse(F,'Y','Math & Science'),'Y_eng':parse(F,'Y','01-English'),'Y_hin':parse(F,'Y','02-Hindi')}
for n,v in k.items(): print(n,len(v),min(v),max(v),[f'{q}:{a}' for q,a in v.items() if not a.isdigit()])
json.dump(k,open('keys.json','w'))
