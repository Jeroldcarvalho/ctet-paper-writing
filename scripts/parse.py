import re, json, sys
L = open('set1.txt').read().split('\n')
dev = re.compile(r'[ऀ-ॿ]')
def section(a,b, english=True):
    lines=[l for l in L[a-1:b] if not re.match(r'\s*ACF-26-II/O',l)]
    txt='\n'.join(lines)
    parts=re.split(r'\n\s*(\d{1,3})\.\s+', '\n'+txt)
    pre=parts[0]; out=[]
    for i in range(1,len(parts),2):
        n=int(parts[i]); body=parts[i+1]
        if english:
            keep=[]
            for l in body.split('\n'):
                if dev.search(l): break
                keep.append(l)
            body='\n'.join(keep)
        out.append((n,body))
    return pre,out
def split_opts(body):
    flat=re.sub(r'\s+',' ',body).strip()
    m=re.search(r'^(.*?)\(1\)\s*(.*?)\s*\(2\)\s*(.*?)\s*\(3\)\s*(.*?)\s*\(4\)\s*(.*)$',flat)
    if not m: return flat,None
    return m.group(1).strip(), [m.group(k).strip() for k in range(2,6)]
res={}
for name,(a,b,en) in {'P1':(78,448,True),'P2':(452,1120,True),'EN':(1887,2057,False),'HI':(2391,2533,False)}.items():
    pre,qs=section(a,b,en)
    res[name]={'pre':pre,'qs':[]}
    for n,body in qs:
        stem,opts=split_opts(body)
        res[name]['qs'].append({'n':n,'stem':stem,'opts':opts,'raw':body})
json.dump(res,open('parsed.json','w'),ensure_ascii=False,indent=1)
for k,v in res.items():
    ns=[q['n'] for q in v['qs']]; bad=[q['n'] for q in v['qs'] if not q['opts']]
    print(k,len(ns),ns[0],ns[-1],'no-opts:',bad)
