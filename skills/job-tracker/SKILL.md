---
name: job-tracker
description: Keeps the branded Bounce Back Buddy job tracker up to date from the chat, so nobody has to edit a spreadsheet or copy data around. Whenever someone mentions applying, saving a job, an interview, a thank-you note, an offer, a rejection, a follow-up or reaching out to someone in their network, it logs it and refreshes the tracker page with their stats, weekly goal, streak, the people to reach out to, what's due next and milestones. Use when someone says "I applied", "I have an interview", "I sent my thank-you note", "they said no", "I got an offer", "I accepted the offer", "show my tracker", "what do I need to follow up on", "I messaged Sam", "Sam replied", "set up my tracker", or when another Bounce Back Buddy skill finishes work on a specific job.
license: MIT
---

# Job tracker

They do the job search in chat, and the tracker keeps score for them. Nobody edits the page or copies data over: they just tell you what happened, in their own words, and you log it and refresh the page. Every logged step is progress, so celebrate it in a few words.

## Where the data lives

The applications, and the people to reach out to, live in the "Applications" section of the Career profile, as one JSON block in the format in `references/tracker-data.md`. Jobs go in `applications` and people go in `outreach`. That block is the source of truth. The page only shows it.

## The page

The tracker is the HTML page in `assets/tracker.html`. Make it as an HTML artifact, filling in two values and changing nothing else. Each chat makes its own copy of the page, and the data always comes from the Career profile, so the newest chat's page is the current one. If they ask why an older page looks out of date, tell them that in one line and show a fresh one. The check-in skill shows a fresh page at the start and end of every chat.

- `SEED`, between `/*BBB_SEED_START*/` and `/*BBB_SEED_END*/`: the JSON from the "Applications" section, with `updatedAt` set to the current time in milliseconds since 1970.
- `SETTINGS`, between `/*BBB_SETTINGS_START*/` and `/*BBB_SETTINGS_END*/`: their first name, `thankYouNotes` (true, false or "sometimes", from the Career profile), and `weeklyGoal`, the number of applications they're aiming for each week (5 unless they picked another number).

The page shows their totals, a weekly goal ring with a streak, what's due next (thank-you notes, follow-ups, upcoming interviews, people to nudge), their pipeline from Saved to Offer, "Your people" (who to reach out to, why, and where each one stands), and milestones they unlock, with a little confetti for an offer. It's read-only on purpose.

## Setting it up

1. Read the Career profile for their first name and thank-you note choice. Ask for a weekly application goal in one line, suggesting 5, and save it in "Preferences".
2. Add an empty "Applications" section to the Career profile if it isn't there.
3. Make the page and tell them in one line how it works: "Just tell me what happens, like 'I applied to Acme', and I'll keep this updated."

## Logging, automatically

Log as you go, without being asked, whenever the chat shows something happened to a specific job:

- They applied, saved a job to look at later, had or booked an interview, sent a thank-you note, followed up, got an offer, got a no, or withdrew.
- Another skill just scored a job, built a resume or cover letter, or prepped an interview for a specific company.
- The networking skill picked people to reach out to: add each one to `outreach` with status "To reach out".
- They reached out to someone, heard back, set up a coffee chat or call, or decided to let it go ("I messaged Sam", "Sam replied", "coffee with Sam on Friday").
- They accepted an offer ("I got the job", "I accepted", "I signed"). Celebrate properly, fill in `landed` as `references/tracker-data.md` describes, and hand off to the landed-it skill for the LinkedIn update, the celebration post, thank-you notes and closing out the other applications.

For each one:

1. Read the "Applications" block from the latest Career profile.
2. Add or change the entry. Fill in what you know from the chat (company, role, link, fit score, resume version) and ask only for what's truly missing, in one short line.
3. Defaults for people: status "Sent" with today's date as `sentOn` and a nudge date 7 days later when they've messaged someone; "Replied" with today's date as `repliedOn` when they hear back; "Meeting set" for a chat or call; "Closed" when it's done or there's no reply after one follow-up.
   Defaults for jobs: stage "Applied" with today's date when they've applied; a follow-up date 7 days after applying, or 5 business days after an interview; stage "Closed" for a no or a withdrawal, with a kind word.
4. When they log an interview and thank-you notes are on, say a note is due within 24 hours and offer to draft it. If their setting is "sometimes", ask in one line whether they'd like to send one for this interview, and save the answer as `thankYouWanted` on that interview. When they log an offer they haven't accepted yet, congratulate them and offer salary prep with the interview prep skill before they decide. When a new interview, follow-up or nudge date is logged, offer in one line to add it to their calendar (or refresh their calendar file), with the check-in skill.
5. Save the Career profile to the project for them. If "Preferences" says "Save Career profile to project: yes", just do it. If not, ask once in one line whether you can. If saving doesn't work, keep the latest block in this chat and hand over the updated file once, at the end of the chat, with the upload steps: download it, open the project, delete the old Career profile from the project knowledge on the right, then click **+** there and upload this one.
6. Refresh the page and say what changed in one line, plus a cheer when it earns one ("That's 5 this week, goal hit!").

If something they said is ambiguous (which Acme job, or did they apply or just look), ask one quick question before logging.

## Check-ins

When they ask what's due or "how am I doing", read the "Applications" block and answer in a few lines:
- Thank-you notes due, the late ones first.
- Follow-ups due today or earlier.
- Interviews coming up in the next two weeks.
- Jobs sitting in "Applied" for more than three weeks with no news: suggest one last follow-up, then letting it go.
- People they messaged a week ago with no reply yet: offer a short, friendly nudge.
- Where they are against this week's goal. For a fuller look back, run the check-in skill's weekly review.

Offer to draft follow-ups, nudges and thank-you notes in their voice. They send everything themselves.

## Their review

After each update, they can glance at the page. If a date, stage or name is off, they just tell you and you fix it. Nothing in the tracker is ever sent anywhere.
