# ALEXANDRAS-PROPERTIES — PROJECT MEMORY

The ACUÑA umbrella site. Alexandra's Properties owns the real estate; Exclusiva builds. Two separate companies, owner and builder, one shared social presence. Not a holding structure (ruled 2026-08-26 with Roberto). Hand-coded HTML; copy ships as markdown from copy lanes and is placed by the site lane.

**Voice is a contract, not a preference** — see rules-brand-voice.md. Violations are rejections. Never corporate, never generic, never a listing.

**Repo facts:** remote is live; #033, #034 and #035 pushed 2026-09-04/05. Ship record and next handoff live in `_packets\` (gitignored). `.claude\settings.local.json` was corrected 2026-08-20 and shows as modified in git — leave it; commit-or-gitignore decision happens at next ship. A Texaswide-branded image sits in `images\` (cross-entity, flagged 2026-08-20).

**Test suite:** `npm test` runs `scripts/gate-test.js` - 15 assertions covering the #074 tracking gate across three states: Global Privacy Control on, opted out via localStorage, and default allowed. Expected count is 15 green. A count that disagrees with 15 is a finding, not something to paper over. The harness runs the tag block in a context where `window` IS the global object; a harness that passes `window` in as a parameter reports a false failure.

**Pages under a parent (#106, Dec 22 2026):** the home pages under `/exclusiva`, the Gwin pages (stay, events, rates), the Plaza's last suite, and the Spanish version of each under `/es` are WRITTEN BY `python3 scripts/make-subpages.py`. The words live in that file; never edit those pages by hand. After changing it, or the nav, footer or tracking block of `exclusiva.html`, `alexandras-at-gwin.html` or `alexandras-plaza.html`, run it again, then `node scripts/subpages-test.js` (0 failed). A home's price or size changes there AND in `exclusiva.html` in the same ticket; the test compares them. A new page also goes in `sitemap.xml`.

**TexAcuna look (#109, Dec 25 2026):** the SIGNAL is the star of `/texacuna`: the logo's rings, the orange light, and the T in the gap. Never point the T out in words anywhere. The opening clears the busywork; "Tested. Tested. Trusted." builds the mark one passed test at a time, and the first try fails on purpose. The orb has ONE small place, the "What is eating your time?" card, and is never the center (Trebor: "show it way less"). The glowing cube is gone and does not come back ("out of place, excessive, loud"). The bar: "simple future feel, not performative future", everything with intention. To look at one moment of either piece, in the console: `signal.open(2.3)`, `signal.prove(3)`, and `null` to let go. The old orb and cube files stay in `images/texacuna/`, unused.

**Ezra's public pages (#110, Dec 25 2026):** `/texacuna/ezra` and the five pages under it are WRITTEN BY `python3 scripts/make-ezra.py`; never edit them by hand. Their look is `texacuna/ezra/ezra.css`, their motion `ezra.js`, and the drawn Ezra screens `screens.js` and `screens.css`. Every person, client and dollar in the screens is made up and stays that way. No prices, no launch date, no agency named except Texaswide, no SOC 2 or HITRUST claim, and no "your clients are visible only to your agency" before February 1 2027. The TexAcuna orb is not on these pages.

@.claude/rules/rules-git-discipline.md
@.claude/rules/rules-verification.md
@.claude/rules/rules-never-delete.md
@.claude/rules/rules-brand-voice.md
@.claude/rules/rules-lane-discipline.md
@.claude/rules/rules-computer-use.md
