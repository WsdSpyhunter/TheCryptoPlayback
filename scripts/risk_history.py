"""
risk_history.py - one Risk Radar score per day, kept for good.

data/indicator_history.json is a capped rolling log, so older days drop off
it. This keeps each day's last reading in data/risk_history.json and renders
the "what's driving it" section of risk-radar.html.
"""
import json
import os
from datetime import datetime, timedelta, timezone

try:
    from zoneinfo import ZoneInfo
    CENTRAL = ZoneInfo("America/Chicago")
except ImportError:
    CENTRAL = timezone(timedelta(hours=-6))

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
STORE_FILE = os.path.join(ROOT, "data", "risk_history.json")


def points(fng_value, avg_move):
    """(sentiment points, price-swing points) - the Risk Radar formula."""
    mood = 2 if fng_value >= 80 or fng_value <= 20 else (1 if fng_value >= 70 or fng_value <= 30 else 0)
    swing = 2 if avg_move >= 8 else (1 if avg_move >= 4 else 0)
    return mood, swing


def level(score):
    return "Elevated" if score >= 4 else ("Moderate" if score >= 2 else "Low")


def daily(history):
    """{date: reading} from the stored days plus the rolling log, latest wins."""
    try:
        with open(STORE_FILE) as f:
            days = json.load(f)
    except (OSError, json.JSONDecodeError):
        days = {}
    for snap in history:
        try:
            when = datetime.fromisoformat(snap["updated_at"]).astimezone(CENTRAL)
            prices = snap["prices"]
            days[when.date().isoformat()] = {
                "fng": snap["fng"]["value"],
                "avg_move": round(sum(abs(c["change_24h"]) for c in prices) / len(prices), 2),
            }
        except (KeyError, ValueError, ZeroDivisionError):
            continue
    return dict(sorted(days.items()))


def save(history):
    days = daily(history)
    with open(STORE_FILE, "w") as f:
        json.dump(days, f, indent=1)


def _day(iso):
    d = datetime.strptime(iso, "%Y-%m-%d")
    month = "Sept" if d.month == 9 else d.strftime("%b")
    return f"{month if d.month == 5 else month + '.'} {d.day}"


def _score(reading):
    return sum(points(reading["fng"], reading["avg_move"]))


def context_line(fng_value, avg_move):
    mood, swing = points(fng_value, avg_move)
    return (f"{mood + swing} of 4 risk points: sentiment adds {mood}, "
            f"price swings add {swing}.")


def _what_would_change(fng_value, avg_move):
    mood, swing = points(fng_value, avg_move)
    score = mood + swing
    if score >= 4:
        return "It drops to Moderate if either sentiment or price swings cool off."
    if score >= 2:
        parts = []
        if mood == 2 and swing == 0:
            side = "rise above 20" if fng_value <= 20 else "fall below 80"
            parts.append(f"It drops to Low if Fear &amp; Greed can {side} while swings stay under 4%.")
            parts.append("It rises to Elevated if the average move reaches 8%.")
        else:
            parts.append("It drops to Low at 1 point or fewer, and rises to Elevated at 4.")
        return " ".join(parts)
    return "It rises to Moderate at 2 points: an extreme sentiment reading, bigger price swings, or some of each."


def section_html(history, fng_value, avg_move):
    days = daily(history)
    if not days:
        return ""
    dates = list(days)
    today = datetime.strptime(dates[-1], "%Y-%m-%d").date()
    now = {"fng": fng_value, "avg_move": avg_move}
    week_key = (today - timedelta(days=7)).isoformat()
    then = days.get(week_key)

    def cells(reading):
        if reading is None:
            return ("&ndash;",) * 3
        mood, swing = points(reading["fng"], reading["avg_move"])
        return (f"{reading['fng']} ({mood}&nbsp;pts)", f"{reading['avg_move']:.1f}% ({swing}&nbsp;pts)",
                f"{mood + swing}, {level(mood + swing)}")

    a, b = cells(now), cells(then)
    rows = "".join(f'<tr><th scope="row">{label}</th><td>{a[i]}</td><td>{b[i]}</td></tr>'
                   for i, label in enumerate(("Fear &amp; Greed", "Average 24h move", "Total score")))

    recent = [k for k in dates if (today - datetime.strptime(k, "%Y-%m-%d").date()).days < 30]
    counts = {name: sum(1 for k in recent if level(_score(days[k])) == name)
              for name in ("Low", "Moderate", "Elevated")}
    summary = (f"<p>Over the last {len(recent)} days on record, Risk Radar ended the day Low on "
               f"{counts['Low'] or 'none'}, Moderate on {counts['Moderate'] or 'none'} and Elevated on {counts['Elevated'] or 'none'}.")
    high = [k for k in dates[:-1] if level(_score(days[k])) == "Elevated"]
    if high and level(_score(now)) != "Elevated":
        summary += f" The last Elevated day was {_day(high[-1])}."
    summary += "</p>"

    return ('<section class="v2-ind-card v2-ind-study" aria-labelledby="driver-h">'
            '<h2 id="driver-h">What is driving it</h2>'
            f"<p>{_what_would_change(fng_value, avg_move)}</p>"
            '<div class="v2-ind-tablewrap"><table class="v2-ind-table"><caption>Today against a week ago</caption>'
            '<thead><tr><td></td><th scope="col">Today</th><th scope="col">A week ago</th></tr></thead>'
            f"<tbody>{rows}</tbody></table></div>{summary}"
            f'<p class="v2-ind-note">Daily records start {_day(dates[0])}, {dates[0][:4]}, with some gaps. '
            "A description of current conditions, not a forecast.</p></section>")
