#!/usr/bin/env python3
"""Closer Today: the day's sales round, and its page. It reads closer/pipeline.json with the follow-up and win-back
commands' own rules, keeps the day's drafts in closer/today/history.json (the last 8 days), and builds the page.
It never sends and never records a send: each email still goes out on its own yes, and `followup.py record` or
`winback.py record` logs it. The page shows an item as sent once the pipeline has that send, so it cannot drift.

    python3 today.py round [--date YYYY-MM-DD]    who is due today: follow-ups, replies you owe, win-backs, calls
    python3 today.py add ITEMS.json               today's drafts onto the list, numbered
    python3 today.py page [--out FILE]            Closer Today, from the list and the pipeline
"""
from __future__ import annotations

import argparse
import datetime
import importlib.util
import json
import sys
from pathlib import Path
from urllib.parse import quote

sys.dont_write_bytecode = True        # never leave a __pycache__ in the skill's own folder
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import today_page  # noqa: E402  (the one Today page design, beside this file)

D = datetime.date
DAYS_KEPT = 8
TITLE = "Closer Today"
PIPELINE = Path("closer/pipeline.json")
HISTORY = Path("closer/today/history.json")
SENT_TYPES = ("followup", "reply", "winback")


def _load(name: str, rel: str):
    path = HERE.parent / rel
    if not path.exists():
        sys.exit(f"Closer Today needs the {rel.split('/')[0]} command next to it ({rel}).")
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


F = _load("closer_followup", "follow-up/followup.py")
W = _load("closer_winback", "win-back/winback.py")
P = F.P


def load(path: Path, default):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return default


def save(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    tmp.replace(path)


# ── who is due today ─────────────────────────────────────────────────────────────────────────────────────────────────
def round_(data: dict, today: D) -> dict:
    """Today's work, from the follow-up and win-back rules themselves. Nothing here is decided by this file."""
    out = {"date": today.isoformat(), "followups": [], "replies": [], "winbacks": [], "calls": [], "waiting": 0}
    for c in data.get("contacts", []):
        st = F.contact_state(data, c["id"], today)
        base = {"contact_id": c["id"], "name": c["name"], "company": c.get("company") or "", "email": c.get("email")}
        if st["state"] == "due":
            out["followups"].append({**base, "followup": st["followup"], "of": F.MAX_FOLLOWUPS})
        elif st["state"] == "your-turn":
            last_in = [a for a in P.history(data, contact_id=c["id"]) if a.get("direction") == "in"]
            out["replies"].append({**base, "their_words": (last_in[-1].get("text") or "") if last_in else "",
                                   "replied": last_in[-1]["date"][:10] if last_in else ""})
        elif st["state"] == "waiting":
            out["waiting"] += 1
    for w in W.candidates(data, today):
        if w["state"] == "ready":
            deal = P.find(data["deals"], w["deal_id"])
            c = P.find(data["contacts"], deal["contact_id"]) or {}
            out["winbacks"].append({"deal_id": w["deal_id"], "contact_id": deal["contact_id"], "name": c.get("name", ""),
                                    "company": c.get("company") or "", "email": c.get("email"), "why": w["why"]})
    for a in data.get("activities", []):
        when = str(a.get("when") or "")
        if a.get("type") == "meeting" and when[:10] == today.isoformat():
            c = P.find(data["contacts"], a.get("contact_id")) or {}
            out["calls"].append({"contact_id": a.get("contact_id"), "name": c.get("name", ""),
                                 "company": c.get("company") or "", "email": c.get("email"), "when": when,
                                 "subject": a.get("subject") or ""})
    return out


# ── the day's list ───────────────────────────────────────────────────────────────────────────────────────────────────
def _day(history: dict, d: str) -> dict:
    day = next((x for x in history.setdefault("days", []) if x.get("date") == d), None)
    if day is None:
        day = {"date": d, "items": []}
        history["days"].append(day)
    return day


def trim(history: dict) -> dict:
    history["days"] = sorted(history.get("days", []), key=lambda x: x["date"], reverse=True)[:DAYS_KEPT]
    return history


def add(history: dict, items: list, d: str) -> list:
    """Adds today's drafts, numbered after what the day holds. A draft with a [fill: ...] left in it is refused."""
    bad = [i for i, it in enumerate(items, 1) if "[fill:" in (it.get("text") or "") or not (it.get("text") or "").strip()]
    if bad:
        return bad
    day = _day(history, d)
    n = max([i["n"] for i in day["items"]] or [0])
    for it in items:
        n += 1
        day["items"].append({"n": n, "kind": it.get("kind", "followup"), "contact_id": it.get("contact_id", ""),
                             "who": it.get("who", ""), "company": it.get("company", ""), "email": it.get("email") or "",
                             "subject": it.get("subject", ""), "text": it["text"], "their_words": it.get("their_words", ""),
                             "label": it.get("label", "")})
    trim(history)
    return []


def sent(data: dict, item: dict, d: str) -> str:
    """The time it went out, from the pipeline itself, or "" when the pipeline has no such send that day."""
    for a in data.get("activities", []):
        if (a.get("contact_id") == item.get("contact_id") and a.get("direction") == "out"
                and a.get("type") in SENT_TYPES and str(a.get("date", ""))[:10] == d):
            return str(a["date"])
    return ""


def _when(stamp: str) -> str:
    try:
        t = datetime.datetime.fromisoformat(stamp.replace("Z", "+00:00"))
        return f"{t.hour % 12 or 12}:{t:%M} {'AM' if t.hour < 12 else 'PM'}" if "T" in stamp else ""
    except (ValueError, AttributeError):
        return ""


def _long(d: str) -> str:
    x = D.fromisoformat(d)
    return f"{x:%a} {x:%b} {x.day}, {x.year}"


def _mail(item: dict) -> str:
    return f"mailto:{item.get('email') or ''}?subject={quote(item.get('subject') or '')}"


# ── the page ─────────────────────────────────────────────────────────────────────────────────────────────────────────
def page_doc(history: dict, data: dict, today: D, zone: str = "") -> dict:
    d = today.isoformat()
    days = sorted(history.get("days", []), key=lambda x: x["date"], reverse=True)[:DAYS_KEPT]
    items = next((x for x in days if x["date"] == d), {"items": []})["items"]
    to_send = [i for i in items if not sent(data, i, d)]
    done = sorted([(sent(data, i, d), i) for i in items if sent(data, i, d)], key=lambda p: p[0], reverse=True)
    calls = round_(data, today)["calls"]
    kinds = {"followup": "follow-up", "reply": "your reply", "winback": "win-back"}

    def card(i: dict) -> dict:
        return {"day": d, "n": i["n"], "title": i["who"], "tag": i.get("company", ""),
                "meta": [i.get("label") or kinds.get(i["kind"], i["kind"]), i.get("subject") or ""],
                "quote": i.get("their_words", ""), "text": i["text"], "copy": "Copy email",
                "open": {"label": "Open email", "href": _mail(i)}, "done": False}

    return {
        "title": TITLE,
        "date": f"{_long(d)}" + (f" ({zone})" if zone else ""),
        "counts": [[len(to_send), "to send"], [len(done), "sent"], [len(calls), "calls"]],
        "banner": None,
        "sections": [
            {"heading": "To send", "items": [card(i) for i in to_send],
             "note": "Each one goes out on its own yes in the chat, from your own mail.",
             "empty": "Nothing to send. Ask Closer for today's sales round."},
            {"heading": "Calls today", "items": [{"row": True, "day": d, "title": f"{c['name']}, {c['company']}".strip(", "),
                                                  "href": f"mailto:{c.get('email') or ''}", "right": _when(c["when"]) or "today",
                                                  "done": False} for c in calls],
             "empty": "No calls today."},
            {"heading": "Sent", "items": [{"row": True, "day": d, "title": i["who"], "href": _mail(i),
                                           "right": f"Sent {_when(at)}".strip(), "done": True} for at, i in done],
             "empty": "Nothing sent yet today."},
        ],
        "past": {"heading": f"The last {DAYS_KEPT} days", "days": [
            {"day": x["date"],
             "label": f"{_long(x['date'])}: {len(x['items'])} drafted, "
                      f"{sum(1 for i in x['items'] if sent(data, i, x['date']))} sent",
             "rows": [{"title": i["who"], "href": _mail(i), "text": i["text"], "done": bool(sent(data, i, x["date"])),
                       "status": "sent" if sent(data, i, x["date"]) else "not sent"} for i in x["items"]]}
            for x in days if x["date"] != d]},
    }


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--file", type=Path, default=PIPELINE)
    ap.add_argument("--history", type=Path, default=HISTORY)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("round")
    a = sub.add_parser("add")
    a.add_argument("items", type=Path)
    g = sub.add_parser("page")
    g.add_argument("--out", type=Path, default=Path("closer/Closer Today.html"))
    for s in sub.choices.values():
        s.add_argument("--date", default="", help="YYYY-MM-DD; today by default")
    args = ap.parse_args(argv)
    try:
        today = D.fromisoformat(args.date) if args.date else D.today()
    except ValueError:
        print(f"today.py: --date {args.date!r} is not YYYY-MM-DD", file=sys.stderr)
        return 2
    data = load(args.file, None)
    if data is None:
        print(f"No pipeline at {args.file}: start with /closer-pipeline (deals.py init).", file=sys.stderr)
        return 2
    history = load(args.history, {"days": []})
    if args.cmd == "round":
        r = round_(data, today)
        print(json.dumps(r, indent=1, ensure_ascii=False))
        print(f"{len(r['followups'])} follow-up(s), {len(r['replies'])} reply(ies) you owe, {len(r['winbacks'])} "
              f"win-back(s), {len(r['calls'])} call(s) today; {r['waiting']} waiting", file=sys.stderr)
        return 0
    if args.cmd == "add":
        bad = add(history, load(args.items, []), today.isoformat())
        if bad:
            print(f"not added: item(s) {', '.join(map(str, bad))} are empty or still have a [fill: ...]", file=sys.stderr)
            return 1
        save(args.history, history)
        print(f"added to {today.isoformat()} in {args.history}")
        return 0
    if args.cmd == "page":
        zone = (data.get("me") or {}).get("timezone") or ""
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(today_page.render(page_doc(history, data, today, zone)), encoding="utf-8")
        print(f"{TITLE}: {args.out}")
        return 0
    return 2


if __name__ == "__main__":
    sys.exit(main())
