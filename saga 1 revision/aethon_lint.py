#!/usr/bin/env python3
"""Aethon prose lint. Usage: python3 aethon_lint.py chapter.md [more.md]
Counts rationed tics and hard errors per chapter against the caps in SAGA1_REVISION_PLAN.md."""
import re,sys
CAPS={ # pattern: (regex, max per chapter, label)
 'specific':(r'\bspecific(ally)?\b',1,'"specific"'),
 'particular':(r'\bparticular(ly)?\b',1,'"particular"'),
 'filed':(r'\b(filed|filing|files it|the drawer)\b',1,'filed / the drawer'),
 'notxbuty':(r"\b(wasn't|isn't|not) (just |only |exactly )?\w+[^.]{0,40}\.\s+(It|That|He|She) (was|is)\b",2,'"It wasn\'t X. It was Y."'),
 'differentthings':(r'(different things|not the same (thing|word)|different request)',0,'"X and Y are different things"'),
 'theway':(r'\bthe way (a|an|you|someone|people|he|she)\b',3,'"the way X does" simile'),
 'face':(r'\b(doing|got|have) the (\w+ )?face\b',0,'"the face" gag'),
 'square':(r'\bsquar(e|ed|ing) (the )?(corners|a page|his page|nothing)',1,'page-squaring'),
 'eleven':(r'\beleven\b',1,'"eleven" (reserve for the threshold)'),
 'count':(r'\b(I|he) counted\b|\bYou counted\b',1,'counting beat'),
 'didnotthink':(r'\b(He|She) (did not|didn\'t) think about\b',1,'"He did not think about"'),
}
HARD={
 'chapref':(r'\b(Chapter|Ch\.) ?\d+',  'chapter number inside prose'),
 'realmonth':(r'\b(January|February|March|April|May|June|July|August|September|October|November|December)\b','real-world month'),
 'twoyears':(r'\btwo (years|terms)\b','"two years/terms" (Saga 1 is ONE year)'),
 'present':(r'^(He|She|Aldric) (is|has|thinks|walks|picks|starts|tries|does not) ','possible present-tense narration'),
}
BANNED_LINES=["so I can be offended properly","It's a low bar and I clear it constantly","I contain multitudes",
 "least true word in his vocabulary","finding its way under a door","That's a you problem"]
def lint(path):
    t=open(path,encoding='utf-8').read()
    chs=re.split(r'(?m)^(?=(?:# )?Chapter \d+:)',t)
    for c in chs:
        m=re.match(r'(?:# )?Chapter (\d+):\s*(.*)',c)
        if not m: continue
        body=c.split('---',1)[-1]
        body=re.sub(r'\*End of Chapter \d+\*|\*End of Arc[^*]*\*','',body)
        words=len(re.sub(r'[#*—\-]',' ',body).split())
        issues=[]
        for k,(rx,cap,label) in CAPS.items():
            n=len(re.findall(rx,body,re.I|re.M))
            if n>cap: issues.append(f'{label}: {n} (cap {cap})')
        for k,(rx,label) in HARD.items():
            n=len(re.findall(rx,body,re.M))
            if n: issues.append(f'HARD {label}: {n}')
        for b in BANNED_LINES:
            if b in body: issues.append(f'HARD recycled line: "{b}"')
        status='PASS' if not issues else 'FAIL'
        print(f'Ch {m.group(1):>2} {m.group(2)[:34]:<34} {words:>5}w {status}')
        for i in issues: print('      -',i)
if __name__=='__main__':
    for p in sys.argv[1:]: lint(p)
