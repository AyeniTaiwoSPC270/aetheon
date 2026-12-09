import sys
# usage: python tools_rep.py chapterfile editsfile ; edits: old\n===\nnew\n@@@\n...
p=sys.argv[1]; t=open(p,encoding='utf-8').read()
for blk in open(sys.argv[2],encoding='utf-8').read().split('\n@@@\n'):
    if not blk.strip(): continue
    a,b=blk.split('\n===\n'); a=a.strip('\n'); b=b.strip('\n')
    if t.count(a)!=1: print('FAIL(%d):'%t.count(a),a[:70]); continue
    t=t.replace(a,b)
open(p,'w',encoding='utf-8').write(t)
