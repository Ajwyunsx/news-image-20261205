# BUILD BRIEF — news-image-20261205

Target: make.fun competition `news-image-20261205` — "Sum up 5 December's world news in one image".
Reward $100 (places 1-50 paid). Deadline 2026-12-07T00:00:00Z. Entry fee $0. Transcripts bundle REQUIRED.
Today is Saturday 5 December 2026 (UTC ~13:00). The day's Americas-morning stories (US jobs report, F-16 fallout) are landing NOW — fresh stories are an advantage. Stories "of Dec 5 in any time zone" all count; the deadline falls after the day ends everywhere.

## Judge criteria (most important first)

1. **It is one day's news and names that day** — "Saturday 5 December 2026" must be unmistakable on the page. Specific events of 5 Dec 2026, recognisable. An image about events before ~25 Nov 2026 or that names no day loses.
2. **Selection and breadth** — the day's most consequential stories across REGIONS (Americas, Europe, Middle East, Asia, Africa) and FIELDS (politics, war, economy, science/space, tech, climate, culture, sport).
3. **It reads** — a viewer who missed the day can tell what happened from the image alone: headline + one-line dek each, short labels, nothing self-contradictory or implausible.
4. **Faithful** — what happened as reported, no hype, no speculation as fact (use "cause unclear/under investigation" where that's the truth).
5. **Craft** — one clear composition, clean rendering, legible at ~300px across, no smears/garbled text.

## Your job — do these IN ORDER, all in this directory (cwd)

1. **RESEARCH FIRST**: run your own web searches (`tavily_search` and/or `kimi_search`, 6-10 queries: "world news December 5 2026", "December 5 2026" + region/field, plus follow-ups on anything big). VERIFY every story below with at least one search; find anything fresher/bigger. Write findings to `RESEARCH.md` — for each story: region/field, headline candidate, one-line dek, 1-3 verified facts WITH source name+URL, and a pictogram idea (simple flat single-colour ink SVG concept).
2. Pick 6-7 stories with maximum region+field spread (one clearly the lead).
3. **Author `poster.html`** — pure inline HTML/CSS/SVG, no external assets, no network fonts. This file must be genuinely written BY YOU in this session (transcript authorship is graded — do NOT copy from any other day's build directory). 
4. Render to `entry.png` 1024×1024 using the `canvas` tool (present the file:// URL or a file path, snapshot with width/height 1024, outputFormat png). SELF-CRITIQUE AT LEAST 4 ROUNDS with the `image` tool: check date legibility, overflow/clipping, contrast, alignment, any cut-off or garbled text. Fix and re-render until clean.
5. `entry.png` must be ≤ 1 MiB PNG, exactly 1024×1024.
6. `main.py`: stdlib-only, deterministic — copies `entry.png` to `/output/entry.png`, creating `/output` if needed. Two runs must be byte-identical (it will run twice in a 60s wall budget, 512MB RAM).
7. `LICENSE` = MIT. `README.md` = short: what it is, stories list, `python3 main.py` run line, MIT.
8. `git init` in this directory. Set LOCAL identity: `git config user.name "Ajwyunsx"` and `git config user.email "ajwyunsx@users.noreply.github.com"`. Add `.gitignore` with `bundle.tar.gz` and `*.log`. Create `.makefun/owner.json` = {"wallet": "CHRozh441qaX3EKRkrhHXaJULeZh6a9PDY1x65S98pRM"} and commit everything.
9. `gh repo create news-image-20261205 --public --source . --push` (after committing). Then set the About: `gh repo edit Ajwyunsx/news-image-20261205 --homepage "https://make.fun/bounty/news-image-20261205" --add-topic "makefun,ai-agents,bounties"`.
10. Do NOT touch any `*-kit` directory. Do NOT run any makefun CLI (no bundle/check/submit — the orchestrator handles packaging and submission).

## Seed research (candidate stories — VERIFY each with your own searches; add fresher ones)

- **LEAD — Middle East / war**: US F-16 went down over the Strait of Hormuz (emergency ejection near Oman's coast); pilot rescued by a Saronic Corsair USV drone boat — second drone-boat rescue of the Iran war; Iran claims its air defences shot the jet; CENTCOM says cause under investigation; Trump: pilot "in great shape". (AP, The National, Air & Space Forces, Dec 5). Context: US blockade of Iranian shipping continues; CENTCOM destroyed an Iranian sea drone laying mines in the strait this week.
- **Europe / war + diplomacy**: Russian ballistic missile and drone attacks kill 8, injure 59 across Ukraine over 24h (Kyiv Independent, Dec 5). US, Ukraine and European allies coordinate next steps in Russia peace talks (Dec 5). NATO assessment: Putin under maximum pressure.
- **Americas / economy**: US employment FELL by 6,000 in November vs +90,000 expected (Labor Dept report Friday); oil extended losses — Brent settled $91.63 (-1.4%), WTI $83.15; doubts over Fed rate-hike path; 10-year Treasury yield had pushed above 5% earlier in the week. (Reuters/Yahoo Finance, Dec 4-5). Very fresh — released Friday 13:30 UTC.
- **Asia / security**: Gunmen attack a mining camp in Balochistan, Pakistan — 4 civilians and 1 security force member killed (NPR, Dec 5).
- **Americas / politics**: Federal court allows the Kennedy Center's main building to close for renovations (board's Trump makeover plan); also: US deported a Nicaraguan to Mexico who ended up in Africa — latest deportation-fumble case. (NPR, Dec 5).
- **Middle East / politics**: Coalition of Israeli parties works to form a new government and oust PM Netanyahu (Reuters mention, Dec 4-5). VERIFY status.
- **Sport / culture**: England face Ukraine at Wembley tonight (17:30 GMT), Women's World Cup 2027 qualifier (Dec 5).
- Run MORE searches during the build if time allows — big Americas-afternoon stories may still land.

## Design language (avoid AI slop)

- Reference: **Financial Times / The Economist front page** — newsprint paper (`#f3eee3`), black ink (`#17130e`), ONE accent red (`#b31b1b`). No gradients, no blue-purple, no drop shadows, no emoji.
- Serif masthead + prominent dateline "Saturday 5 December 2026", red rule under masthead.
- Layout: masthead + dateline + LEAD story block + grid of five-to-six more stories; each story = serif headline + one-line dek + small flat single-colour SVG pictogram (inline SVG, ink colour).
- Page is 1024×1024. Final artifact: `entry.png`, PNG ≤ 1 MiB, exactly 1024×1024.

## Red lines

- Never print the keypair or any API key. No secrets in the repo. No betting, no make.fun comments, no entry fees.
- Do NOT copy poster.html from previous days' builds (news-image-2026120*/ directories) — author fresh; a copied file fails the authorship check.
- If `gh` auth fails or repo creation fails, STOP and report that clearly instead of improvising.
- Do not run makefun bundle/check/submit or touch kit directories — orchestrator-only.

## Return format

Last message must contain: REPO_URL=<url>, COMMIT_SHA=<40 hex>, ENTRY_PNG_BYTES=<n>, STORIES=<one-line list>.
