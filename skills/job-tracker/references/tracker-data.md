# Tracker data format

The "Applications" section of the Career profile holds one JSON block in this shape, and the page's `SEED` value is the same JSON. Dates are "YYYY-MM-DD". Interview times are "YYYY-MM-DDTHH:MM" in the person's local time.

```json
{
  "updatedAt": 1797450000000,
  "applications": [
    {
      "id": "acme-ops-1",
      "company": "Acme",
      "role": "Operations Manager",
      "link": "https://example.com/jobs/123",
      "stage": "Interviewing",
      "fit": 84,
      "dateApplied": "2026-12-01",
      "nextFollowUp": "2026-12-15",
      "resumeVersion": "Jordan Rivera - Resume - Acme Operations Manager",
      "contact": "Sam Lee, former coworker",
      "notes": "Hiring manager is the VP of Ops.",
      "interviews": [
        { "id": "iv1", "when": "2026-12-10T14:00", "with": "Pat Kim", "round": "Recruiter screen", "thankYouSent": true }
      ]
    }
  ],
  "outreach": [
    {
      "id": "sam-lee",
      "name": "Sam Lee",
      "company": "Northwind",
      "title": "Director of Operations",
      "why": "Former manager at Brightpath, a champion who'd vouch for you",
      "piece": "network",
      "link": "https://www.linkedin.com/in/example",
      "status": "Sent",
      "sentOn": "2026-12-02",
      "nextFollowUp": "2026-12-09",
      "notes": "Asked for a 20-minute coffee chat."
    }
  ],
  "landed": {}
}
```

- `stage` is one of: Saved, Applied, Interviewing, Offer, Closed.
- An interview can carry `thankYouWanted`: false when their thank-you setting is "sometimes" and they said no to a note for that interview. Leave it out otherwise.
- A job the job review said to skip goes in as "Closed", with "Skipped: [score]" in `notes`.
- `fit` is the job review score, or "" if there isn't one.
- `id` can be any short unique text. Keep existing ids when you update an entry.
- Leave out nothing: use "" for unknown text and [] for no interviews.
- `updatedAt` is required. Set it to the current time in milliseconds whenever you change the data.
- `stage` moves forward as things happen. A no or a withdrawal is "Closed"; keep a short reason in `notes` if they share one.

## Outreach (the people to reach out to)

- `outreach` holds the people the networking skill picked, plus anyone they add. Use [] when there are none yet.
- `status` is one of: To reach out, Sent, Replied, Meeting set, Closed.
- `piece` is "network" for someone already in their network, or "target" for someone at a target company.
- `why` is one short reason to reach out to this person now.
- `link` is their LinkedIn profile link, or "" if you don't have it. Only https links show on the page.
- `repliedOn` (optional) is the date they heard back, so the weekly review can count replies. Use "" until then.
- `sentOn` is the date they sent the first note. `nextFollowUp` defaults to 7 days after that while the status is Sent.
- "Closed" covers no reply after a follow-up, or "not right now". Keep it kind; it's not a failure.

## Landed (when they accept an offer)

- `landed` is {} until they accept an offer. Then fill it in, with the landed-it skill: `{ "company": "Northwind", "role": "Director of Revenue Operations", "acceptedOn": "2026-12-20", "startDate": "2027-01-04" }`. Use "" for anything they haven't shared.
- The accepted job keeps stage "Offer", with "Accepted" and the date in its `notes`.
- Once `landed` has a company or role, the page turns into a celebration: a "You did it" hello, confetti and a "Landed it" milestone.
