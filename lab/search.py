"""Hybrid search on SciFact (5,183 abstracts, 300 test claims), and agreement as a sign to trust it.

BM25 from scratch, a small embedding model, and reciprocal rank fusion. Data: BEIR's scifact.zip,
unpacked beside this file. Run: python search.py (needs numpy and fastembed)
"""
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

DATA = Path(sys.argv[1] if len(sys.argv) > 1 else "scifact")
MODEL, K1, B, RRF_K = "BAAI/bge-small-en-v1.5", 0.9, 0.4, 60
rows = lambda name: [json.loads(line) for line in open(DATA / name, encoding="utf-8")]
docs = {d["_id"]: f"{d['title']} {d['text']}" for d in rows("corpus.jsonl")}
gold = defaultdict(set)
for line in (DATA / "qrels/test.tsv").read_text().splitlines()[1:]:
    q, d, score = line.split("\t")
    if int(score) > 0:
        gold[q].add(d)
claims = {q["_id"]: q["text"] for q in rows("queries.jsonl") if q["_id"] in gold}
ids, qids = list(docs), list(claims)

# BM25
words = lambda text: re.findall(r"[a-z0-9]+", text.lower())
counts = [Counter(words(docs[i])) for i in ids]
length = np.array([sum(c.values()) for c in counts])
norm = K1 * (1 - B + B * length / length.mean())
postings = defaultdict(list)
for n, c in enumerate(counts):
    for w, tf in c.items():
        postings[w].append((n, tf))


def bm25(query):
    s = np.zeros(len(ids))
    for w in set(words(query)) & postings.keys():
        n, tf = np.array(postings[w]).T
        s[n] += np.log(1 + (len(ids) - len(n) + 0.5) / (len(n) + 0.5)) * tf * (K1 + 1) / (tf + norm[n])
    return s


# Embeddings, kept on disk after the first run
cache = Path("vectors.npz")
if not cache.exists():
    from fastembed import TextEmbedding
    model = TextEmbedding(MODEL)
    np.savez(cache, d=np.array(list(model.embed([docs[i][:2000] for i in ids], batch_size=64))),
             q=np.array(list(model.query_embed([claims[q] for q in qids]))))
v = np.load(cache)

order = lambda s: np.argsort(-s, kind="stable")[:100]
sparse = [order(bm25(claims[q])) for q in qids]
dense = [order(v["d"] @ x) for x in v["q"]]


def fuse(*lists):
    s = defaultdict(float)
    for ranked in lists:
        for r, n in enumerate(ranked):
            s[int(n)] += 1 / (RRF_K + r + 1)
    return sorted(s, key=s.get, reverse=True)[:100]


runs = {"BM25": sparse, "embeddings": dense, "fused": [fuse(a, b) for a, b in zip(sparse, dense)]}
hit = lambda q, n: ids[n] in gold[q]


def ndcg(q, ranked, k=10):
    best = sum(1 / np.log2(r + 2) for r in range(min(k, len(gold[q]))))
    return sum(hit(q, n) / np.log2(r + 2) for r, n in enumerate(ranked[:k])) / best


out = {}
for name, run in runs.items():
    out[name] = [float(np.mean([ndcg(q, r) for q, r in zip(qids, run)])),
                 float(np.mean([len({ids[n] for n in r[:10]} & gold[q]) / len(gold[q]) for q, r in zip(qids, run)])),
                 float(np.mean([hit(q, r[0]) for q, r in zip(qids, run)]))]
    print(f"{name:11} nDCG@10 {out[name][0]:.3f}   recall@10 {out[name][1]:.3f}   first hit right {out[name][2]:.1%}")

same = np.array([a[0] == b[0] for a, b in zip(sparse, dense)])
first = np.array([hit(q, r[0]) for q, r in zip(qids, runs["fused"])])
out["agree"] = [int(first[same].sum()), int(same.sum())]
out["differ"] = [int(first[~same].sum()), int((~same).sum())]
print(f"\nboth pick the same first result: {same.mean():.1%} of claims, right {first[same].mean():.1%}")
print(f"they differ:                     {(~same).mean():.1%} of claims, right {first[~same].mean():.1%}")

gap = np.array([np.diff(np.sort(v["d"] @ x)[-2:])[0] for x in v["q"]])
sure = np.argsort(-gap)[:same.sum()]
alone = np.array([hit(q, r[0]) for q, r in zip(qids, dense)])
print(f"widest embedding score gaps:     {len(sure) / len(qids):.1%} of claims, right {alone[sure].mean():.1%}")
json.dump(out, open("search.json", "w"))
