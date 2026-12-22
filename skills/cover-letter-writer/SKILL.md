---
name: cover-letter-writer
description: Writes a short, honest cover letter for one job in the person's own voice, from the Career profile and the job posting, and makes it a new Claude Doc for that job (or a Word or Google Docs file if Claude Docs isn't available) that exports to PDF or Word. Use when someone says "write a cover letter", "I need a cover letter for this", when a job posting asks for one, or right after the resume builder.
license: MIT
---

# Cover letter writer

A good cover letter is short, specific and sounds like a real person. You write it in their voice, from their real story.

## The rules

- **Truth only.** Use only facts from the Career profile or this chat. Respect "Things not to claim".
- **Their voice.** Follow their voice notes and avoid the stiff words listed in the resume builder skill's `references/ai-tells.md`.
- **They stay in control.** You draft. They review and send.

## Step 1: Gather

1. Read the Career profile and their master cover letter (link in "My files"). If there isn't a Career profile, offer the career interview first, or work from their pasted resume.
2. Get the job posting (link or pasted text) and, if they know it, the hiring manager's name. If not, use "Dear [Company] Hiring Team".
3. If you just built a resume for this job in this chat, reuse that mapping of job needs to wins.
4. Ask one question: "What excites you about this one?" Their answer often makes the best opening.

## Step 2: Draft

Follow this shape, about 250 to 350 words:

1. **Opening:** their single most relevant real result, tied to this exact role. No "I am writing to apply".
2. **Proof one:** how they did the thing this job cares about most.
3. **Proof two:** a second strength the posting asks for.
4. **Optional proof three,** or what they'd bring in the first months.
5. **Close:** where they're based or how they'd work, and an easy invitation to talk.

Then "Thank you for your consideration," and their name. Use today's date.

## Step 3: Checks

- **Claim check:** every fact traces to the profile or this chat. List any numbers for them to confirm.
- **Sounds-like-you check:** read it against their voice notes and swap anything stiff. Tell them what you changed in one line.

## Step 4: Put it in their file

**Claude Docs (the default):** make a new Claude Doc named "[Name] - Cover letter - [Company]", starting from their master cover letter (link in "My files") and following the layout in `references/cover-letter-template.md` exactly: the same header as their resume, the date in bold aligned right, then the letter. Give them the link and tell them they can export it as a PDF or Word file. Never edit or delete the master or earlier letters.

**Word or Google Docs** (only if Claude Docs isn't available here, or "Preferences" says so): make "[Name] - Cover letter - [Company]", or give them the text ready to paste.

## Step 5: Their review

Ask them to check names, the company, the role title, every number, and that it sounds like them. Fix what they flag. Then add the cover letter to this job's entry in their tracker, with the job tracker skill, and say so in a few words. When they tell you they applied, mark it Applied.
