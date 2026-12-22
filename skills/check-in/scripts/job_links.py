#!/usr/bin/env python3
"""Bounce Back Buddy daily job links: prints LinkedIn job search links.

One link per target title, filtered to postings from the past day (or more),
newest first. The person opens each link while signed in to LinkedIn. This
script never touches LinkedIn itself; it only builds the addresses.

  python3 job_links.py --titles "Revenue Operations Manager, Marketing Operations Manager" \\
      --location "Richmond, Virginia" --work "remote,hybrid" --level "mid-senior,director" --miles 25

  --titles    Target job titles, comma separated (one link each, up to 5).
  --location  City and state or country. Leave out for anywhere.
  --work      Any of: onsite, remote, hybrid, comma separated. Leave out for all.
  --level     Any of: internship, entry, associate, mid-senior, director, executive.
  --miles     Distance from the location: 10, 25, 50 or 100.
  --days      How far back to look: 1 (default), 7 or 30.

Uses only the Python standard library.
"""
import argparse
from urllib.parse import quote, urlencode

BASE = "https://www.linkedin.com/jobs/search/?"
WORK = {"onsite": "1", "on-site": "1", "office": "1", "remote": "2", "hybrid": "3"}
LEVEL = {"internship": "1", "entry": "2", "associate": "3", "mid-senior": "4",
         "director": "5", "executive": "6"}


def split_list(value):
    return [v.strip() for v in (value or "").split(",") if v.strip()]


def codes(value, table, name):
    out = []
    for v in split_list(value):
        key = v.lower()
        if key not in table:
            raise SystemExit(f"Unknown {name}: {v}. Use one of: {', '.join(sorted(set(table)))}")
        if table[key] not in out:
            out.append(table[key])
    return ",".join(out)


def link(title, location, work, level, miles, days):
    params = {"keywords": title}
    if location:
        params["location"] = location
        if miles:
            params["distance"] = str(miles)
    params["f_TPR"] = f"r{86400 * days}"
    if work:
        params["f_WT"] = work
    if level:
        params["f_E"] = level
    params["sortBy"] = "DD"
    return BASE + urlencode(params, safe="", quote_via=quote)


def main():
    ap = argparse.ArgumentParser(description="Print LinkedIn job search links for Bounce Back Buddy.")
    ap.add_argument("--titles", required=True)
    ap.add_argument("--location", default="")
    ap.add_argument("--work", default="")
    ap.add_argument("--level", default="")
    ap.add_argument("--miles", type=int, choices=[10, 25, 50, 100])
    ap.add_argument("--days", type=int, default=1, choices=[1, 7, 30])
    a = ap.parse_args()
    titles = split_list(a.titles)[:5]
    if not titles:
        raise SystemExit("Give at least one title.")
    work = codes(a.work, WORK, "work style")
    level = codes(a.level, LEVEL, "level")
    when = {1: "past 24 hours", 7: "past week", 30: "past month"}[a.days]
    for i, t in enumerate(titles, 1):
        print(f"{i}. [{t} jobs, {when}]({link(t, a.location.strip(), work, level, a.miles, a.days)})")


if __name__ == "__main__":
    main()
