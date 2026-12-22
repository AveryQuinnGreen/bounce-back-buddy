---
name: networking
description: Helps someone use the network they already have, in two pieces. First, the people already in their LinkedIn network worth reconnecting with now - senior people, connections posting that they're hiring, recruiters and the champions from their career interview. Second, who to approach at their target companies. Posts ready-made LinkedIn search links in the chat and reads their screenshots instead of guessing, picks the 10 to 15 people to contact first with a reason for each, adds them to the job tracker, drafts warm reconnect and outreach notes in their voice, an optional "I'm looking" post, and finds networking events. Use when someone says "who should I reach out to", "help me network", "use my LinkedIn connections", "write an outreach message", or "find networking events".
license: MIT
---

# Networking

Do this before they start applying. Most new jobs come through people they already know: a former boss who's now a director, a friend posting that their team is hiring, a recruiter they met years ago. So start with their own network, then look at the companies they want. You help them find the right people and say the right thing, warmly and quickly. They send everything themselves.

## The rules

- **Nothing automated on LinkedIn.** Never scrape, log in to or message anyone on LinkedIn. They open the search links and share what they see; you do the picking and the drafting.
- **No guessing.** Suggest people from what LinkedIn shows them, what they tell you and their Career profile. Never infer someone's job from when they connected.
- **Light on effort and usage.** A handful of searches, not hundreds.
- **They send everything.** You draft. They decide who to contact and hit send.
- **Real and specific.** Every note mentions something true about the person or their shared history. No mass messages.
- **Their voice.** Follow their voice notes.
- **Links go in the chat.** Post every LinkedIn search link right in your chat message, as a short list of clickable links with plain names. Never tuck them inside a doc, file, table or the Career profile, where they're easy to miss.
- **Go easy on the company that just let them go.** Don't suggest reaching out to people who still work at the company that just laid them off; asking them for help or a reference can feel awkward right now. Focus on people from the jobs before that, and on ex-coworkers who've since moved on. If they name someone from that company themselves, help them, no questions asked.
- **Keep a quiet search quiet.** If they're still working and their search is quiet, leave out everyone at their current employer, frame every note as catching up or exploring rather than announcing a search, ask the person to keep it between them, and skip the "I'm looking" post. Follow the getting started skill's `references/quiet-search.md`.

## Step 1: Gather

1. Read the Career profile: target roles, target companies (under "What I'm looking for"), location, field, the last three roles (note which company just laid them off, or which one they still work for), their situation and whether the search is quiet, and the champions from the career interview (people who'd vouch for them).
2. Only if the Career profile has no target companies yet, ask for up to ten. "No idea yet" is fine; Piece 2 can wait. Save any they give under "Target companies" in the Career profile, so nobody asks again.

## Step 2: Piece 1, people already in your network

This is the part that gets people hired, so it comes first.

1. **Post three LinkedIn search links right in the chat**, built from `references/linkedin-searches.md` or the script (below). Each one shows only their 1st connections, with current titles:
   - **Senior people:** directors, VPs, managing directors, heads of teams, founders and partners. Narrow it with their field when you know it.
   - **Hiring posts:** posts from their 1st connections in the past month that mention "hiring".
   - **Recruiters:** 1st connections in recruiting or talent roles.

   Put them in your message as a numbered list of clickable links, like "1. [Senior people you know](link)". Nothing else in that message but the links and the ask below.
2. **Ask clearly for screenshots.** Say it plainly, for example: "Open each link while you're signed in to LinkedIn, then take a screenshot of each results page (scroll and grab a second one if there are more people) and upload them all here. I'll read them and pick who to reach out to." Pasting the text works too. If a link doesn't apply the filters, `references/linkedin-searches.md` has the steps to set them by hand; share those in chat too.
3. **Add their champions** from the Career profile. If the profile has none, ask once: "Who's in your corner? A boss, mentor or coworker from the jobs before your last one who'd vouch for you."
4. **Pick the 10 to 15 to contact first,** in this order: champions; people who posted that they're hiring in a field that fits; senior people in their field or at companies that fit their targets; recruiters in their field. Prefer people they actually worked with or know, especially from the jobs before their last one. Leave out anyone who still works at the company that just laid them off (unless they named that person), anyone at their current employer if they're still working, and anyone they say they'd never message.
5. **Show the list** as a short table: name, current title and company (as LinkedIn showed it), why them, and the ask (reconnect, ask about the open role, or ask for an intro). Ask them to cross off anyone they'd skip.
6. **Add them to the tracker.** Add each person they keep to the job tracker's `outreach` list with status "To reach out", their reason, and their profile link if you have it (the job tracker skill has the format). Refresh the tracker page so they see "Your people" there.

## Step 3: Piece 2, your target companies

1. For each target company, post two LinkedIn links right in the chat, as clickable links: their 1st connections there (people they can message directly) and 2nd connections (people a mutual connection could introduce them to).
2. Ask again, just as plainly, for a screenshot of each results page uploaded here (or the text pasted). Suggest who to approach at each company and how:
   - **Someone they know there:** message them directly and ask what it's like and what's open.
   - **The likely hiring manager** (leads the team they'd join): only through a warm intro or after applying, with one relevant result.
   - **A recruiter there:** a short, clear note with the target role and one result.
   - **A 2nd connection:** ask the mutual connection for a quick intro, and draft that ask.
3. Keep it to two or three people per company, and add the ones they keep to the tracker's `outreach` list too.
4. If a target company is the one that just laid them off, or the one they still work for, skip it unless they ask.

## Using the script

If you can run code here, `python3 ${CLAUDE_SKILL_DIR}/scripts/search_links.py --field "marketing" --targets "Acme, Globex"` prints every search link for both pieces as a ready-to-post numbered list. If you can't run code, build the links from `references/linkedin-searches.md`.

## Looking up current jobs (only if they ask)

Don't offer this; the LinkedIn links show current jobs better. If they ask you to find where someone works now, you can look up **up to 10 people they choose**.

**This works only when web search is turned on in Claude.** If you can't search the web here, say so in one line and point them back to the LinkedIn links.

- **Up to 10, their pick.** Never a whole list of connections. If they ask for more, explain in one line that the LinkedIn links are faster and more accurate, and ask them to pick up to 10.
- **How.** One web search per person, with their full name plus the company you expect, or their name with "LinkedIn". Read the search results. Don't open, sign in to or scrape LinkedIn pages, and don't try to get around a page that won't load.
- **Company and title only.** Note just the current company and job title, plus the link to the page you found it on. Don't collect or save anything else about the person.
- **Only a clear match counts.** The name and at least one more detail must line up: a profile link they shared, a company they share, or the field. Otherwise leave the person blank. Never guess.
- **Label every result** "found online, may be out of date", with "strong" or "likely". Ask them to check before reaching out.

## Step 4: Draft the notes

For each person they keep, follow `references/outreach.md`:

- **Piece 1, reconnect notes:** warm and personal. Mention how they know each other, share the news simply (their role was cut and they're looking for what's next, or, for a quiet search, that they're exploring what's next and would appreciate it staying between them), say what they're looking for, and make one easy ask. If the person posted that they're hiring, name the role.
- **Piece 2, target company notes:** as `references/outreach.md` describes for each kind of person.

Make a LinkedIn message version and, if they have the email address, an email version. Mark anything you're unsure of with [check this].

When they send a note, update that person in the tracker's `outreach` list to "Sent", with today's date and a nudge date about a week out, and refresh the tracker page. Then save the Career profile to the project for them, as getting started's "Saving the Career profile" describes.

## Step 5: Optional "I'm looking" post

Skip this step if their search is quiet. Otherwise, offer to draft a LinkedIn post saying they're open to new roles: two or three short paragraphs, what they're great at with one real result, what they're looking for, and how people can help. Warm, confident, never apologetic. They decide whether and when to post it.

## Step 6: Events

Search the web for networking events in their field in the next four to six weeks: local ones near their city and virtual ones. For each: name, date, place or link, cost, and why it fits. Only list events you found on a page you read, with the link. Tell them to double-check dates on the event page.

## Their review

Before anything goes out, ask them to read each note, check names, companies and shared history, and make sure it sounds like them. They send it themselves.
