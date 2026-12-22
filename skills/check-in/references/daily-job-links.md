# Daily job links

Fresh job postings, every day, without searching. Buddy builds LinkedIn job search links from the Career profile, one per target title, showing only jobs posted in the past 24 hours, newest first. They open the links while signed in to LinkedIn.

Be honest about the limits, once, the first time: Buddy can't sign in to LinkedIn or see the results, so it can't pick the jobs itself. They look, and they share anything that catches their eye. Buddy then scores it.

## Building the links

Read "What I'm looking for" and "Preferences" in the Career profile:

- **Titles:** the target roles, up to three. One link each.
- **Where:** fully remote means no location and the remote filter. Hybrid or office means their city, the hybrid or on-site filter, and a distance from their longest commute, rounded up to 10, 25, 50 or 100 miles.
- **Level:** the LinkedIn experience levels that fit their target roles (for example mid-senior and director for a manager or director role). The first time, show the levels you picked in one line and save them under "Preferences" as "Job link levels".
- **Other deal-breakers** (industry, pay, company size) can't be filtered in a link. The job review catches them when they score a job.

If you can run code here, `python3 ${CLAUDE_SKILL_DIR}/scripts/job_links.py --titles "Title one, Title two" --location "City, State" --work "remote,hybrid" --level "mid-senior,director" --miles 25` prints the links as a ready-to-post list. Leave out any option they don't have.

If you can't run code, build each link by hand:

`https://www.linkedin.com/jobs/search/?keywords=TITLE&location=CITY&distance=MILES&f_TPR=r86400&f_WT=WORK&f_E=LEVEL&sortBy=DD`

- Spaces become `%20`, a comma becomes `%2C`.
- `f_TPR=r86400` is the past 24 hours (`r604800` for the past week).
- `f_WT`: 1 on-site, 2 remote, 3 hybrid. Several are joined with `%2C`, like `2%2C3`.
- `f_E`: 1 internship, 2 entry level, 3 associate, 4 mid-senior, 5 director, 6 executive.
- `sortBy=DD` puts the newest first.
- Leave out any part they don't have, with its `&`.

Post the links right in the chat as a short numbered list of clickable links with plain names, like "1. [Revenue Operations Manager jobs, past 24 hours](link)". Never inside a doc or file.

If a link opens without the filters (LinkedIn changes things now and then), tell them to set them by hand on the results page: **Date posted** to past 24 hours, **Remote** or **On-site/Hybrid**, and **Experience level**.

## When something catches their eye

They paste the job link, the description or a screenshot. Run the job review skill for a fit score, and log the job in the tracker with the job tracker skill, as job review describes. If a LinkedIn link won't open for you, ask them to paste the description or share a screenshot instead.

## The job alert tip (once)

The first time you share the links, add a short tip, then note "Job alert tip shown: [date]" under "Preferences" so you don't repeat it:

> Want new matches sent to you too? Open a link, then turn on **Set alert** at the top of the results. You can pick daily or weekly, by email, app notification or both, and change or delete alerts later in LinkedIn's job alert settings. LinkedIn moves its buttons around sometimes, so the names may differ a little.

## Quiet searches

The links work the same for someone looking while still working. LinkedIn doesn't show their job searches or job alerts on their profile. Still, follow the quiet-search tips: personal device and account, outside work hours.

## When to stop

Stop sharing links once they've landed a job, or when they say "no more job links" (save "Daily job links: off" under "Preferences"). They can turn them back on any time.
