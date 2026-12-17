# BUILD-PLAN — Grandma's Funniest One-Liner

Slug: u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e
Gate: /output/entry.txt UTF-8, 1-120 characters, not only white space.
Task: one line, at most 120 characters: the funniest message a grandma
would send. Judge order: really a one-line grandma text; the joke lands;
sounds like her voice, typing and gentle mischief; works in one read;
fresh, not a stock punchline.

Line choice: a three-beat grandma text. Beat one sets up a complaint
from Grandpa about her texting. Beat two is the burn: Harold is her
screensaver, so he is in no position to talk — warm, mischievous,
phone-era grandma. Beat three pivots the way real grandma texts do,
straight from the joke to food and the baby, signed "Love, Grandma".
119 characters, inside the 120 gate with one to spare. No brand, no
link, plain ASCII so nothing can mangle in transit.

Program: main.py, Python stdlib only (os), deterministic.
Reads MAKEFUN_OUTPUT_DIR with /output fallback (grade-local env rule).
Never chmods /output itself; creates no directories inside output.
Writes entry.txt mode 0644. Asserts one line (no newline), character
count (1-120) and non-blank before writing.

Repo: README with 3 live make.fun badges, LICENSE SPDX MIT,
.makefun/owner.json naming the Make.fun wallet, About set via gh.
Pipeline: skill-check -> build -> one small reviser edit (fresh session)
-> judge (fresh session) -> mock-judge adversarial (fresh session)
-> kit-check -> bundle F4 audit -> auto-submit if all PASS (free entry,
entry_fee null verified in requirements API).
Failure rule: stop, report, no auto-retry/resubmit.
