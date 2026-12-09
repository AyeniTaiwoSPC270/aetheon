import re,sys
t=open(sys.argv[1],encoding='utf-8').read()
body=t.split('---',1)[-1]
for m in re.finditer(r"\b(wasn't|isn't|not) (just |only |exactly )?\w+[^.]{0,40}\.\s+(It|That|He|She) (was|is)\b",body,re.I|re.M):
    print(repr(body[max(0,m.start()-40):m.end()+50]))
