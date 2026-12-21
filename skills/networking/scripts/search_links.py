#!/usr/bin/env python3
"""Bounce Back Buddy networking helper: prints ready-made LinkedIn search links.

The person opens each link while signed in to LinkedIn, where LinkedIn shows
current titles and companies, then shares screenshots back in the chat. This
script never touches LinkedIn itself.

  python3 search_links.py --field "marketing" --targets "Acme, Globex"

  --field    Optional word for their field, to narrow the senior search.
  --targets  Optional target companies, comma separated.

Uses only the Python standard library.
"""
import argparse
from urllib.parse import quote

PEOPLE = "https://www.linkedin.com/search/results/people/?keywords="
POSTS = "https://www.linkedin.com/search/results/content/?keywords="
FIRST = "&network=%5B%22F%22%5D&origin=FACETED_SEARCH"
SECOND = "&network=%5B%22S%22%5D&origin=FACETED_SEARCH"
POSTS_FILTER = ("&postedBy=%5B%22first%22%5D&datePosted=%22past-month%22"
                "&sortBy=%22date_posted%22&origin=FACETED_SEARCH")
SENIOR = '(director OR VP OR "vice president" OR "managing director" OR "head of" OR founder OR partner)'
RECRUITER = '(recruiter OR "talent acquisition" OR "talent partner" OR sourcer)'


def split_list(value):
    return [v.strip() for v in (value or "").split(",") if v.strip()]


def main(argv=None):
    p = argparse.ArgumentParser(description="Print LinkedIn search links for Bounce Back Buddy networking.")
    p.add_argument("--field", default="", help="Their field, like marketing")
    p.add_argument("--targets", default="", help="Target companies, comma separated")
    a = p.parse_args(argv)
    senior = SENIOR + (f" AND {a.field.strip()}" if a.field.strip() else "")
    print("## Piece 1: people already in your network")
    print(f"1. [Senior people you know]({PEOPLE}{quote(senior)}{FIRST})")
    print(f"2. [Hiring posts from people you know, past month]({POSTS}{quote('hiring')}{POSTS_FILTER})")
    print(f"3. [Recruiters you know]({PEOPLE}{quote(RECRUITER)}{FIRST})")
    targets = split_list(a.targets)
    if targets:
        print()
        print("## Piece 2: your target companies")
        n = 1
        for t in targets:
            print(f"{n}. [People you know at {t}]({PEOPLE}{quote(t)}{FIRST})")
            print(f"{n + 1}. [Friends of friends at {t}]({PEOPLE}{quote(t)}{SECOND})")
            n += 2


if __name__ == "__main__":
    main()
