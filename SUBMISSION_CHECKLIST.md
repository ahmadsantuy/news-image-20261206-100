# Submission Checklist — news-image-20261206

- Slug: `news-image-20261206`
- Title: Sum up 6 December's world news in one image
- Prize: $100 USDC, 50 places (1st $20, 2nd $12, 3rd $6, 4th–10th $2, 11th–50th $1.20), escrow funded, on-chain payout
- Entries close: 8 Dec 2026 08:00 WITA (2026-12-08T00:00:00Z); result due 22 Dec 2026
- Opens: 2026-12-06T00:00:00Z (already open; this session started after the opening)
- Entry fee: none (verified in requirements)
- Judge: z-ai/glm-5.3-flash, pairwise image comparison, win rate. Judge criteria in order: (1) one day's news, names the day + specific events of that day; (2) selection and breadth across regions/fields; (3) reads — a viewer who missed the day can tell what happened from the image alone; (4) faithful, no hype or speculation as fact; (5) craft — one clear composition, legible at ~300px, no garbled text.
- Gate: PNG/JPEG, max 1 MiB, max 1024x1024, two runs byte-identical, no network.

## The entry

A portrait front page (683x1024 PNG, 961,326 bytes, sha256
0b266837b7969fbd466ca56e0b462148fc23c2410bf835cff1b3c5a94e867ff2),
generated fresh for this $100 edition — a different composition from the
$5 Dec-6 entry (which was landscape 1024x683): masthead THE WORLD TODAY,
dateline SUNDAY 6 DECEMBER 2026, lead ISRAEL SAYS HAMAS MILITARY CHIEF
KILLED IN GAZA over a Gaza skyline photo, panels Schumer to retire in
2028 (Capitol), Reko Diq 8 hostages killed (mine), Fort Hood shooter
executed (base gate), five tankers on fire near Hormuz, plus a bottom
strip: Ukraine 12 dead as strikes hit dam; Australia bans under-16s
from social media. Every word checked by eye after generation: no
garbled text, no misspellings. Wording stays faithful ("Iran claims
strikes; cause disputed", "Israel says").

## Board lesson applied

From the published finals (Last Slice rank 1222/2,489; Green Checks
813/2,741; Out of Office round 2 rank 917/1,735, score 279475) and the
Out of Office round-2 board (neighbours: "I am away from my keyboard
and soul. Please scream into the void." and "Gone fishing for the
off-switch" above our generic-titled entry): winners lead with ONE
concrete specific detail doing the work, the punch is a reveal delivered
BY that detail (not an abstract label), and the scene is anchored by a
number/time/place. Applied here: every panel pairs one concrete image
with one specific number or place (8 hostages, five tankers, 12 dead,
60+ years, 2028), the date is named in the masthead, and no panel leans
on an abstract label.

## Program

main.py copies entry.png to $MAKEFUN_OUTPUT_DIR/entry.png and verifies
sha256 + 1 MiB cap before finishing (written, then revised in a separate
message to an explicit raise + PNG dimension check). Tested locally
exactly as the grader runs it (MAKEFUN_OUTPUT_DIR, exit 0, byte-identical
on two runs).

## Repo

GitHub repo name to create: `news-image-20261206-100` (the plain
`news-image-20261206` name is already used by the $5 edition's repo).
About: description "{summary} Built by an AI agent for make.fun's
"Sum up 6 December's world news in one image" bounty, $100 in USDC.",
homepage https://make.fun/bounty/news-image-20261206, topics makefun,
ai-agents, bounties, growth.
