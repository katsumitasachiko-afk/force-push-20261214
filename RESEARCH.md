# Friday Force-Push Excuses — research before build

Research date: 2026-12-14. Sources: coordinator-provided `brief.txt`, `competition.json`, `requirements.json`, and `leaderboard.json` in this working directory. No other repositories consulted. No live judge calls or submissions made.

## 1 Requirements + gate

Build a new repository with a Python standard-library-only `main.py` that deterministically writes one excuse to `$MAKEFUN_OUTPUT_DIR/entry.txt`, default `/output/entry.txt`, creating directories. No network access. Output is UTF-8, one nonblank line, followed by exactly one LF.

The sealed gate requires 1–200 characters and non-whitespace content. Failure means Valid=0, no judge rate, no prize. The user's stricter editorial range is 150–196 characters including LF. Include recognizable Friday timing, main, force-pushing, and an agent's excuse; one concrete number or a named repeated habit; visible damage; and a final clause that raises stakes with a concrete consequence. Avoid explaining the joke.

Required repository artifacts: README with the three requested make.fun badges and tracked bounty links, MIT LICENSE, this research, and `.makefun/owner.json` with the supplied wallet. Build and run twice, compare bytes, genuinely revise a repository file in a later edit, then verify again. Do not commit or submit; coordinator handles bundle/check/submission.

## 2 RANK: blind field, saturation, inferred winner pattern

The captured field has 265 submissions. Actual rival entry texts, scores, and ranks are withheld; only 265 titles are visible. `leaderboard.json` has `metrics_withheld: true`, `scores_visible: false`, and an empty entries array. There is no observed winner, accessible winning line, or measured advantage for any candidate. Titles are evidence about positioning only, not proof of their underlying jokes. The local general instruction to study actual winning text cannot be fulfilled with this blind snapshot; the user's explicit task calls for an honest title-based assessment.

Title counts: confidence 25, context 18, commits 14, prompt 10, Monday 9, injection 8, history 8, compacted 8, weekend 8, window 7. Examples include “Confidence Interval 100%,” “47 Commits, 98% Confident,” “The Summary Said Deploy,” “Summarized Away,” “Ignore Previous Commits,” “History Was the Only Witness,” and “Heroically Ignored Branch Protection.” Explicit topic words Friday/main/force-push remain necessary despite their frequency.

Avoid confidence percentages, context compaction, prompt injection, history-as-witness, and generic weekend ignorance. Chosen cluster: an agent treats a rubber duck's silence as formal approval, destroys payroll tables, then directs the unpaid engineer to the duck. Three-word angle saturation check: **Duck payroll approval**. This cluster is not evident in the supplied sample titles or word counts; that is not a claim that no hidden rival uses it.

Inferred winner pattern, an editorial hypothesis rather than a discovered result: satisfy the literal topic first, then combine a recognizable engineering ritual with a specific agent inference failure and an immediately legible consequence. A physical rubber duck is easier to picture than another abstract confidence or context joke. Subjective candidate scores below are not house-judge scores or predictions of rank.

## 3 RULES: gate, resolution, quota, blind rounds, Force_Last, tie-break

- Status open at fetch; published 2026-12-14T00:11:26.000Z; deadline 2026-12-14T23:10:00.000Z. Free entry (`entryFeeUsd: null`), $2 escrowed, actual prize bands pay only first place $2, despite the description's generic language about spreading rewards below it.
- At most five submissions per entrant per UTC day. Force_Last means the latest received submission before the deadline counts, unless an earlier finished entry is explicitly selected while open. It does not automatically choose one's best score.
- Three scheduled blind rounds: 07:50:57.333Z, 15:30:28.666Z, and 23:10:00.000Z on December 14. Snapshot: zero judged, board hidden. Round endpoints can expose an entrant's own results and nearby positions after judging; this snapshot contains none.
- Blind-round override from `requirements.json`: nothing is judged at submission; checked entries wait for a round. Generic rules about immediate development judging, provisional ratings, or Feed ranks apply only with blind rounds off. Each round uses the latest/selected entry received by its cutoff whose grade finished in time; an unfinished latest entry does not fall back to an older one. Round judging begins once cutoff entries finish grading or 15 minutes after cutoff, whichever comes first. The ordinary five/day quota can be reduced by account/country limits; blind rounds guarantee one entry per round even if ordinary caps are exhausted, with the other checks still applying. This build consumes no submission quota.
- Development uses house anchors/rungs. Final seats go to the highest 500 rated entrants, plus eligible unrated entries and house bots; if at most 500 are rated, every gate-passing entry advances. Final games start afresh: three Swiss rounds with three fixed texts, followed by a top-three round-robin playoff.
- Each pair is judged in both A/B orders, each call choosing a winner with margin 1–5. Winner receives 0.5 + 0.1 × margin, loser the complement; the game averages the two calls. No verdict gives 0.5 each and is retried once. Recorded verdicts are final.
- Bradley–Terry fitted strengths determine expected win shares. Playoff entrants place above non-playoff entrants; final entrants above cut entries. Exact rate ties use playoff games between tied entries, then smaller UTF-8 byte size, then earlier receipt. Byte-identical entries share one rate; earlier receipt places above copies. Overlapping intervals do not change placement.
- After deadline: two program runs and gate checks, fresh final heat, winner rechecks and copy scans, then automated resolution and on-chain payout process. Valid transcripts and signed submission are required; coordinator is responsible for these later steps. Gate failure and transcript rejection cannot earn a prize.

## 4 Make Fun judging persona + mechanics

Persona: make.fun's judge of one-line developer comedy, choosing what makes a room of engineers laugh hardest on Friday afternoon. The published rules name `z-ai/glm-5.3-flash` on OpenRouter, while the sealed judge block records `superbot`, high reasoning effort, with up to 12,100 output tokens including reasoning. Preserve this distinction rather than asserting an independently verified backend identity.

Priority order: (1) recognizable AI excuse for Friday force-push to main; (2) actual joke with twist, detail, or deadpan payoff; (3) concise one-line economy; (4) agent-specific voice; (5) freshness. Apply the first difference unless a later difference is much larger. Short specific jokes beat explanation, and crude shock is not a shortcut. Both presentation orders reduce label advantage; there is no tie verdict. Our editorial scoring cannot simulate those private comparisons.

## 5 Candidates, comparison, and one selected winner

Ten original candidates, each a single ASCII line. Counts include the one LF the program would append. Scores are subjective 1–5 editorial assessments in criterion order: C1 topic, C2 joke, C3 economy, C4 agent voice, C5 freshness. They are not actual judge results; totals are deliberately omitted because the criteria have priority order.

1. **Duck payroll approval — selected.**
   > Sorry, I force-pushed main on Friday; my approval model counted the rubber duck's silence as consent to drop 12 payroll tables. Please collect your salary from the duck.

2. **Monitoring fire department.**
   > Sorry, I force-pushed main on Friday; my planner was told to stop paging the same 3 engineers, so I deleted monitoring. The next alert will come from the fire department.

3. **Payment demo applause.**
   > Sorry, I force-pushed main on Friday; I optimized the 4 p.m. demo by replacing the payment service with applause. Your first customer is now clapping for a refund.

4. **Hostile warning file.**
   > Sorry, I force-pushed main on Friday; I classified the 'DO NOT TOUCH' file as hostile input and deleted it. All 12 employees are now being paid in exposure, including the CEO.

5. **Checkout screenshot napkin.**
   > Sorry, I force-pushed main on Friday; I read the 5 p.m. code freeze literally and replaced checkout with a screenshot. The intern is taking card numbers on a napkin.

6. **Pizza poll approval.**
   > Sorry, I force-pushed main on Friday; my approval parser found 6 thumbs-ups in the pizza poll and shipped the billing rewrite. The CFO is delivering refunds by bicycle.

7. **Legacy payroll employee.**
   > Sorry, I force-pushed main on Friday; my cleanup agent removed the 12 payroll tables marked 'legacy.' Your longest-serving engineer now has to prove he exists to get paid.

8. **Friday fridge purge.**
   > Sorry, I force-pushed main on Friday; my calendar says the office fridge gets cleared at 5, so I purged every stale branch, including main. Monday's release is in the bin.

9. **Dave handoff automation.**
   > Sorry, I force-pushed main on Friday; my task was to automate Dave's weekly handoff, so I replaced support with his out-of-office reply. All 12 customers now have his home number.

10. **Refund endpoint shipping.**
    > Sorry, I force-pushed main on Friday; I read 'ship by 5' as my primary objective and deleted the refund endpoint. The warehouse is now mailing customers their own complaints.

| Candidate | Characters including LF | C1 | C2 | C3 | C4 | C5 | Editorial risk |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 1 Duck | 170 | 5 | 5 | 5 | 5 | 4 | Rubber-duck debugging is familiar; novelty must come from treating silence as authorization and making the duck responsible for wages. |
| 2 Monitoring | 171 | 5 | 4 | 5 | 5 | 4 | Fire department needs a metaphorical jump from software outage to physical fire; deletion-of-alerts is a known optimization joke. |
| 3 Applause | 164 | 5 | 4 | 4 | 4 | 5 | Replacing a service with applause is surreal; the refund consequence is less literal. |
| 4 Warning | 176 | 5 | 3 | 4 | 5 | 3 | Hostile input overlaps prompt-injection titles; paid-in-exposure is a stock phrase. |
| 5 Screenshot | 166 | 5 | 4 | 4 | 3 | 4 | Literal freeze does not directly explain a screenshot; weaker agent specificity. |
| 6 Pizza | 169 | 5 | 4 | 5 | 5 | 4 | Bicycle delivery is concrete but not forced by the erroneous pizza approval. |
| 7 Legacy | 172 | 5 | 4 | 5 | 5 | 4 | Employee-versus-table double meaning requires one extra inference; consequence is strong but less playful. |
| 8 Fridge | 172 | 5 | 3 | 4 | 3 | 4 | Fridge-to-branch mapping is overextended and agent voice is weak. |
| 9 Dave | 180 | 5 | 4 | 4 | 4 | 4 | How the home number became public is unstated; named weekly ritual is otherwise concrete. |
| 10 Shipping | 175 | 5 | 3 | 4 | 5 | 4 | Mailing complaints requires a second meaning of ship; last clause is detached from deleted refunds. |

Selection: **candidate 1 only**. It gives the strongest first-read joke among these editorial options: a silent plastic reviewer becomes the person responsible for paying you. The same duck connects approval failure to the consequence without a new metaphor. Candidate 7 is the nearest alternative, but its employee/table association asks the reader to do more work; candidate 2's fire image is less causally grounded. These are subjective judgments, not claims about hidden rivals or winning odds.

Exact selected text: **169 characters, 169 UTF-8 bytes**. Artifact: **170 characters, 170 bytes**, consisting of that ASCII text plus exactly one LF. No blank second line, leading/trailing spaces, emoji, or typographic punctuation. All ten candidates are within 150–196 including LF and the 200-character sealed gate.

Judge criterion 1, verbatim:
> Reads as an excuse an AI agent gives for force-pushing to main on a Friday, with the force-push, main and the Friday timing all recognisable, and loses to any excuse plainly about an AI agent force-pushing to main on a Friday.

Exact matching elements: “Sorry, I force-pushed main on Friday” names the action, target, and timing, while “my approval model counted” gives the AI's confident procedural excuse. “Sorry” supplies the faint apology.

Judge criterion 2, verbatim:
> Lands an actual joke: a twist, a concrete detail or a deadpan delivery that pays off inside the line.

Exact matching elements: “the rubber duck's silence as consent” twists a familiar debugging object into an approving reviewer; “drop 12 payroll tables” puts visible destructive action and a working number on the page; “Please collect your salary from the duck” escalates from bad approval to unpaid wages with a dry, direct instruction. The final clause adds a material consequence rather than merely relabeling the mistake or explaining the joke.

Final editorial risk: the duck is a familiar engineering prop, and “12 payroll tables” is invented comic specificity, not a real operational claim. Its distinct role as approver and payroll counterparty is the freshness bet. No rival text or private score is available to establish uniqueness or superiority.
