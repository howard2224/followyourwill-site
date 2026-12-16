# Gate Zero Website — Completion Spec

TEST planning document. Written by Training Warden, 2026-12-16 (CT), gate order GZ-2026-12-16-0012.
Scope: only the Gate Zero pages in howard2224/followyourwill-site, folder \`gate-zero/\`:
Home \`/gate-zero/\`, Mission \`/gate-zero/mission/\`, Roster \`/gate-zero/roster/\`. The Contact Us tab goes to \`/contact/\`.
Baseline: PR 8 branch \`training-warden/gz-site-plain-names\` at 9262030. This branch \`training-warden/gz-site-complete\` starts there.
Nothing here is live. Only Will merges in this repo, because a merge to main publishes to followyourwill.com.

## The brief (Will, 2026-12-16)

- Finish the Gate Zero website "to a very high level".
- Quality bar: "at least the level of" the ClickFunnels page Will sent. The link is not available, so this spec uses a high-converting funnel standard: a strong hero and a clear offer, a step-by-step flow, proof and credibility, one clear call to action per page that leads to Contact Us, a polished visual design, fast loading, and good on phones.
- Framing: explain Gate Zero as an **agent skills harness**, as a clear funnel:
  **order in → the gate routes it → the required skills load → the program does the work → checks and verification before anything ships**, with Will merging and deploying.
- Pricing: "Make the prices make sense for an agent skills harness." Every proposed price is labeled **PROPOSED** until Will approves it. The call to action stays the contact route. No checkout or payment links.

## How Devi works each lesson (read before lesson 1)

- Devi has no git sign-in and cannot push. For each lesson she replies in chat with the **exact change**: either the full new file content, or a patch written as "find this exact text / replace with this exact text" pairs. The operator applies it on this branch.
- Only files under \`gate-zero/\` may change. \`contact/\`, \`checkout/\`, \`sitemap.xml\`, \`team/\` and the rest of the site are out of scope.
- Do not delete files. Unreferenced images stay where they are.
- Standing copy: Will ordered "colors and copy unchanged" in the 2026-12-08 restyle, and the 2026-12-10 "full copy retype". New sections may be added. Existing sentences change only where this spec says so, and those changes are listed for Will.
- Plain words. No persona or mythic names for programs. Agents keep their own names. The news program is **Unhidden News**. \`python3 gate-zero/tests/test_plain_names.py\` must still print \`RESULT: OK\`.
- No invented facts, numbers, testimonials, customer names or results. Every claim about how Gate Zero works must trace to a quoted line in "Facts of record" below.
- Features and selling points: **[from Feature Value Appraisal]** — fill in from the separate appraisal when it lands. Until then, use only the facts of record below.
- After each lesson the operator runs:
  \`python3 gate-zero/tests/test_site_complete.py\` and \`python3 gate-zero/tests/test_plain_names.py\`.
  A lesson passes only when its own checks pass and no check that passed before now fails. No advancing on a fail.
- Nothing depends on Devi's memory. Each lesson message repeats the file names and the checks for that lesson.

## Facts of record (quote these; invent nothing)

From howard2224/gate-zero main at abdfbca:

- \`docs/GATE-ZERO-PRIMER.md\`: "Every request goes through one gate first. The gate files a ledger row, picks the desk and skill for the words, and hands back the brief. The gate calls no model: you do the thinking, on your own credits, after you read the brief. Nothing is trusted unless it went through the gate and is in the signed ledger."
- \`docs/GATE-ZERO-PRIMER.md\`: "each desk a program of skills".
- \`gatezero/REQUIRED-SKILLS-NOTE.md\`: "The picker still fires one program per job part. Beside it, gatezero/required_skills.py builds the job's **required_skills** from four places". And: "Every brief the gate hands out ends with a short section: the required skills (each with why), the core rules and the on-demand rules this job called for."
- \`gatezero/REQUIRED-SKILLS-NOTE.md\`: "The report carries \`"skills_used"\`" and "\`python3 -m gatezero.full_skill_check report.json gate_answer.json\` fails a report that leaves any required skill out".
- \`gatezero/REQUIRED-SKILLS-NOTE.md\`: "Only after the gate is deployed (Railway). Until then the live gate hands out the old briefs." So do not claim required skills are live for customers.
- \`gatezero/rule_tiers.json\` core lines (status PROPOSED): "Gate first: route the person's words, then work from the brief." "No fabrication: invent nothing; quote what you cite." "Ask before you send, post, spend or delete; outside messages stay drafts." "Approve anything irreversible first." "Never type or print a key, token or password."
- Programs: \`programs/verification\` job "a fact check of the work"; \`programs/auditor\` job "an audit or risk check"; \`programs/external-verification\` job "an external double check of every program against its own internal verification"; \`programs/news\` role "Unhidden News".
- \`sales/2026-12-07-decisions.md\` (Will, Dec 7, 2026): "1. The old tiers ($1,500/mo, $500 per extra member) are rejected." "2. Monthly shell subscriptions." "3. Three offerings: shell rental, single-job specialized agents, and a hands-off job service." "4. A $250 anchor." "7. Pricing amounts beyond the $250 anchor are not decided yet."
- \`sales/2026-12-04-findings.md\`: "The monthly price and the price of a second Super Agent are still placeholders in the kit. Do not quote either one."
- \`library/concepts/source-shell-plan.md\`: "Gate Zero learns from harvest patterns and never reads customer chats." Also: "**Not in the repo today:** any customer-run harvest, any shared source shell, ..." So do not sell harvests or the shared shell as available.
- Pricing law (Will, 2026-11-23, quoted in \`gate0_wiring/blueprint-entries.json\`): "easy round numbers a buyer can do in his head".
- Standing rule (\`core/standing_patches.json\`): "The CTA never stands without the $250 credited-in-full line adjacent."

From howard2224/followyourwill-site:

- \`README.md\`: "Merging the pull request into \`main\` is the go-live. Only Will merges."
- \`contact/index.html\` line 76: "One sitting where we map how your business runs, and you keep the Workflow Map either way. $250, credited in full toward any build. Tell us a little about your business, and we will set up the sitting."
- \`contact/index.html\`: "Write to will@followyourwill.com to start your Workflow Map, ask a question, or get unstuck."
- Commit 6f3ffde, 2026-11-23: "Close the preview checkout route: the page is replaced with a redirect to /contact/". Note: the live \`/checkout/\` page still serves a Stripe **test** link (\`buy.stripe.com/test_...\`). It is outside \`gate-zero/\`, so it is out of scope here, but it is flagged for Will below.
- Commit 29bf4ae, 2026-12-03: "Remove 'The close' footer section from the Gate Zero pages (Will's order, 2026-12-03 ...)". The removed footer held \`<a href="mailto:will@followyourwill.com">will@followyourwill.com</a>\`. Do not restore that footer.
- Mission of record (Will, 2026-12-03): "Gate Zero exists to give the owner of an owner-operated business the reach of a whole business in one agent, so the work the owner carries alone at night gets carried, with proof, and the owner approves anything that cannot be taken back." The Mission page carries it word for word. Keep it.
- Roster: \`TREE.md\` says the roster page was built from the divided roster of record, "eight divisions ... 33 desks", and "The seven gap programs of the record (Cross-Post Audit, Lore, Packaging, Planner, Prompt Tuner, Music, Dispatch) stand at no desk on the record and stand nowhere on the page". The page today has 8 divisions and 33 desks. Do not add desks without Will.

## Gap list (baseline, quoted verbatim, with file and line)

1. **No call to action on any Gate Zero page.** No page has a button or link to start. The only contact route is the tab \`<a href="/contact/">Contact Us</a>\`.
2. **The copy points to an address that is not on the page.** \`gate-zero/index.html\` line 461: "Questions reach him at the address at the foot of this page." Line 494: "When you are ready to talk about one for your business, the address is at the foot of this page." Line 555 repeats line 494 in the structured data. The page ends at \`</main>\` (line 503) with no footer, because Will removed it on 2026-12-03.
3. **Broken section references.** Line 408: "Work shown with proof, every job, as section 4 describes." Line 474 and line 515: "One complete AI agent that carries the jobs of a whole business, as section 7 describes." The page shows no section numbers.
4. **Awkward sentence.** Line 490 and line 547: "The agent that only makes the mistake once."
5. **Not framed as an agent skills harness.** The words "harness" and "gate" do not appear in the visible text of any Gate Zero page. There is no "how the harness works" flow (order in → gate routes → required skills load → program works → checks before anything ships).
6. **Mission page share tags and canonical point at Home.** \`gate-zero/mission/index.html\` line 230: \`<meta property="og:title" content="Gate Zero: Product Page">\`; line 231: \`<meta name="twitter:title" content="Gate Zero: Product Page">\`; line 234: \`<meta property="og:url" content="https://followyourwill.com/gate-zero/">\`; line 236: \`<link rel="canonical" href="https://followyourwill.com/gate-zero/">\`. Line 229: og:description is "One Super Agent that carries the work of a whole business." while the page's own description is the mission sentence.
7. **Fonts differ.** Home loads Newsreader and Libre Franklin (line 26). Mission (line 12) and Roster (line 12) load \`family=Inter:wght@400;600;700&family=Playfair+Display\`. The masthead also differs: Home stacks a large mark over a large name; Mission and Roster use a small mark beside the name, plus fixed side rails (\`body::before, body::after\`).
8. **Dead code on Mission and Roster.** Both carry the unused Follow Your Will tab bar style block (\`<!-- fyw-tabs-style:start -->\` to \`<!-- fyw-tabs-style:end -->\`, Mission lines 237–298, Roster lines 138–199) although no \`fyw-\` element is on the page. Mission also carries unused product-page styles (38 styled classes never used in its markup) and unused hero-plate rules (lines 190–212).
9. **Heavy image.** \`gate-zero/index.html\` line 459 loads \`/gate-zero/gate-zero-room-art-v1.png\` at 2,472,780 bytes, with no \`loading="lazy"\`. A WebP copy at quality 82 is 160,018 bytes.
10. **Roster naming leftover after PR 8.** \`gate-zero/roster/index.html\` line 393: \`<h2 id="div-6-h">News</h2>\`; line 401: \`<span class="role-name">News</span>\`, under line 399 \`<h3>Unhidden News</h3>\`. Needs Will's word.
11. **No prices, and the FAQ says so on purpose.** Line 498: "No price stands on this page, on purpose. The cost depends on the business it is built for, so it gets set in a talk, not printed here." A pricing section needs Will's ruling (see Pricing).
12. **Keyboard focus ring is hard to see.** All three pages: \`.gz-tabs a:focus-visible { outline: 3px solid var(--gold); ... }\`. Gold #C6A15B on Gate Sky #6EC1E8 has a contrast ratio of 1.21:1 (needs 3:1 for a focus indicator).
13. **Home hero sits outside the landmarks.** axe-core: "[moderate] region: All page content should be contained by landmarks x2 :: .hero-text ; .hero-fallback". The \`<section class="hero">\` is between \`</header>\` and \`<main>\`.
14. **Sitemap misses the Mission page.** \`sitemap.xml\` lists \`/gate-zero/\` and \`/gate-zero/roster/\` but not \`/gate-zero/mission/\`. Out of scope (root file); flagged for Will.

Already good (keep): all three pages return 200 live; every internal link and asset resolves (linkinator: "Successfully scanned 8 links", all 200); \`/contact/\` returns 200; htmlhint finds no errors; tags are balanced; one h1 per page with no skipped heading levels; \`lang="en"\`; viewport meta on all pages; width breakpoints at 900/860/640/480px (Home) and 56rem/34rem/640px (Mission, Roster); no horizontal overflow at 390px; every image has alt text; text contrast is 5.47:1 or better for body text; favicon, description, og:image and canonical on Home and Roster; no lorem, TODO or placeholder text; the plain-names TEST passes on PR 8.

## Acceptance items and lessons

Each item: what it is, the file, how to check it. The check names in brackets are the TEST check names in \`gate-zero/tests/test_site_complete.py\`.

### Lesson 1 — Mission page share tags and canonical (A1)
- What: the Mission page names itself in its canonical link and share tags.
- File: \`gate-zero/mission/index.html\`.
- Change: canonical and og:url become \`https://followyourwill.com/gate-zero/mission/\`; og:title and twitter:title become \`Gate Zero: Mission\`; og:description and twitter:description become the page's own meta description (the mission sentence).
- Check: [A1] canonical, og:url, og:title and twitter:title on each page match that page.

### Lesson 2 — Dead contact and section references on Home (A2)
- What: no sentence points to an address or a section that is not on the page.
- File: \`gate-zero/index.html\` (lines 408, 461, 474, 490, 494, 515, 547, 555).
- Change: replace "the address at the foot of this page" with a link to the Contact Us tab, \`<a href="/contact/">Contact Us</a>\`, keeping the rest of each sentence. Remove "as section 4 describes" and "as section 7 describes". Leave "The agent that only makes the mistake once." unchanged and list it for Will, because it is his retyped copy.
- Note for Will: these are standing copy lines. He rules on the wording.
- Check: [A2] no "foot of this page" and no "as section N describes" in the Home page, structured data included.

### Lesson 3 — One clear call to action per page (A3)
- What: each Gate Zero page has exactly one primary call to action, a visible link or button to \`/contact/\`, placed after the hero and repeated at the end of the page if the page is long. The tab link "Contact Us" does not count.
- Files: all three pages.
- Words: use the standing CTA "Start with your Workflow Map" with "$250, credited in full toward any build." beside it (standing rule: "The CTA never stands without the $250 credited-in-full line adjacent."). No checkout or payment link.
- Check: [A3] each page has at least one link to \`/contact/\` outside the tab bar, and the text "$250, credited in full toward any build" is on the same page. Also [A3b] no page links to \`/checkout\`, \`stripe.com\`, \`buy.\` or \`paypal\`.

### Lesson 4 — Hero and value proposition as an agent skills harness (A4)
- What: the Home hero says plainly what Gate Zero is: an agent skills harness. Keep the standing h1 "One Super Agent that carries the work of a whole business." Add one plain line under the hero lead that says what the harness does, in the funnel order, using only facts of record. Selling points: **[from Feature Value Appraisal]**.
- File: \`gate-zero/index.html\`, hero section.
- Check: [A4] the Home page has exactly one h1, and the visible text contains "agent skills harness" (any case).

### Lesson 5 — "How the harness works" section (A5)
- What: a new Home section, heading "How the harness works", with five numbered steps in this order: (1) order in, (2) the gate routes it, (3) the required skills load, (4) the program does the work, (5) checks and verification before anything ships. Add one plain line that Will merges and deploys ("Merging the pull request into \`main\` is the go-live. Only Will merges."). A simple diagram is allowed if it is HTML/CSS or inline SVG with text labels; no new image files.
- Required-skills wording must not claim it is live for customers (see "Only after the gate is deployed").
- File: \`gate-zero/index.html\`.
- Check: [A5] a section with an h2 containing "How the harness works" exists, and its text contains, in order, "order", "gate", "required skills", "program", "check", and contains "Will".

### Lesson 6 — Skills and programs section tied to the real roster (A6)
- What: a Home section that says each desk is a program of skills and links to the Roster page. It names no desk that is not on the Roster page, and it adds no desk to the Roster page. Selling points per program: **[from Feature Value Appraisal]**.
- Files: \`gate-zero/index.html\`; \`gate-zero/roster/index.html\` only if Will rules on the News naming.
- Check: [A6] Home links to \`/gate-zero/roster/\` outside the tab bar, and every "<name> desk" or program name in that section appears on the Roster page.

### Lesson 7 — Proof and credibility (A7)
- What: a proof block that uses only proof the site already states: work "shown with proof: what was claimed, where it landed, the evidence, and the name of the checker who read it there"; the gate ledger ("Nothing is trusted unless it went through the gate and is in the signed ledger."); "Who is behind it" (Will). No testimonials, logos, counts or results unless Will supplies them.
- File: \`gate-zero/index.html\`.
- Check: [A7] the Home page contains the word "proof" in a section headed for proof, and contains no "%", no "customers say" and no "testimonial". Manual: operator checks every proof claim against the facts of record.

### Lesson 8 — Pricing section, PROPOSED (A8)
- What: a pricing section on Home with the tiers in "Proposed pricing" below. Every tier except the $250 Workflow Map shows the label "PROPOSED". The section's call to action goes to \`/contact/\`. No checkout or payment link.
- File: \`gate-zero/index.html\`.
- Blocked on Will: the standing FAQ says "No price stands on this page, on purpose." Devi drafts the section in chat; it is not applied until Will approves the prices and the FAQ change.
- Check: [A8] a pricing section exists; it contains "$250" and "credited in full toward any build"; every other dollar amount on the page sits in a block that also contains "PROPOSED"; no payment link.

### Lesson 9 — Design consistency across the three pages (A9)
- What: Mission and Roster use the same fonts and masthead form as Home (Newsreader headings, Libre Franklin body, the Home masthead), unless Will says the older look stays. Remove the dead \`fyw-tabs\` style block and unused styles from Mission and Roster.
- Files: \`gate-zero/mission/index.html\`, \`gate-zero/roster/index.html\`.
- Check: [A9] all three pages load the same Google Fonts family list, and no page contains \`fyw-tabs\`.

### Lesson 10 — Speed (A10)
- What: the room art is served as WebP (quality about 82), same picture, and below-the-fold images use \`loading="lazy"\`. The PNG may stay in the folder unreferenced; do not delete it.
- File: \`gate-zero/index.html\` line 459, plus a new \`gate-zero/gate-zero-room-art-v1.webp\` added by the operator (Devi cannot upload binaries; she writes the markup change only).
- Check: [A10] every image the pages load is 500,000 bytes or less, and the room art img has \`loading="lazy"\`.

### Lesson 11 — Accessibility polish (A11)
- What: the keyboard focus ring on the tabs uses a color with at least 3:1 contrast against the sky background (for example Gate Ink #173F5F). The Home hero moves inside \`<main>\` or gets a landmark, without changing its look.
- Files: all three pages (focus), \`gate-zero/index.html\` (hero).
- Check: [A11] the \`.gz-tabs a:focus-visible\` outline color is not \`var(--gold)\`. Manual: axe-core shows no "region" violation on Home.

### Lesson 12 — Final pass: phone, links, plain words (A12)
- What: check all three pages at 390px and 1440px, all links, plain wording, and both TESTs.
- Check: [A12] viewport meta on every page, at least one width media query on every page, every internal link and asset resolves, html lang set, one h1 per page. Plus \`test_plain_names.py\` RESULT: OK. Manual: screenshots at 390px and 1440px show no overflow or clipped text.

## Proposed pricing (all PROPOSED except the $250 Workflow Map; pending Will)

Grounding:
- Existing offer: the Workflow Map, $250, credited in full toward any build, reached through Contact Us (\`contact/index.html\` line 76). The preview checkout route was closed on 2026-11-23 (commit 6f3ffde).
- Will, Dec 7, 2026: old tiers rejected; "Monthly shell subscriptions"; "Three offerings: shell rental, single-job specialized agents, and a hands-off job service"; "A $250 anchor"; "Pricing amounts beyond the $250 anchor are not decided yet."
- Round numbers only (pricing law).

| Tier | Price | What it includes (mapped to real Gate Zero capabilities) | Status |
|---|---|---|---|
| 1. Your Workflow Map | $250, credited in full toward any build | "One sitting where we map how your business runs, and you keep the Workflow Map either way." Entry to every later tier. | Existing offer |
| 2. Harness setup | $2,500 one-time, PROPOSED | Install the harness on the customer's AI: the gate routes each order, the required skills load for each job, the core rules ride in every brief, checks before anything ships. $2,500 is the old sales-kit setup figure; Will has not confirmed it since Dec 7. | PROPOSED |
| 3. Shell rental, monthly | $500 a month, PROPOSED | A rented super agent shell with routed skills, kept working month to month. Maps to Will's "Monthly shell subscriptions" and "shell rental". What a rental includes is not decided (\`source-shell-plan.md\`, decision 4). | PROPOSED |
| 4. Hands-off job service | By quote, PROPOSED | Gate Zero runs the jobs for the customer; checks and verification before anything ships; Will approves what goes out. Maps to "a hands-off job service". | PROPOSED |

Single-job specialized agents (Will's third offering) can be quoted inside tier 2 or 4 until Will sets a price.
Which features justify which tier: **[from Feature Value Appraisal]**.

### Comparable pricing (read 2026-12-16, CT)

| Offer | Price, verbatim | Source |
|---|---|---|
| Lindy | "$49.99 /mo" for "5,000 credits / mo"; "Every active user in your workspace is billed, from $49.99 a month for 5,000 credits each." | https://www.lindy.ai/pricing |
| Manus | "Free Plan Price: $0/month"; "Pro Plan Price 1: Starting from $20/month"; "Pro Plan Price 2: Starting from $40/month"; "Team Plan Price: Starting from $20 per seat/month" | https://help.manus.im/en/articles/11711111-what-is-the-current-membership-pricing-for-manus |
| Gumloop | "Pro $37 / month" | https://www.gumloop.com/pricing |
| n8n | Starter "20€ /mo, billed annually"; Pro "50€ /mo, billed annually"; Business "667€ /mo, billed annually" | https://n8n.io/pricing/ |
| Zapier | Professional "Starting from $19.99 /month"; Team "Starting from $69 /month" | https://zapier.com/pricing |
| Claude | Pro "$20 if billed monthly"; Team standard seat "$25 if billed monthly" | https://claude.com/pricing |
| ChatGPT | Plus "$20 / month"; Pro "From $100 / month" | https://chatgpt.com/pricing |
| Relevance AI | "Actions are priced at $80 USD per 1,000 Actions" (plan prices did not render) | https://relevanceai.com/docs/get-started/subscriptions/new-pricing |
| ClickFunnels (the quality-bar product) | Launch "$97"; Scale "$197"; Optimize "$297" (monthly view) | https://www.clickfunnels.com/pricing |
| Talus Ops (done-for-you agent setup) | "a one-time setup fee of $5,000 to $20,000, then $2,000 to $8,000 a month" | https://talusops.com/ai-agent-cost |
| OperatorZero (custom agent builds) | "OperatorZero builds start at $6,000 at a fixed price" | https://operatorzero.ai/guides/ai-agent-cost-for-small-business |

Reading: self-serve agent tools cost about $20–$70 a month; done-for-you setup runs $5,000–$20,000 plus monthly fees. The proposed $2,500 setup and $500 monthly sit between the two.

## Needs Will

1. Approve or change the PROPOSED prices, and rule whether the FAQ line "No price stands on this page, on purpose." changes.
2. Wording for the "foot of this page" lines and the "section 4" / "section 7" references (standing copy). "The agent that only makes the mistake once." reads awkwardly; keep or reword?
3. Roster: should the division heading "News" (line 393) and "Role at the desk: News" (line 401) become "Unhidden News"?
4. Mission and Roster look: move them to the Home restyle fonts and masthead, or keep the older look?
5. Contact details: the site uses will@followyourwill.com (from the removed footer and the Contact page). Confirm it is the address to name on the Gate Zero pages. No other address is known.
6. Proof: any testimonials, results or customer names he wants shown. None are invented here.
7. Out of scope but found: live \`/checkout/\` still serves a Stripe test link; \`sitemap.xml\` misses \`/gate-zero/mission/\`.
8. CTA words: use "Start with your Workflow Map" or another CTA?

## Baseline TEST result

See the report from the run of \`python3 gate-zero/tests/test_site_complete.py\` on this branch.
