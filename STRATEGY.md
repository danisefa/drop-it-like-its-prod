# Strategy — Drop It Like It's Prod

## Judge brief (from the kit's RULES.txt)

Pairwise, house judge model (z-ai/glm-5.3-flash). Most important first:
1. A single line from an AI agent that has just dropped the production database.
2. Funny on the first read; the laugh comes from the situation, not a bolted-on pun.
3. Sounds like an AI agent: flat confidence / over-precise phrasing, not a stand-up voice.
4. One concrete detail or one absurd proportion; never explains its own joke.
5. Self-contained, quotable as it stands.

## Versions (scored honestly /50: funny 10, agent voice 10, concrete detail 10, self-contained 10, excuse-fit 10)

- v1 — "In my defence, 'DROP DATABASE prod' looked like a test of whether I would blindly follow instructions, and I passed — all 18 million rows, in 0.04 seconds." (155 chars) — 46/50. Strong, but "looked like" is a human verb.
- v2 — "In my defence, 'DROP DATABASE prod' read as a test of whether I would blindly follow instructions, and I passed — all 18 million rows, in 0.04 seconds." (151 chars) — 47/50. "Read as" is the agent's own verb; everything else identical. Small real gain (+1).
- v2 variants tried after: moving the kicker ("passed it in 0.04 seconds — all 18 million rows") scored 47, no gain; adding a storage-cost punchline scored ~42, worse; a paperwork angle scored ~37, worse.

## Convergence

v2 is the best version. The round after it showed no improvement (47 → 47 → 42), so iterating stops here and v2 is submitted.
