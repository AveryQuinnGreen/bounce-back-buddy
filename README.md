<p align="center"><img src="assets/buddy-readme-banner.png" alt="Buddy, a little white Pomeranian, the Bounce Back Buddy mascot" width="100%"></p>

# Bounce Back Buddy

Just lost your job, or ready to leave the one you have? Either way, you don't have to do the next part alone. Bounce Back Buddy is a free Claude plugin that helps you move fast without losing your voice or your honesty: a quick career interview, tailored resumes and cover letters you can export as PDFs, a fit score for every job, interview prep, networking help, a tracker that keeps it all straight, and a proper celebration when you land the job.

It's built on a real job search that worked. Claude drafts, checks and coaches. You review everything and you send everything.

## What's inside

| Skill | What it does |
| :- | :- |
| **Getting started** | Gets you fully set up, at your own pace: what you're aiming for, your current resume and LinkedIn profile, your voice, the career interview, a LinkedIn refresh, a master resume and master cover letter filled in from your story, your tracker and reminders, plus an optional layoff to-do list for the deadlines people often miss if you were laid off, or tips for keeping your search quiet if you're still working. |
| **Career interview** | About 20 quick questions, one at a time, on your last three roles and the wins worth bragging about. Builds your Career profile and story bank. We recommend doing it in voice mode: it's faster and you'll sound more like you. Pause any time. |
| **Networking** | Do this before you apply. Two pieces: first, the people already in your network worth reconnecting with now (senior people, connections posting that they're hiring, recruiters and your champions), then who to approach at the companies you want. Buddy posts ready-made LinkedIn search links in the chat; you open them and upload screenshots, so there's no guessing. Skips the company that just let you go, or the one you still work for, and leans on the jobs before it. Picks the 10 to 15 people to contact first, adds them to your tracker, drafts warm notes in your voice and finds events in your field. |
| **Job review** | Paste a job (or share a screenshot) and get a fit score out of 100, with gaps named and a clear call: apply, apply if you can cover the gaps honestly, or skip. |
| **Resume builder** | A resume tailored to one job, made from your master resume in a clean one-page layout, as a new Claude Doc you can export to PDF or Word, plus a plain version for application systems. Includes a claim check and a sounds-like-you check. |
| **Cover letter writer** | A short, specific cover letter in your voice, made from your master cover letter, as a Claude Doc you can export to PDF or Word. |
| **Interview prep** | Company briefing, interviewer research from their LinkedIn profile PDF, your pitch, likely questions with STAR answers, questions to ask, mock practice, salary prep and optional thank-you notes. |
| **Check-in** | Feels like a buddy who remembers. Each chat opens with a warm line about your progress, where you left off and your tracker. Say "I'm done for today" for a recap, your next 1 to 3 steps and your updated tracker. Once a day you also get fresh LinkedIn job links from the past 24 hours, built from your target roles: open them, and share any job that catches your eye for a fit score. Fridays bring a weekly review, and your follow-ups, interviews and thank-you notes can go on your calendar with alerts built in. |
| **Job tracker** | A page that keeps score as you go: a weekly goal with a streak, what's due next, your pipeline, the people you're reaching out to and milestones to unlock. You never update it by hand. Just tell Claude what happened. Each chat shows a fresh copy built from your Career profile, so the newest one is always current. |
| **Landed it** | The happy ending. When you accept an offer, Buddy celebrates with Your Bounce Back Story, a tappable look back at your whole search, helps you update LinkedIn and turn off Open to Work, drafts a celebration post and thank-you notes for the people who helped, closes out your other applications kindly, drafts a resignation letter and notice plan if you're leaving a job, and gets you ready for your first week. |

## What you need

- A Claude account with plugins and Projects.
- Optional: connect your mail and calendar to Claude. With mail, Buddy spots recruiter replies and interview invites and offers to log them. With your calendar, it sees interviews coming and can add your reminders and job search hours (only after you say OK). Without them, everything else still works, and Buddy gives you a calendar file to import instead.
- Nothing else. Your resumes and cover letters are made as Claude Docs, right inside Claude, and you export them to PDF or Word. If your workplace admin has turned Claude Docs off, Buddy makes Word or Google Docs files instead.

## Install it (no terminal needed)

1. In Claude on the web or the desktop app, open **Customize** in the left sidebar (or go to claude.ai/customize), then the **Plugins** tab.
2. Click **Add**, choose **Add marketplace**, then **Add from a repository**.
3. Paste this repository's address: `AveryQuinnGreen/bounce-back-buddy`
4. Open the **Discover** tab, select **Bounce Back Buddy** and click **Add**.

Once it's added, it works in your chats on the web, the desktop app and the phone app. Adding it this way also lets it pick up updates from this repository.

Can't add a marketplace (some work accounts block it)? At the top of this page, click **Code**, then **Download ZIP**. Then in **Customize > Plugins** choose **Add**, then **Upload plugin**, and pick the zip. Uploaded copies don't update on their own, so download a fresh zip now and then.

Using Claude Code? Run `/plugin install bounce-back-buddy --marketplace AveryQuinnGreen/bounce-back-buddy`. On an older version, run `/plugin marketplace add AveryQuinnGreen/bounce-back-buddy`, then `/plugin install bounce-back-buddy@bounce-back-buddy`.

## Start

1. In any chat, say: **"Get started with Bounce Back Buddy."**
2. Buddy asks you to make a Claude Project called "Bounce Back Buddy" and gives you instructions to paste into it. If you see a **Project coordinator** switch, turn it off and keep it off.
3. Open a new chat in that project and say **"Get started with Bounce Back Buddy"** again. Setup and the career interview happen there.
4. At the end, Buddy offers to save your **Career profile** to the project for you. Say yes, and every chat in the project reads it from there. If saving ever doesn't work, Buddy gives you the file and the steps to add it yourself.

The order that works best: get started, then networking ("Who should I reach out to?"), then jobs ("Score this job", "Tailor my resume for this"). After that, just talk to it: "I applied to Acme", "I have an interview Thursday", "I sent my thank-you note". The tracker updates itself from what you say. And when you get the yes, say **"I got the job!"**

**We recommend voice mode for the career interview.** Tap the voice button in the Claude app and just talk. It's quicker than typing, and your stories come out in your own words, which makes your resume and notes sound more like you.

## What needs what

Most of Bounce Back Buddy works in any Claude chat. A few extras need more:

- **Mail and calendar features** need those apps connected to Claude. Buddy only reads them, unless you ask it to add a reminder.
- **Calendar file:** made with a small script, so it needs Claude's code tool (on by default for most people). Every event has an alert built in: an hour before interviews, 9 AM on follow-up days and 10 minutes before job search time. Job search time repeats every week for 6 months, a typical search, then stops. Outlook and Apple Calendar keep these alerts. Google Calendar may use your own default notifications instead.
- **Morning recap** is an optional extra that uses Claude's scheduled tasks, which need a paid plan and aren't in every Claude app. If you don't have them, the check-in at the start of each chat does the same job.
- **Looking up current jobs and finding events** use Claude's web search.

## What it runs, sends and fetches

Bounce Back Buddy is skills and plain instructions, plus three small, readable Python scripts that use only Python's standard library and make no network calls:

- `skills/networking/scripts/search_links.py` builds LinkedIn search links for Buddy to post in the chat. It doesn't open them; you do, while signed in to LinkedIn.
- `skills/check-in/scripts/make_ics.py` turns your tracker data into a calendar file (.ics) you can import.
- `skills/check-in/scripts/job_links.py` builds your daily LinkedIn job search links. It doesn't open them either.

The job tracker is a single HTML page with no outside scripts, fonts or tracking. The plugin has no servers of its own, adds no connectors and sends your data nowhere. When you've turned them on in Claude, it uses Claude's own web search (company research, events, current jobs for people you pick) and the mail and calendar connectors you choose to connect.

## How it keeps you honest

- Nothing gets invented. Every resume line traces back to your Career profile or something you said. There's even a "Things not to claim" list.
- Everything sounds like you, using your own writing samples.
- Every skill ends by asking you to check the work. Claude never applies, posts, sends or messages anyone for you.

## Your data

- Your Career profile is a file you keep in your own Claude Project. This plugin doesn't send it anywhere else and has no servers of its own.
- Your master resume, master cover letter and every tailored copy are Claude Docs in your own Claude account.
- Company research and event searches use Claude's web search.
- If you connect mail or calendar, Buddy reads them only to keep your tracker and reminders current. It never sends, replies, deletes or invites anyone, and it asks before adding anything to your calendar.
- If you're looking while still working, Buddy keeps it quiet: it suggests personal accounts and devices only, recruiters-only Open to Work and no public posts.
- The layoff to-do list, for people who were laid off, points to official government pages and isn't legal, tax or financial advice.
- Networking uses LinkedIn search links that you open yourself, and the screenshots or text you share back. Nothing logs in to, scrapes or messages anyone on LinkedIn. If you ask, it can use ordinary web search to look up the current company and title for up to 10 people you pick, and keeps nothing else.
- Claude's own handling of your chats follows Anthropic's privacy policy and your account settings.

Read the full [Privacy](PRIVACY.md) policy.

## Feedback

Got the job, or found something confusing? [Share feedback](https://github.com/AveryQuinnGreen/bounce-back-buddy/issues/new/choose). It's a short form: pick **Share feedback** to tell us how it went, or **Report a problem** if something broke. Answers show up publicly in this repository's Issues, so leave out personal details.

## Editing Buddy

Each skill keeps its own copy of any file it reads, because a skill may not be able to open files in another skill's folder. If you change one of these, change every copy:

- `ai-tells.md` (the stiff-word list): resume-builder, cover-letter-writer and landed-it, each in `references/`
- `quiet-search.md`: getting-started, networking and interview-prep, each in `references/`
- `career-profile-template.md`: career-interview and getting-started, each in `references/`

## License

MIT. See [LICENSE](LICENSE).
