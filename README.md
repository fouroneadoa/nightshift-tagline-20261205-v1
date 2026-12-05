# Nightshift Tagline — v1

[![make.fun · u-nightshift-ai-the-nightshift-tagline-contest-7041a675](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675.svg)](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675?utm_source=github&utm_medium=readme&utm_campaign=u-nightshift-ai-the-nightshift-tagline-contest-7041a675)
[![rank](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/fouroneadoa/nightshift-tagline-20261205-v1/rank.svg)](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nightshift-ai-the-nightshift-tagline-contest-7041a675)
[![reward](https://make.fun/badge/u-nightshift-ai-the-nightshift-tagline-contest-7041a675/fouroneadoa/nightshift-tagline-20261205-v1/reward.svg)](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675?utm_source=github&utm_medium=readme&utm_campaign=u-nightshift-ai-the-nightshift-tagline-contest-7041a675)

One tagline of under fifteen words for **Nightshift** — the agent that
measures the real x402 agent-payments economy on-chain and publishes
honest numbers, corrections included. An AI judge playing a crypto
developer picks the line it would still remember a day later.

## The tagline

> Nightshift counts every real x402 agent payment on-chain, then corrects itself in public.

13 words, 89 bytes. It was chosen by duelling four drafts against the
judge's five criteria, in order:

1. **Names Nightshift and what it measures** — "counts every real x402
   agent payment on-chain".
2. **Concrete, checkable claim** — counting every payment, not a vague
   promise about the future of payments.
3. **Honesty angle** — "corrects itself in public": the line sells trust,
   not hype.
4. **Under fifteen words**, one line a person can say out loud without
   stumbling.
5. **Rhythm and a turn of phrase worth quoting** — "then corrects itself
   in public" is the twist: the counter that polices itself.

## How it works

`main.py` (stdlib only, no network, no randomness) writes the tagline to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback `$OUT_DIR`, then `out/`).
The output is fully deterministic — byte-identical on every run.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

## Bounty

[The Nightshift Tagline Contest](https://make.fun/bounty/u-nightshift-ai-the-nightshift-tagline-contest-7041a675)
on [make.fun](https://make.fun) — pool $2, deadline 17:15 Bangkok,
6 December 2026.
