#!/usr/bin/env python3
"""Turn chores.csv into a file Todoist can import, one section per room.

    python make_todoist_csv.py
    python make_todoist_csv.py --rooms kitchen bathroom --energy low

Each chore gets a repeating date and an energy label (@low, @medium, @high).
Standard library only.
"""
import argparse
import csv
import pathlib
import sys

HERE = pathlib.Path(__file__).parent
COLUMNS = ["TYPE", "CONTENT", "DESCRIPTION", "PRIORITY", "INDENT",
           "AUTHOR", "RESPONSIBLE", "DATE", "DATE_LANG", "TIMEZONE"]
LEVELS = ["low", "medium", "high"]


def load(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def select(chores, rooms=(), energy=()):
    rooms = {r.lower() for r in rooms}
    return [c for c in chores
            if (not rooms or c["room"].lower() in rooms) and (not energy or c["energy"] in energy)]


def row(kind, content, date=""):
    out = dict.fromkeys(COLUMNS, "")
    out.update(TYPE=kind, CONTENT=content)
    if kind == "task":
        # An empty priority is imported as p1, so set the lowest one.
        out.update(PRIORITY=4, INDENT=1, DATE=date, DATE_LANG="en")
    return out


def convert(chores):
    rows = []
    for room in dict.fromkeys(c["room"] for c in chores):
        rows.append(row("section", room))
        for c in chores:
            if c["room"] == room:
                days = int(c["every_days"])
                rows.append(row("task", f"{c['task']} @{c['energy']}",
                                "every day" if days == 1 else f"every {days} days"))
    return rows


def main():
    p = argparse.ArgumentParser(description="Create a Todoist import file from chores.csv.")
    p.add_argument("--rooms", nargs="+", default=[], metavar="ROOM", help='for example kitchen "living room"')
    p.add_argument("--energy", nargs="+", default=[], choices=LEVELS)
    p.add_argument("--chores", type=pathlib.Path, default=HERE / "chores.csv")
    p.add_argument("--out", type=pathlib.Path, default=pathlib.Path("todoist-chores.csv"))
    a = p.parse_args()
    chores = select(load(a.chores), a.rooms, a.energy)
    if not chores:
        sys.exit("No chore matches these filters.")
    with a.out.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, COLUMNS)
        w.writeheader()
        w.writerows(convert(chores))
    print(f"Wrote {len(chores)} chores to {a.out}")


if __name__ == "__main__":
    main()
