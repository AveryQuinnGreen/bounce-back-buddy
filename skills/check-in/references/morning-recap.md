# Morning recap (optional extra)

A daily message with what's on today: interviews, follow-ups and nudges due, thank-you notes owed, fresh job links from the past 24 hours, and one suggested focus. It uses Claude's scheduled tasks, which aren't in every Claude app or plan (they need a paid plan), so it's an extra, never part of setup.

## How to offer it

Only when they ask, or once after setup if they like the idea. Say plainly:

- It needs scheduled tasks in their Claude app. If they don't see that option, it isn't available to them yet, and the welcome back at the start of each chat does the same job.
- A scheduled run may not be able to read the files in their Bounce Back Buddy project. If it can't, the recap works from their connected calendar and mail only.
- They set it up themselves. You give them the words.

## The prompt to give them

Build their job links first, as `daily-job-links.md` describes, and put them into the prompt where it says [job links], so the recap works even if it can't read the Career profile. Leave that line out if they have no target roles or have turned job links off. Show it in a code block so they can copy it:

```
Every weekday at 8 AM, give me my Bounce Back Buddy morning recap.
- If you can read my Career profile, use its tracker for what's due today: interviews, thank-you notes, follow-ups and networking nudges.
- Check my calendar for today's interviews and job search time, if it's connected.
- Check my mail for new replies from companies or recruiters since yesterday, if it's connected. Read only; don't reply to, send or change anything.
- Include these job search links as clickable links, so I can check fresh postings: [job links]
- Keep it short: one warm line about my progress, what's due today, the job links, and one suggested focus.
```

They can change the time and days. To stop it, they pause or delete the scheduled task in their Claude app.
