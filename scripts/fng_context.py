"""One plain sentence putting today's Fear & Greed reading in context, computed from the full
daily history Alternative.me publishes (February 2018 onward)."""
from datetime import datetime, timezone

import requests

HISTORY_URL = "https://api.alternative.me/fng/?limit=0"


def _ordinal(n):
    if 10 <= n % 100 <= 20:
        return f"{n}th"
    return f"{n}{ {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th') }"


def _runs(days, test):
    """Runs of consecutive calendar days whose value passes `test`."""
    runs, cur = [], []
    for day, value in days:
        if test(value):
            if cur and (day - cur[-1]).days != 1:
                runs.append(cur)
                cur = []
            cur.append(day)
        elif cur:
            runs.append(cur)
            cur = []
    if cur:
        runs.append(cur)
    return runs


def sentence(days):
    """days: [(date, value)] oldest first. Returns '' when there is nothing to say."""
    if not days:
        return ""
    today, value = days[-1]
    for name, test in (("Extreme Fear", lambda v: v <= 24), ("Extreme Greed", lambda v: v >= 75)):
        runs = _runs(days, test)
        if test(value):
            length = len(runs[-1])
            if length == 1:
                return f"First day back in {name}."
            rank = 1 + sum(len(r) > length for r in runs[:-1])
            place = "the longest run" if rank == 1 else f"the {_ordinal(rank)}-longest run"
            return f"{name} for {length} straight days, {place} since 2018." if rank <= 10 else f"{name} for {length} straight days."
    fear = _runs(days, lambda v: v <= 24)
    if not fear:
        return ""
    last = fear[-1][-1]
    return f"Last Extreme Fear reading: {last:%b} {last.day}, {last.year}."


def get_context():
    """Never raises: a missing sentence must not stop the 15-minute refresh."""
    try:
        data = requests.get(HISTORY_URL, timeout=20).json()["data"]
        days = sorted((datetime.fromtimestamp(int(r["timestamp"]), timezone.utc).date(), int(r["value"])) for r in data)
        return sentence(days)
    except Exception as exc:    # noqa: BLE001
        print(f"fear & greed context skipped: {exc}")
        return ""
