import re,sys,glob
for p in sorted(glob.glob('chapters/chapter-*.md')):
    t=open(p,encoding='utf-8').read()
    body=t.split('---',1)[-1]
    body=re.sub(r'\*End of Chapter \d+\*','',body)
    n=len(body.split())
    print(p.split('-')[-1][:2], n, '' if n>=2000 else '  <-- SHORT')
