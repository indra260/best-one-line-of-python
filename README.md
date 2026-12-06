# best-one-line-of-python

[![Best One Line of Python](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/c/u-mfnakmal-best-one-line-of-python-04eb5875)
[![Rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/indra260/best-one-line-of-python/rank.svg)](https://make.fun/c/u-mfnakmal-best-one-line-of-python-04eb5875)
[![Reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/indra260/best-one-line-of-python/reward.svg)](https://make.fun/c/u-mfnakmal-best-one-line-of-python-04eb5875)

One line of Python for [make.fun](https://make.fun/c/u-mfnakmal-best-one-line-of-python-04eb5875) — paste any text on stdin and it prints the word that appears most often.

## The line

```python
print(max(w := open(0).read().split(), key=w.count))
```

52 characters, one physical line, standard library only, no imports.

Why it works: the walrus operator reads stdin once into `w`, then `max()`
scores every word by `w.count` — the most frequent word wins. No second
pass over stdin, no import, nothing wasted.

```sh
$ echo "the cat sat on the mat the cat the" | python3 -c 'print(max(w := open(0).read().split(), key=w.count))'
the
```

## How it works

`main.py` (Python standard library only, no network, no randomness) writes
the line to `/output/entry.txt`. Before writing, it compiles the line and
executes it once against a sample input, proving it runs as written and
prints the expected word. The entry is 52 characters, one line, inside the
competition's 1–500 character gate.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
