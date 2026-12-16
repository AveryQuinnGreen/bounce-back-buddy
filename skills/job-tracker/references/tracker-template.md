# Job tracker page

This is the Bounce Back Buddy tracker: one self-contained HTML page, with no outside scripts, fonts or tracking. To show it, make an HTML artifact from the code below, changing only the two values the job tracker skill names (`SETTINGS` and `SEED`). Keep everything else exactly as it is.

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Bounce Back Buddy job tracker</title>
<style>
  :root {
    --green: #2E5E4E; --green-soft: #E3EEE9; --lav: #ECE6F7; --lav-deep: #CFC3EC;
    --base: #FAF8F5; --card: #FFFFFF; --ink: #2B2B2B; --muted: #6B6B6B; --line: #E4E2DE;
    --amber: #B7791F; --amber-soft: #FDF3E1; --red: #B4413C; --red-soft: #FBE9E7;
  }
  * { box-sizing: border-box; }
  body { margin: 0; background: var(--base); color: var(--ink);
    font-family: Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
    font-size: 15px; line-height: 1.45; }
  .wrap { max-width: 1080px; margin: 0 auto; padding: 24px 18px 40px; }
  .hero { display: flex; gap: 18px; align-items: center; background: var(--green); color: #fff;
    border-radius: 20px; padding: 20px 22px; position: relative; overflow: hidden; }
  .hero::after { content: ""; position: absolute; right: -60px; top: -60px; width: 220px; height: 220px;
    border-radius: 50%; background: rgba(207,195,236,.18); }
  .buddy { width: 84px; height: 84px; flex: none; background: var(--base); border-radius: 50%; padding: 8px;
    animation: bob 3.2s ease-in-out infinite; position: relative; z-index: 1; }
  .buddy svg { width: 100%; height: 100%; display: block; }
  @keyframes bob { 0%,100% { transform: translateY(0) rotate(-2deg); } 50% { transform: translateY(-5px) rotate(2deg); } }
  .hero h1 { margin: 0 0 4px; font-size: 24px; letter-spacing: -.01em; }
  .bubble { display: inline-block; background: #fff; color: var(--ink); border-radius: 14px 14px 14px 4px;
    padding: 8px 12px; font-size: 14.5px; max-width: 560px; position: relative; z-index: 1; }
  .hero-text { position: relative; z-index: 1; }
  .stats { display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; margin: 16px 0; }
  .stat { background: var(--card); border: 1px solid var(--line); border-radius: 16px; padding: 14px 16px; }
  .stat .num { font-size: 30px; font-weight: 700; color: var(--green); letter-spacing: -.02em; }
  .stat .lbl { color: var(--muted); font-size: 13px; }
  .grid2 { display: grid; grid-template-columns: 1.1fr 1fr; gap: 12px; }
  .panel { background: var(--card); border: 1px solid var(--line); border-radius: 16px; padding: 16px 18px; margin-bottom: 12px; }
  .panel h2 { font-size: 15px; margin: 0 0 10px; display: flex; justify-content: space-between; align-items: baseline; }
  .panel h2 small { font-weight: 500; color: var(--muted); font-size: 13px; }
  .goal-row { display: flex; align-items: center; gap: 16px; }
  .ring { width: 96px; height: 96px; flex: none; }
  .ring circle { fill: none; stroke-width: 10; }
  .ring .track { stroke: var(--lav); }
  .ring .fill { stroke: var(--green); stroke-linecap: round; transition: stroke-dashoffset 1.1s ease; }
  .ring text { font-weight: 700; font-size: 20px; fill: var(--ink); }
  .weeks { display: flex; gap: 6px; align-items: flex-end; height: 56px; margin-top: 6px; }
  .wk { flex: 1; display: flex; flex-direction: column; align-items: center; gap: 3px; font-size: 11px; color: var(--muted); }
  .wk .bar { width: 100%; max-width: 30px; border-radius: 6px 6px 3px 3px; background: var(--lav-deep); min-height: 4px; transition: height .8s ease; }
  .wk .bar.hit { background: var(--green); }
  .streak { margin-top: 8px; font-size: 13.5px; }
  .streak b { color: var(--green); }
  .todo { list-style: none; margin: 0; padding: 0; }
  .todo li { display: flex; gap: 10px; align-items: flex-start; padding: 8px 0; border-top: 1px solid var(--line); }
  .todo li:first-child { border-top: 0; }
  .tag { font-size: 11.5px; font-weight: 600; border-radius: 999px; padding: 2px 9px; white-space: nowrap; }
  .t-late { background: var(--red-soft); color: var(--red); }
  .t-due { background: var(--amber-soft); color: var(--amber); }
  .t-soon { background: var(--lav); color: #4B3F72; }
  .t-ok { background: var(--green-soft); color: var(--green); }
  .empty { color: var(--muted); font-size: 14px; }
  .funnel { display: flex; gap: 6px; margin-bottom: 12px; }
  .fstep { flex: 1; text-align: center; padding: 9px 4px; border-radius: 10px; background: var(--lav); font-size: 12.5px; color: #4B3F72; }
  .fstep b { display: block; font-size: 20px; color: var(--ink); }
  .fstep.active { background: var(--green); color: #E3EEE9; }
  .fstep.active b { color: #fff; }
  .board { display: grid; grid-template-columns: repeat(4, 1fr); gap: 10px; }
  .col h3 { font-size: 13px; text-transform: uppercase; letter-spacing: .06em; color: var(--muted); margin: 0 0 8px; }
  .card { background: var(--base); border: 1px solid var(--line); border-radius: 12px; padding: 10px 11px; margin-bottom: 8px;
    animation: pop .4s ease both; }
  @keyframes pop { from { opacity: 0; transform: translateY(6px); } to { opacity: 1; transform: none; } }
  .card .co { font-weight: 650; }
  .card .ro { color: var(--muted); font-size: 13.5px; }
  .card .meta { display: flex; flex-wrap: wrap; gap: 5px; margin-top: 7px; }
  .fit-hi { background: var(--green); color: #fff; }
  .fit-mid { background: var(--lav-deep); color: #2B2B2B; }
  .fit-lo { background: var(--line); color: var(--muted); }
  .card a { color: var(--green); font-size: 13px; }
  .people { list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(2, 1fr); gap: 8px; }
  .person { background: var(--base); border: 1px solid var(--line); border-radius: 12px; padding: 10px 11px; animation: pop .4s ease both; }
  .person .nm { font-weight: 650; }
  .person .ti { color: var(--muted); font-size: 13.5px; }
  .person .why { font-size: 13.5px; margin-top: 4px; }
  .person .meta { display: flex; flex-wrap: wrap; gap: 5px; margin-top: 7px; }
  .person a { color: var(--green); font-size: 13px; }
  .closed { margin-top: 4px; }
  .closed summary { cursor: pointer; color: var(--muted); font-size: 13.5px; }
  .badges { display: grid; grid-template-columns: repeat(auto-fill, minmax(118px, 1fr)); gap: 8px; }
  .badge { border-radius: 14px; padding: 10px 8px; text-align: center; font-size: 12.5px; border: 1px dashed var(--line); color: var(--muted); }
  .badge .ic { font-size: 22px; display: block; filter: grayscale(1); opacity: .45; }
  .badge.got { border: 1px solid var(--lav-deep); background: var(--lav); color: var(--ink); font-weight: 600; }
  .badge.got .ic { filter: none; opacity: 1; animation: shine 1.2s ease; }
  @keyframes shine { 0% { transform: scale(.6); } 60% { transform: scale(1.2); } 100% { transform: scale(1); } }
  .foot { margin-top: 14px; font-size: 13.5px; color: var(--muted); text-align: center; }
  .foot code { background: var(--lav); color: var(--ink); padding: 1px 6px; border-radius: 6px; font-family: inherit; }
  #confetti { position: fixed; inset: 0; pointer-events: none; z-index: 9; }
  @media (max-width: 820px) { .stats { grid-template-columns: repeat(2, 1fr); } .grid2, .board, .people { grid-template-columns: 1fr; } }
  @media (prefers-reduced-motion: reduce) { *, *::before, *::after { animation: none !important; transition: none !important; } }
</style>
</head>
<body>
<canvas id="confetti"></canvas>
<div class="wrap">
  <section class="hero">
    <div class="buddy" aria-hidden="true"><svg viewBox="14 16 172 172"><path d="M40,82 Q45.0,56.0 58,30 Q76.0,46.0 86,62 Z" fill="#FFFFFF" stroke="#2B2B2B" stroke-width="5" stroke-linejoin="round"/><path d="M52.8,69.0 L59.5,42.6 L70.7,54.0 Z" fill="#CFC3EC" stroke="#CFC3EC" stroke-width="4" stroke-linejoin="round"/><path d="M114,62 Q124.0,46.0 142,30 Q155.0,56.0 160,82 Z" fill="#FFFFFF" stroke="#2B2B2B" stroke-width="5" stroke-linejoin="round"/><path d="M129.3,54.0 L140.5,42.6 L147.2,69.0 Z" fill="#CFC3EC" stroke="#CFC3EC" stroke-width="4" stroke-linejoin="round"/><ellipse cx="100.0" cy="112.0" rx="56.0" ry="48.0" fill="#2B2B2B" stroke="#2B2B2B" stroke-width="6" stroke-linejoin="round"/><circle cx="155.7" cy="116.8" r="15.0" fill="#2B2B2B" stroke="#2B2B2B" stroke-width="6" stroke-linejoin="round"/><circle cx="150.4" cy="132.8" r="16.1" fill="#2B2B2B" stroke="#2B2B2B" stroke-width="6" stroke-linejoin="round"/><circle cx="139.1" cy="146.4" r="13.5" fill="#2B2B2B" stroke="#2B2B2B" stroke-width="6" stroke-linejoin="round"/><circle cx="123.0" cy="155.8" r="15.9" fill="#2B2B2B" stroke="#2B2B2B" stroke-width="6" stroke-linejoin="round"/><circle cx="104.2" cy="159.9" r="15.3" fill="#2B2B2B" stroke="#2B2B2B" stroke-width="6" stroke-linejoin="round"/><circle cx="84.8" cy="158.2" r="13.7" fill="#2B2B2B" stroke="#2B2B2B" stroke-width="6" stroke-linejoin="round"/><circle cx="67.3" cy="151.0" r="16.4" fill="#2B2B2B" stroke="#2B2B2B" stroke-width="6" stroke-linejoin="round"/><circle cx="53.7" cy="139.0" r="14.4" fill="#2B2B2B" stroke="#2B2B2B" stroke-width="6" stroke-linejoin="round"/><circle cx="45.7" cy="123.8" r="14.3" fill="#2B2B2B" stroke="#2B2B2B" stroke-width="6" stroke-linejoin="round"/><circle cx="44.3" cy="107.2" r="16.4" fill="#2B2B2B" stroke="#2B2B2B" stroke-width="6" stroke-linejoin="round"/><circle cx="49.6" cy="91.2" r="13.7" fill="#2B2B2B" stroke="#2B2B2B" stroke-width="6" stroke-linejoin="round"/><circle cx="60.9" cy="77.6" r="15.2" fill="#2B2B2B" stroke="#2B2B2B" stroke-width="6" stroke-linejoin="round"/><circle cx="77.0" cy="68.2" r="15.9" fill="#2B2B2B" stroke="#2B2B2B" stroke-width="6" stroke-linejoin="round"/><circle cx="95.8" cy="64.1" r="13.5" fill="#2B2B2B" stroke="#2B2B2B" stroke-width="6" stroke-linejoin="round"/><circle cx="115.2" cy="65.8" r="16.1" fill="#2B2B2B" stroke="#2B2B2B" stroke-width="6" stroke-linejoin="round"/><circle cx="132.7" cy="73.0" r="15.1" fill="#2B2B2B" stroke="#2B2B2B" stroke-width="6" stroke-linejoin="round"/><circle cx="146.3" cy="85.0" r="13.8" fill="#2B2B2B" stroke="#2B2B2B" stroke-width="6" stroke-linejoin="round"/><circle cx="154.3" cy="100.2" r="16.5" fill="#2B2B2B" stroke="#2B2B2B" stroke-width="6" stroke-linejoin="round"/><ellipse cx="100.0" cy="112.0" rx="56.0" ry="48.0" fill="#FFFFFF"/><circle cx="155.7" cy="116.8" r="15.0" fill="#FFFFFF"/><circle cx="150.4" cy="132.8" r="16.1" fill="#FFFFFF"/><circle cx="139.1" cy="146.4" r="13.5" fill="#FFFFFF"/><circle cx="123.0" cy="155.8" r="15.9" fill="#FFFFFF"/><circle cx="104.2" cy="159.9" r="15.3" fill="#FFFFFF"/><circle cx="84.8" cy="158.2" r="13.7" fill="#FFFFFF"/><circle cx="67.3" cy="151.0" r="16.4" fill="#FFFFFF"/><circle cx="53.7" cy="139.0" r="14.4" fill="#FFFFFF"/><circle cx="45.7" cy="123.8" r="14.3" fill="#FFFFFF"/><circle cx="44.3" cy="107.2" r="16.4" fill="#FFFFFF"/><circle cx="49.6" cy="91.2" r="13.7" fill="#FFFFFF"/><circle cx="60.9" cy="77.6" r="15.2" fill="#FFFFFF"/><circle cx="77.0" cy="68.2" r="15.9" fill="#FFFFFF"/><circle cx="95.8" cy="64.1" r="13.5" fill="#FFFFFF"/><circle cx="115.2" cy="65.8" r="16.1" fill="#FFFFFF"/><circle cx="132.7" cy="73.0" r="15.1" fill="#FFFFFF"/><circle cx="146.3" cy="85.0" r="13.8" fill="#FFFFFF"/><circle cx="154.3" cy="100.2" r="16.5" fill="#FFFFFF"/><ellipse cx="78.0" cy="108.0" rx="7.5" ry="9.0" fill="#2B2B2B"/><circle cx="80.6" cy="104.8" r="2.8" fill="#FFFFFF"/><ellipse cx="72.0" cy="123.0" rx="7.0" ry="4.5" fill="#CFC3EC" opacity="0.9"/><ellipse cx="122.0" cy="108.0" rx="7.5" ry="9.0" fill="#2B2B2B"/><circle cx="124.6" cy="104.8" r="2.8" fill="#FFFFFF"/><ellipse cx="128.0" cy="123.0" rx="7.0" ry="4.5" fill="#CFC3EC" opacity="0.9"/><path d="M93.0,120.0 Q100.0,116.0 107.0,120.0 Q105.0,127.0 100.0,128.0 Q95.0,127.0 93.0,120.0 Z" fill="#2B2B2B"/><path d="M95.0,133.0 Q95.0,144.0 100.0,144.0 Q105.0,144.0 105.0,133.0 Z" fill="#E9A8B8" stroke="#2B2B2B" stroke-width="2.4" stroke-linejoin="round"/><path d="M89.0,130.0 Q94.0,136.0 100.0,130.0 Q106.0,136.0 111.0,130.0" fill="none" stroke="#2B2B2B" stroke-width="3.0" stroke-linecap="round" stroke-linejoin="round"/><line x1="100.0" y1="127.0" x2="100.0" y2="131.0" stroke="#2B2B2B" stroke-width="3.0" stroke-linecap="round"/></svg></div>
    <div class="hero-text">
      <h1 id="hello">Your job search</h1>
      <div class="bubble" id="buddySays"></div>
    </div>
  </section>

  <section class="stats" id="stats"></section>

  <div class="grid2">
    <section class="panel">
      <h2>This week <small id="goalNote"></small></h2>
      <div class="goal-row">
        <svg class="ring" viewBox="0 0 100 100" aria-hidden="true">
          <circle class="track" cx="50" cy="50" r="42"></circle>
          <circle class="fill" id="ringFill" cx="50" cy="50" r="42" stroke-dasharray="263.9" stroke-dashoffset="263.9" transform="rotate(-90 50 50)"></circle>
          <text id="ringText" x="50" y="57" text-anchor="middle">0</text>
        </svg>
        <div style="flex:1">
          <div class="weeks" id="weeks"></div>
          <div class="streak" id="streak"></div>
        </div>
      </div>
    </section>
    <section class="panel">
      <h2>Up next <small id="todoCount"></small></h2>
      <ul class="todo" id="todo"></ul>
    </section>
  </div>

  <section class="panel">
    <h2>Your pipeline <small id="pipeNote"></small></h2>
    <div class="funnel" id="funnel"></div>
    <div class="board" id="board"></div>
    <details class="closed" id="closedWrap"><summary id="closedSum"></summary><div id="closedList"></div></details>
  </section>

  <section class="panel" id="peopleWrap">
    <h2>Your people <small id="peopleNote"></small></h2>
    <div class="funnel" id="peopleFunnel"></div>
    <ul class="people" id="people"></ul>
  </section>

  <section class="panel">
    <h2>Milestones <small id="badgeNote"></small></h2>
    <div class="badges" id="badges"></div>
  </section>

  <p class="foot">This page updates when you talk to Claude. Just say things like <code>I applied to Acme</code>, <code>I have an interview Thursday</code> or <code>I sent my thank-you note</code> or <code>I messaged Sam</code>.<br><span id="updated"></span></p>
</div>

<script>
const SEED = /*BBB_SEED_START*/{"updatedAt": 0, "applications": [], "outreach": []}/*BBB_SEED_END*/;
const SETTINGS = /*BBB_SETTINGS_START*/{"name": "", "thankYouNotes": true, "weeklyGoal": 5}/*BBB_SETTINGS_END*/;

(function () {
  const apps = Array.isArray(SEED.applications) ? SEED.applications : [];
  const people = Array.isArray(SEED.outreach) ? SEED.outreach : [];
  const PSTAT = ["To reach out", "Sent", "Replied", "Meeting set", "Closed"];
  const pstat = (p) => PSTAT.includes(p.status) ? p.status : "To reach out";
  const goal = Math.max(1, Number(SETTINGS.weeklyGoal) || 5);
  const thanks = SETTINGS.thankYouNotes !== false;
  const now = new Date();
  const DAY = 86400000;
  const byId = (id) => document.getElementById(id);
  // Turns any text into safe page text.
  const esc = (v) => { const box = document.createElement("div"); box.textContent = String(v == null ? "" : v); return box.innerHTML; };
  // Keeps only ordinary web links with no quotes, brackets or spaces.
  const safeUrl = (u) => {
    const text = String(u || "");
    if (['"', "'", "<", ">", " "].some((ch) => text.includes(ch))) return "";
    try { const p = new URL(text).protocol; return p === "http:" || p === "https:" ? text : ""; } catch (e) { return ""; }
  };
  // Reads "YYYY-MM-DD" and "YYYY-MM-DDTHH:MM" dates as local time.
  const nums = (parts) => parts.map(Number);
  const okNums = (list) => list.every((n) => Number.isInteger(n));
  const day = (s) => { const t = String(s || ""); if (t.length < 10) return null;
    const [y, mo, d] = nums(t.slice(0, 10).split("-")); return okNums([y, mo, d]) ? new Date(y, mo - 1, d) : null; };
  const when = (s) => { const t = String(s || ""); const base = day(t); if (!base || t.charAt(10) !== "T") return base;
    const [h, mi] = nums(t.slice(11, 16).split(":")); return okNums([h, mi]) ? new Date(base.getFullYear(), base.getMonth(), base.getDate(), h, mi) : base; };
  const today = new Date(now.getFullYear(), now.getMonth(), now.getDate());
  const fmt = (d) => d ? d.toLocaleDateString(undefined, { month: "short", day: "numeric" }) : "";
  const fmtT = (d) => d ? d.toLocaleString(undefined, { weekday: "short", month: "short", day: "numeric", hour: "numeric", minute: "2-digit" }) : "";
  const weekStart = (d) => { const x = new Date(d.getFullYear(), d.getMonth(), d.getDate()); const off = (x.getDay() + 6) % 7; x.setDate(x.getDate() - off); return x; };
  const STAGES = ["Saved", "Applied", "Interviewing", "Offer", "Closed"];
  const stageOf = (a) => STAGES.includes(a.stage) ? a.stage : "Saved";

  const applied = apps.filter((a) => day(a.dateApplied) || ["Applied", "Interviewing", "Offer"].includes(stageOf(a)));
  const allIv = [];
  apps.forEach((a) => (Array.isArray(a.interviews) ? a.interviews : []).forEach((iv) => allIv.push({ a, iv, t: when(iv.when) })));
  const pastIv = allIv.filter((x) => x.t && x.t <= now);
  const offers = apps.filter((a) => stageOf(a) === "Offer");
  const thanksSent = allIv.filter((x) => x.iv.thankYouSent).length;

  // Hello and stats
  const name = String(SETTINGS.name || "").trim();
  byId("hello").textContent = name ? "Hey " + name + ", here's your search" : "Here's your job search";
  const interviewingNow = apps.filter((a) => stageOf(a) === "Interviewing").length;
  const responses = applied.filter((a) => ["Interviewing", "Offer"].includes(stageOf(a)) || (a.interviews || []).length).length;
  const stats = [
    ["Applied", applied.length], ["Interviews", allIv.length], ["In progress", interviewingNow], ["Offers", offers.length]
  ];
  byId("stats").innerHTML = stats.map(([l, n]) => '<div class="stat"><div class="num" data-n="' + n + '">0</div><div class="lbl">' + l + "</div></div>").join("");

  // This week
  const ws = weekStart(today);
  const weeks = [];
  for (let i = 5; i >= 0; i--) { const s = new Date(ws); s.setDate(s.getDate() - 7 * i); const e = new Date(s); e.setDate(e.getDate() + 7);
    weeks.push({ s, n: applied.filter((a) => { const d = day(a.dateApplied); return d && d >= s && d < e; }).length }); }
  const thisWeek = weeks[weeks.length - 1].n;
  const pct = Math.min(1, thisWeek / goal);
  byId("ringText").textContent = thisWeek + "/" + goal;
  byId("goalNote").textContent = "goal: " + goal + " applications";
  const maxN = Math.max(goal, ...weeks.map((w) => w.n), 1);
  byId("weeks").innerHTML = weeks.map((w, i) => '<div class="wk"><div class="bar' + (w.n >= goal ? " hit" : "") + '" data-h="' + Math.round(48 * w.n / maxN) + '" style="height:4px" title="' + w.n + ' applied"></div>' + (i === weeks.length - 1 ? "now" : esc(fmt(w.s))) + "</div>").join("");
  let streak = 0;
  for (let i = weeks.length - 1; i >= 0; i--) { if (weeks[i].n >= goal) streak++; else if (i === weeks.length - 1) continue; else break; }
  byId("streak").innerHTML = streak > 0 ? "Goal streak: <b>" + streak + " week" + (streak > 1 ? "s" : "") + "</b>. Keep it rolling!" :
    (thisWeek >= goal ? "Goal hit this week!" : "<b>" + (goal - thisWeek) + "</b> more to hit this week's goal.");

  // Up next
  const todo = [];
  if (thanks) pastIv.filter((x) => !x.iv.thankYouSent).forEach((x) => {
    const late = now - x.t > DAY;
    todo.push({ rank: late ? 0 : 1, tag: late ? ["t-late", "Thank-you late"] : ["t-due", "Thank-you due"], text: "Note to " + (x.iv.with || "your interviewer") + " at " + x.a.company });
  });
  apps.forEach((a) => { const f = day(a.nextFollowUp); if (f && f <= today && ["Applied", "Interviewing"].includes(stageOf(a)))
    todo.push({ rank: 2, tag: ["t-due", f < today ? "Follow-up overdue" : "Follow up today"], text: (a.role ? a.role + " at " : "") + a.company }); });
  allIv.filter((x) => x.t && x.t > now && x.t - now < 14 * DAY).sort((p, q) => p.t - q.t).forEach((x) =>
    todo.push({ rank: 3, tag: ["t-soon", "Interview"], text: fmtT(x.t) + ", " + x.a.company + (x.iv.round ? " (" + x.iv.round + ")" : "") }));
  apps.forEach((a) => { const d = day(a.dateApplied); if (d && stageOf(a) === "Applied" && today - d > 21 * DAY && !(a.interviews || []).length)
    todo.push({ rank: 4, tag: ["t-ok", "Quiet 3+ weeks"], text: a.company + ": one last follow-up, then let it go" }); });
  people.forEach((p) => { const f = day(p.nextFollowUp); if (f && f <= today && pstat(p) === "Sent")
    todo.push({ rank: 2, tag: ["t-due", f < today ? "Nudge overdue" : "Nudge today"], text: "Friendly follow-up to " + (p.name || "a contact") }); });
  const toReach = people.filter((p) => pstat(p) === "To reach out");
  if (toReach.length) todo.push({ rank: 5, tag: ["t-soon", "Reach out"], text: toReach.length + (toReach.length > 1 ? " people are" : " person is") + " waiting for your note. Ask Claude for a draft." });
  todo.sort((p, q) => p.rank - q.rank);
  byId("todoCount").textContent = todo.length ? todo.length + " thing" + (todo.length > 1 ? "s" : "") : "";
  byId("todo").innerHTML = todo.length ? todo.slice(0, 8).map((t) => '<li><span class="tag ' + t.tag[0] + '">' + t.tag[1] + "</span><span>" + esc(t.text) + "</span></li>").join("") :
    '<li class="empty">Nothing due. Nice and tidy.</li>';

  // Pipeline
  const counts = {}; STAGES.forEach((s) => counts[s] = apps.filter((a) => stageOf(a) === s).length);
  byId("funnel").innerHTML = STAGES.slice(0, 4).map((s) => '<div class="fstep' + (counts[s] ? " active" : "") + '"><b>' + counts[s] + "</b>" + s + "</div>").join("");
  byId("pipeNote").textContent = applied.length ? responses + " of " + applied.length + " got a response" : "";
  const card = (a, i) => {
    const fit = a.fit === "" || a.fit == null ? null : Number(a.fit);
    const fitTag = fit == null || isNaN(fit) ? "" : '<span class="tag ' + (fit >= 80 ? "fit-hi" : fit >= 60 ? "fit-mid" : "fit-lo") + '">Fit ' + fit + "</span>";
    const d = day(a.dateApplied), f = day(a.nextFollowUp);
    const fu = f && ["Applied", "Interviewing"].includes(stageOf(a)) ? '<span class="tag ' + (f <= today ? "t-due" : "t-ok") + '">Follow up ' + esc(fmt(f)) + "</span>" : "";
    const link = safeUrl(a.link) ? ' <a href="' + safeUrl(a.link) + '" target="_blank" rel="noopener noreferrer">posting</a>' : "";
    return '<div class="card" style="animation-delay:' + (i * 40) + 'ms"><div class="co">' + esc(a.company || "Company") + "</div>" +
      '<div class="ro">' + esc(a.role) + link + "</div>" +
      '<div class="meta">' + fitTag + (d ? '<span class="tag t-soon">Applied ' + esc(fmt(d)) + "</span>" : "") + fu + "</div></div>";
  };
  byId("board").innerHTML = STAGES.slice(0, 4).map((s) => {
    const list = apps.filter((a) => stageOf(a) === s);
    return '<div class="col"><h3>' + s + " · " + list.length + "</h3>" + (list.length ? list.map(card).join("") : '<div class="empty">Nothing here yet</div>') + "</div>";
  }).join("");
  const closed = apps.filter((a) => stageOf(a) === "Closed");
  if (closed.length) { byId("closedSum").textContent = "Closed (" + closed.length + "): every no gets you closer to a yes"; byId("closedList").innerHTML = closed.map(card).join(""); }
  else byId("closedWrap").style.display = "none";

  // Your people
  if (!people.length) byId("peopleWrap").style.display = "none";
  else {
    const pc = {}; PSTAT.forEach((s) => pc[s] = people.filter((p) => pstat(p) === s).length);
    const reached = people.length - pc["To reach out"];
    byId("peopleNote").textContent = reached + " of " + people.length + " reached";
    byId("peopleFunnel").innerHTML = PSTAT.slice(0, 4).map((s) => '<div class="fstep' + (pc[s] ? " active" : "") + '"><b>' + pc[s] + "</b>" + s + "</div>").join("");
    const order = { "Meeting set": 0, "Replied": 1, "Sent": 2, "To reach out": 3, "Closed": 4 };
    const tagFor = { "To reach out": "t-soon", "Sent": "t-ok", "Replied": "fit-mid", "Meeting set": "fit-hi", "Closed": "fit-lo" };
    byId("people").innerHTML = people.slice().sort((p, q) => order[pstat(p)] - order[pstat(q)]).map((p, i) => {
      const f = day(p.nextFollowUp);
      const fu = f && pstat(p) === "Sent" ? '<span class="tag ' + (f <= today ? "t-due" : "t-ok") + '">Nudge ' + esc(fmt(f)) + "</span>" : "";
      const link = safeUrl(p.link) ? ' <a href="' + safeUrl(p.link) + '" target="_blank" rel="noopener noreferrer">profile</a>' : "";
      const sub = [p.title, p.company].filter(Boolean).join(", ");
      return '<li class="person" style="animation-delay:' + (i * 40) + 'ms"><div class="nm">' + esc(p.name || "Someone") + link + "</div>" +
        (sub ? '<div class="ti">' + esc(sub) + "</div>" : "") + (p.why ? '<div class="why">' + esc(p.why) + "</div>" : "") +
        '<div class="meta"><span class="tag ' + tagFor[pstat(p)] + '">' + esc(pstat(p)) + "</span>" + fu + "</div></li>";
    }).join("");
  }
  const sentPeople = people.filter((p) => ["Sent", "Replied", "Meeting set"].includes(pstat(p)) || (pstat(p) === "Closed" && p.sentOn)).length;
  const chats = people.filter((p) => pstat(p) === "Meeting set").length;

  // Milestones
  const B = [
    ["👋", "First reconnect", sentPeople >= 1], ["☕", "First coffee chat", chats >= 1],
    ["🚀", "First application", applied.length >= 1], ["🔥", "5 applications", applied.length >= 5],
    ["💪", "10 applications", applied.length >= 10], ["🏔️", "25 applications", applied.length >= 25],
    ["🎤", "First interview", allIv.length >= 1], ["⭐", "Goal week", weeks.some((w) => w.n >= goal)],
    ["💌", "3 thank-you notes", thanksSent >= 3], ["🏆", "First offer", offers.length >= 1]
  ].filter((b) => thanks || b[1] !== "3 thank-you notes");
  const got = B.filter((b) => b[2]).length;
  byId("badgeNote").textContent = got + " of " + B.length;
  byId("badges").innerHTML = B.map((b) => '<div class="badge' + (b[2] ? " got" : "") + '"><span class="ic">' + b[0] + "</span>" + b[1] + "</div>").join("");

  // What Buddy says
  let say;
  const late = todo.filter((t) => t.rank === 0).length;
  if (!apps.length && toReach.length) say = "Start with your people: " + toReach.length + " reconnect note" + (toReach.length > 1 ? "s are" : " is") + " waiting. Ask Claude for a draft!";
  else if (!apps.length && people.length) say = "You're reaching out, love it. Tell Claude when someone replies.";
  else if (!apps.length) say = "Your tracker's ready! Tell Claude about your first application and I'll start cheering.";
  else if (offers.length) say = "An offer! You did the work and it paid off. So proud of you.";
  else if (late) say = "A thank-you note is waiting. Ask Claude to draft it, it takes a minute.";
  else if (thisWeek >= goal) say = "Goal crushed this week. Look at you go!";
  else if (interviewingNow) say = "You've got interviews going. Want practice? Ask Claude to prep you.";
  else if (applied.length) say = (goal - thisWeek) + " more application" + (goal - thisWeek > 1 ? "s" : "") + " to hit this week's goal. You've got this.";
  else say = "Some great jobs saved. Ready to send the first one?";
  byId("buddySays").textContent = say;
  if (SEED.updatedAt) byId("updated").textContent = "Last updated " + new Date(SEED.updatedAt).toLocaleString();

  // Motion
  const reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  requestAnimationFrame(() => {
    byId("ringFill").setAttribute("stroke-dashoffset", String(263.9 * (1 - pct)));
    document.querySelectorAll(".wk .bar").forEach((b) => b.style.height = Math.max(4, +b.dataset.h) + "px");
  });
  document.querySelectorAll(".stat .num").forEach((el) => {
    const n = +el.dataset.n; if (reduce || n === 0) { el.textContent = n; return; }
    const t0 = performance.now(); const step = (t) => { const k = Math.min(1, (t - t0) / 900); el.textContent = Math.round(n * (1 - Math.pow(1 - k, 3))); if (k < 1) requestAnimationFrame(step); };
    requestAnimationFrame(step);
  });
  if (offers.length && !reduce) confetti();
  function confetti() {
    const c = byId("confetti"), x = c.getContext("2d"); if (!x) return;
    c.width = innerWidth; c.height = innerHeight;
    const cols = ["#2E5E4E", "#CFC3EC", "#ECE6F7", "#FFFFFF", "#7FA89A"];
    const ps = Array.from({ length: 140 }, () => ({ x: Math.random() * c.width, y: -20 - Math.random() * c.height * .5, r: 4 + Math.random() * 5,
      vx: -1.5 + Math.random() * 3, vy: 2 + Math.random() * 3, a: Math.random() * 6, va: -.2 + Math.random() * .4, col: cols[Math.floor(Math.random() * cols.length)] }));
    const t0 = performance.now();
    (function frame(t) { x.clearRect(0, 0, c.width, c.height);
      ps.forEach((p) => { p.x += p.vx; p.y += p.vy; p.a += p.va; x.save(); x.translate(p.x, p.y); x.rotate(p.a); x.fillStyle = p.col; x.fillRect(-p.r, -p.r / 2, p.r * 2, p.r); x.restore(); });
      if (t - t0 < 3500) requestAnimationFrame(frame); else x.clearRect(0, 0, c.width, c.height); })(t0);
  }
})();
</script>
</body>
</html>
```
