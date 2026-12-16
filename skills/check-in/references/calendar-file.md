# Calendar file

How to make a calendar file (.ics) of their reminders when their calendar isn't connected to Claude. Every event carries an alert: 1 hour before an interview, a ping about 2 hours after it for the thank-you note, 9 AM on the day of a follow-up or nudge, and 10 minutes before job search time. Job search hours repeat weekly for 6 months, then stop.

## If you can run code here

Copy the Python program below into a new file in your own workspace (not their computer), and run it with Python 3. It uses only the standard library and makes no network calls. Pass it:

- the path of a JSON file holding the Career profile's "Applications" block,
- `-o` and the output name, `bounce-back-buddy-reminders.ics`,
- `--thank-you-notes` with their choice (`yes`, `no` or `sometimes`),
- `--hours` with their job search hours, like `"Mon,Wed,Fri 09:00-11:00"` (leave it out if they have none),
- `--months 6` (the default).

It prints a one-line summary of what it wrote. Give them the file and the import steps in `mail-and-calendar.md`.

## If you can't run code

Write the .ics yourself following the same rules the program uses: floating local times (no time zone), one VEVENT per reminder with a VALARM, a weekly RRULE with UNTIL six months out for job search hours, CRLF line endings, lines folded at 75 bytes, and commas, semicolons and backslashes escaped. If that isn't possible either, list the dates and times in the chat so they can add them by hand.

## The program

```python
"""Make a calendar file (.ics) of Bounce Back Buddy reminders.

Reads the JSON from the "Applications" section of the Career profile and writes
reminders for upcoming interviews, thank-you notes, follow-ups, networking
nudges and (optionally) weekly job search hours, which repeat for 6 months
(a typical job search) and then stop. Every event has an alert:
1 hour before an interview, a ping 2 hours after it for the thank-you note,
9 AM on the day of a follow-up or nudge, and 10 minutes before job search time. Times are "floating", so they
show at the same clock time in whatever time zone the calendar uses.

Options are listed above this code block.

Only events from today on are included. Each event has a stable ID, so most
calendar apps update an event instead of adding a copy when a newer file is
imported. Standard library only.
"""
import argparse
import datetime as dt
import hashlib
import json
import re
import sys

DAYS = {"mon": "MO", "tue": "TU", "wed": "WE", "thu": "TH", "fri": "FR", "sat": "SA", "sun": "SU"}
MORNING_HOUR = 9  # the morning-of ping for follow-ups and nudges
DAY_INDEX = {"MO": 0, "TU": 1, "WE": 2, "TH": 3, "FR": 4, "SA": 5, "SU": 6}


def esc(text):
    text = str(text or "")
    return (text.replace("\\", "\\\\").replace(";", "\\;").replace(",", "\\,")
            .replace("\r\n", "\\n").replace("\n", "\\n").replace("\r", ""))


def fold(line):
    out, cur = [], b""
    for ch in line:
        b = ch.encode("utf-8")
        limit = 75 if not out else 74
        if len(cur) + len(b) > limit:
            out.append(cur)
            cur = b
        else:
            cur += b
    out.append(cur)
    return "\r\n ".join(part.decode("utf-8") for part in out)


def uid(*parts):
    h = hashlib.sha1("|".join(str(p) for p in parts).encode("utf-8")).hexdigest()[:16]
    return f"{h}@bounce-back-buddy"


def parse_date(s):
    try:
        return dt.date.fromisoformat(str(s)[:10])
    except ValueError:
        return None


def parse_when(s):
    m = re.match(r"^(\d{4}-\d{2}-\d{2})[T ](\d{2}):(\d{2})", str(s or ""))
    if not m:
        return None
    d = dt.date.fromisoformat(m.group(1))
    return dt.datetime(d.year, d.month, d.day, int(m.group(2)), int(m.group(3)))


def fmt_dt(x):
    return x.strftime("%Y%m%dT%H%M%S")


def fmt_d(x):
    return x.strftime("%Y%m%d")


class Cal:
    def __init__(self, stamp):
        self.lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Bounce Back Buddy//Reminders//EN",
                      "CALSCALE:GREGORIAN", "METHOD:PUBLISH", "X-WR-CALNAME:Bounce Back Buddy"]
        self.stamp = stamp
        self.count = 0

    def event(self, key, summary, description, start, end=None, all_day=False, rrule=None, alarm_minutes=None,
              morning_alarm=False):
        L = ["BEGIN:VEVENT", f"UID:{uid(*key)}", f"DTSTAMP:{self.stamp}"]
        if all_day:
            L += [f"DTSTART;VALUE=DATE:{fmt_d(start)}", f"DTEND;VALUE=DATE:{fmt_d(start + dt.timedelta(days=1))}",
                  "TRANSP:TRANSPARENT"]
        else:
            L += [f"DTSTART:{fmt_dt(start)}", f"DTEND:{fmt_dt(end)}"]
        if rrule:
            L.append(f"RRULE:{rrule}")
        L += [f"SUMMARY:{esc(summary)}", f"DESCRIPTION:{esc(description)}"]
        trigger = None
        if morning_alarm:
            trigger = f"PT{MORNING_HOUR}H"  # all-day events start at midnight, so this pings that morning
        elif alarm_minutes is not None:
            trigger = f"-PT{int(alarm_minutes)}M"
        if trigger:
            L += ["BEGIN:VALARM", "ACTION:DISPLAY", f"DESCRIPTION:{esc(summary)}",
                  f"TRIGGER:{trigger}", "END:VALARM"]
        L.append("END:VEVENT")
        self.lines += L
        self.count += 1

    def text(self):
        return "\r\n".join(fold(l) for l in self.lines + ["END:VCALENDAR"]) + "\r\n"


def parse_hours(spec):
    """'Mon,Wed,Fri 09:00-11:00; Sat 10:00-12:00' -> list of (BYDAY list, start, end)."""
    blocks = []
    for part in [p.strip() for p in (spec or "").split(";") if p.strip()]:
        m = re.match(r"^([A-Za-z ,]+)\s+(\d{1,2}):(\d{2})\s*-\s*(\d{1,2}):(\d{2})$", part)
        if not m:
            raise ValueError(f"Can't read job search hours: {part!r}. Use a form like 'Mon,Wed,Fri 09:00-11:00'.")
        days = []
        for d in re.split(r"[ ,]+", m.group(1).strip()):
            k = d[:3].lower()
            if k not in DAYS:
                raise ValueError(f"Unknown day {d!r}.")
            days.append(DAYS[k])
        start = dt.time(int(m.group(2)), int(m.group(3)))
        end = dt.time(int(m.group(4)), int(m.group(5)))
        if end <= start:
            raise ValueError(f"End time must be after start time in {part!r}.")
        blocks.append((days, start, end))
    return blocks


def add_months(d, months):
    """The same day of the month, `months` later (the last day if that month is shorter)."""
    m = d.month - 1 + months
    y, m = d.year + m // 12, m % 12 + 1
    nxt = dt.date(y + (m == 12), m % 12 + 1, 1)
    return min(d.replace(year=y, month=m, day=1) + dt.timedelta(days=d.day - 1), nxt - dt.timedelta(days=1))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("data", help="JSON file with the Applications block")
    ap.add_argument("-o", "--out", default="bounce-back-buddy-reminders.ics")
    ap.add_argument("--thank-you-notes", default="yes", choices=["yes", "no", "sometimes"])
    ap.add_argument("--hours", default="", help="Weekly job search hours, like 'Mon,Wed,Fri 09:00-11:00'")
    ap.add_argument("--months", type=int, default=6, help="How many months the job search hours repeat (default 6)")
    ap.add_argument("--today", default="", help="YYYY-MM-DD (defaults to today)")
    a = ap.parse_args(argv)

    today = parse_date(a.today) if a.today else dt.date.today()
    with open(a.data, encoding="utf-8") as f:
        data = json.load(f)
    apps = data.get("applications") or []
    people = data.get("outreach") or []
    cal = Cal(dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ"))
    notes_on = a.thank_you_notes != "no"
    counts = {"interviews": 0, "thank-you notes": 0, "follow-ups": 0, "nudges": 0, "job search blocks": 0}

    for app in apps:
        if not isinstance(app, dict):
            continue
        company = app.get("company") or "a company"
        role = app.get("role") or ""
        label = f"{company} - {role}" if role else company
        stage = app.get("stage") or ""
        for iv in app.get("interviews") or []:
            when = parse_when(iv.get("when"))
            if not when or when.date() < today:
                continue
            who = iv.get("with") or ""
            rnd = iv.get("round") or "Interview"
            desc = f"{rnd} for {label}" + (f" with {who}" if who else "") + f". Ask Buddy to prep you: \"prep me for {company}\"."
            cal.event(("iv", app.get("id"), iv.get("id"), iv.get("when")), f"Interview: {label}", desc,
                      when, when + dt.timedelta(hours=1), alarm_minutes=60)
            counts["interviews"] += 1
            if notes_on and not iv.get("thankYouSent"):
                t = when + dt.timedelta(hours=2)  # a ping soon after the interview, well inside 24 hours
                cal.event(("ty", app.get("id"), iv.get("id"), iv.get("when")),
                          f"Thank-you note: {who or company}",
                          f"Send a thank-you note within 24 hours of your {rnd.lower()} with {company}. Ask Buddy to draft it.",
                          t, t + dt.timedelta(minutes=15), alarm_minutes=0)
                counts["thank-you notes"] += 1
        fu = parse_date(app.get("nextFollowUp"))
        if fu and fu >= today and stage not in ("Closed", "Offer"):
            cal.event(("fu", app.get("id"), app.get("nextFollowUp")), f"Follow up: {label}",
                      f"Time to follow up on {label}. Ask Buddy to draft a short note.", fu, all_day=True,
                      morning_alarm=True)
            counts["follow-ups"] += 1

    for p in people:
        if not isinstance(p, dict) or p.get("status") != "Sent":
            continue
        nd = parse_date(p.get("nextFollowUp"))
        if not nd or nd < today:
            continue
        name = p.get("name") or "a contact"
        where = f" ({p.get('company')})" if p.get("company") else ""
        cal.event(("nudge", p.get("id"), p.get("nextFollowUp")), f"Nudge {name}{where}",
                  f"No reply yet from {name}. A short, friendly nudge is fine. Ask Buddy to draft it.", nd, all_day=True,
                  morning_alarm=True)
        counts["nudges"] += 1

    try:
        blocks = parse_hours(a.hours)
    except ValueError as e:
        print(e, file=sys.stderr)
        return 2
    if blocks and not 1 <= a.months <= 24:
        print("--months should be between 1 and 24.", file=sys.stderr)
        return 2
    last_day = add_months(today, a.months)
    for days, start, end in blocks:
        first = min((today + dt.timedelta(days=(DAY_INDEX[d] - today.weekday()) % 7)) for d in days)
        s = dt.datetime.combine(first, start)
        cal.event(("hours", ",".join(days), start.isoformat(), end.isoformat()), "Job search time",
                  "Your job search hours. Open your Bounce Back Buddy project and say \"where did I leave off?\" "
                  f"Repeats weekly until {last_day:%b} {last_day.day}, {last_day.year}.",
                  s, dt.datetime.combine(first, end),
                  rrule=f"FREQ=WEEKLY;BYDAY={','.join(days)};UNTIL={last_day:%Y%m%d}T235959", alarm_minutes=10)
        counts["job search blocks"] += 1

    with open(a.out, "w", encoding="utf-8", newline="") as f:
        f.write(cal.text())
    summary = ", ".join(f"{v} {k}" for k, v in counts.items() if v)
    print(f"Wrote {a.out}: {summary or 'nothing upcoming yet'}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```
