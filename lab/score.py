"""Two runs of the same tool, compared as decisions and not as percentages. Standard library only.

Counts from my bank-matching tool: right and answered. Run: python score.py
"""
from math import sqrt

RUNS = {"191 of 417 accounts visible": (34, 41), "all 417 visible": (38, 61), "final run": (32, 43)}


def wilson(k, n, z=1.96):
    """95% interval for a proportion; behaves at small n, where k/n plus or minus 2 s.e. does not."""
    p, d = k / n, 1 + z * z / n
    mid, half = (p + z * z / (2 * n)) / d, z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return mid - half, mid + half


for name, (k, n) in RUNS.items():
    lo, hi = wilson(k, n)
    print(f"{name:28} {k}/{n} = {k / n:5.1%}   95% interval {lo:.1%} to {hi:.1%}")

(k1, n1), (k2, n2) = list(RUNS.values())[:2]
more_right, more_wrong, fewer_questions = k2 - k1, (n2 - k2) - (n1 - k1), n2 - n1
print(f"\nfull list: {more_right} more right, {more_wrong} more wrong, {fewer_questions} fewer questions to a person")
print(f"it pays only if a mistake costs less than {fewer_questions / more_wrong:.2f} questions")
