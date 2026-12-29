"""Twenty sends at once, a limit of five. Standard library only. Run: python limit.py"""
import sqlite3
import tempfile
import threading
import time
from pathlib import Path

LIMIT, CALLS = 5, 20


def check_then_act(db):
    used = db.execute("SELECT used FROM quota").fetchone()[0]
    time.sleep(0.005)                       # the model, the network, anything
    if used >= LIMIT:
        return False
    db.execute("UPDATE quota SET used = used + 1")
    return True


def one_statement(db):
    time.sleep(0.005)
    return db.execute("UPDATE quota SET used = used + 1 WHERE used < ?", (LIMIT,)).rowcount == 1


def trial(reserve):
    with tempfile.TemporaryDirectory() as d:
        path, allowed, gate = Path(d) / "q.db", [], threading.Barrier(CALLS)
        with sqlite3.connect(path) as db:
            db.execute("CREATE TABLE quota (used INTEGER)")
            db.execute("INSERT INTO quota VALUES (0)")

        def call():
            db = sqlite3.connect(path, timeout=30, isolation_level=None)
            gate.wait()
            allowed.append(reserve(db))
            db.close()

        threads = [threading.Thread(target=call) for _ in range(CALLS)]
        [t.start() for t in threads], [t.join() for t in threads]
        return sum(allowed)


for f in (check_then_act, one_statement):
    runs = [trial(f) for _ in range(30)]
    print(f"{f.__name__:15} allowed {min(runs)} to {max(runs)} of {CALLS} (30 trials, limit {LIMIT})")
