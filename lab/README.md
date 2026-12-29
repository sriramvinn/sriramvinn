# The lab

Four small experiments behind [my profile page](https://github.com/sriramvinn). Each is one file.

| File | Question | Needs |
|---|---|---|
| [`ask.py`](./ask.py) | When is asking a person cheaper than acting, and what does overconfidence cost? | numpy |
| [`score.py`](./score.py) | Two test runs scored 82.9% and 62.3%. Which was the better trade? | nothing |
| [`limit.py`](./limit.py) | Twenty sends at once, a limit of five: how many get through? | nothing |
| [`search.py`](./search.py) | Does fusing word search and embeddings help, and does their agreement tell you when to trust a result? | numpy, fastembed |

```bash
pip install -r requirements.txt
python ask.py
python score.py
python limit.py
curl -LO https://public.ukp.informatik.tu-darmstadt.de/thakur/BEIR/datasets/scifact.zip && unzip scifact.zip
python search.py
```

`search.py` turns 5,183 abstracts into vectors on its first run, which takes several minutes on a laptop. Later runs reuse them.

## What is real and what is simulated

- `ask.py` is a simulation. The tasks and their odds are made up, from a fixed seed.
- `score.py` uses the real counts from a tool I built at Bridge91. No client data is included.
- `limit.py` is a small rebuild of the idea, not the Bridge91 code. It runs real threads against a real SQLite file, with a 5 ms pause standing in for the rest of the work.
- `search.py` uses a public benchmark: [SciFact](https://arxiv.org/abs/2004.14974), as packaged by BEIR, with the [bge-small-en-v1.5](https://arxiv.org/abs/2309.07597) embedding model.

## Output

`python ask.py`

```text
rule: act if p >= 0.90   fitted temperature 2.59 (true value 2.5)
never ask: 1.967 per task   always ask: 1.000
calibrated     acts on 45.1%, wrong  4.4% of those, cost 0.747   cheapest threshold 0.895
overconfident  acts on 75.9%, wrong  9.8% of those, cost 0.986   cheapest threshold 0.995
repaired       acts on 43.1%, wrong  4.2% of those, cost 0.749   cheapest threshold 0.890
```

`python score.py`

```text
191 of 417 accounts visible  34/41 = 82.9%   95% interval 68.7% to 91.5%
all 417 visible              38/61 = 62.3%   95% interval 49.7% to 73.4%
final run                    32/43 = 74.4%   95% interval 59.8% to 85.1%

full list: 4 more right, 16 more wrong, 20 fewer questions to a person
it pays only if a mistake costs less than 1.25 questions
```

`python limit.py`

```text
check_then_act  allowed 20 to 20 of 20 (30 trials, limit 5)
one_statement   allowed 5 to 5 of 20 (30 trials, limit 5)
```

`python search.py`

```text
BM25        nDCG@10 0.659   recall@10 0.776   first hit right 54.3%
embeddings  nDCG@10 0.720   recall@10 0.845   first hit right 60.7%
fused       nDCG@10 0.711   recall@10 0.835   first hit right 60.3%

both pick the same first result: 49.7% of claims, right 89.3%
they differ:                     50.3% of claims, right 31.8%
widest embedding score gaps:     49.7% of claims, right 86.6%
```
