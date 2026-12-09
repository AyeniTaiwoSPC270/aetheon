import re,sys,glob
PAT={
 'quite':(r'\bquite\b',1),
 'as_a_man':(r'\bas (a man|one|a person|someone|a woman|a boy|a girl|people|men|a child|a father|a mother|a clerk|a priest|a gardener|a surgeon|a jeweller)\b',1),
 'like_a':(r'\blike (a|an|the)\b',3),
 'a_great':(r'\ba great\b',2),
 'long_moment':(r'\b(for a long (time|moment|while)|a long moment|a long, long|for a long)\b',1),
 'not_x_was_y':(r"\b(wasn't|isn't|not) (just |only |exactly )?\w+[^.]{0,40}\.\s+(It|That|He|She) (was|is)\b",1),
}
def chain(body):
    sents=re.split(r'(?<=[.!?])\s+',body)
    n=0;run=0
    for s in sents:
        if re.match(r'(\*|")?It (was|is)\b',s.strip()): 
            run+=1
            if run==3: n+=1
        else: run=0
    return n
def ana(p):
    t=open(p,encoding='utf-8').read()
    body=t.split('---',1)[-1]
    out={}
    for k,(rx,cap) in PAT.items():
        out[k]=(len(re.findall(rx,body,re.I|re.M)),cap)
    out['it_was_chain']=(chain(body),0)
    out['a_an']=(len(re.findall(r'\b[aA] (?=[aeiouAEIOU])(?!one\b|once\b|uni|use|usu|eu|ubi|ewe)',body))+len(re.findall(r'\b[aA] (honest|hour|heir)\b',body)),0)
    return out
tot={}
paths=sys.argv[1:] or sorted(glob.glob('chapters/chapter-*.md'))
bad=0
for p in paths:
    o=ana(p); issues=[f"{k}:{v}/{c}" for k,(v,c) in o.items() if v>c]
    for k,(v,c) in o.items(): tot[k]=tot.get(k,0)+v
    n=p.split('-')[-1][:2]
    if issues: bad+=1; print(n,' '.join(issues))
print('TOTALS',tot,'chapters over caps:',bad)
