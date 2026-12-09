for n in "$@"; do f=chapters/chapter-$n.md; python aethon_lint.py $f | tail -2; python habits.py $f | tail -1; python wc.py | grep "^$n "; done
