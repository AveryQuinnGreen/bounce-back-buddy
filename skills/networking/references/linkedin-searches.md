# LinkedIn search links

Ready-made LinkedIn searches that show only the person's own connections, with current titles and companies. Post them right in the chat as clickable links, never inside a doc or file. They open each one while signed in to LinkedIn, then upload a screenshot of each results page (or paste the text). Nothing here signs in to, scrapes or messages anyone on LinkedIn.

Swap in their field or a company name where shown. Spaces become `%20`, and `&` in a company name becomes `%26`.

## Piece 1: people already in their network

- **Senior people (1st connections):**
  `https://www.linkedin.com/search/results/people/?keywords=%28director%20OR%20VP%20OR%20%22vice%20president%22%20OR%20%22managing%20director%22%20OR%20%22head%20of%22%20OR%20founder%20OR%20partner%29&network=%5B%22F%22%5D&origin=FACETED_SEARCH`
  To narrow it to their field, add `%20AND%20marketing` (or their field) right before `&network`.
- **Hiring posts from 1st connections, past month:**
  `https://www.linkedin.com/search/results/content/?keywords=hiring&postedBy=%5B%22first%22%5D&datePosted=%22past-month%22&sortBy=%22date_posted%22&origin=FACETED_SEARCH`
- **Recruiters (1st connections):**
  `https://www.linkedin.com/search/results/people/?keywords=%28recruiter%20OR%20%22talent%20acquisition%22%20OR%20%22talent%20partner%22%20OR%20sourcer%29&network=%5B%22F%22%5D&origin=FACETED_SEARCH`

## Piece 2: target companies

- **People they know there (1st):** `https://www.linkedin.com/search/results/people/?keywords=COMPANY&network=%5B%22F%22%5D&origin=FACETED_SEARCH`
- **Friends of friends there (2nd):** `https://www.linkedin.com/search/results/people/?keywords=COMPANY&network=%5B%22S%22%5D&origin=FACETED_SEARCH`

Tell them to add the **Current company** filter on the results page, so they only see people who work there now.

## If a link doesn't apply the filters

LinkedIn changes its search pages from time to time. If the results aren't filtered, they can set it up by hand:

1. Type the words into LinkedIn's search bar (for example `director OR VP OR "head of"`, `recruiter`, `hiring` or the company name) and press Enter.
2. Choose **People** (or **Posts** for the hiring search) at the top.
3. People searches: set **Connections** to **1st** (or **2nd** for introductions). For a company, also set **Current company**.
4. Posts: open **All filters**, set **From** or **Posted by** to **1st connections**, and **Date posted** to **Past month**.
