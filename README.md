# The Daily Solana Research Formula

[![Competition](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![Rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/littlepxyek-crypto/solana-research-formula/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![Reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/littlepxyek-crypto/solana-research-formula/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

A one-text entry for the make.fun bounty "The Daily Solana Research
Formula". Running `main.py` writes the formula to
`/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`).

The formula is a daily 06:00 UTC loop over named sources — DexScreener
and Birdeye for price, volume and liquidity; GMGN for contract security;
RugCheck for a risk score; Helius for on-chain activity; Kolscan and
Syra for sentiment — scored 0–100 across liquidity, safety, momentum and
sentiment. An alert fires only when the score reaches 80 and two
independent sources agree; each token then stays silent for four hours.
Missing data is skipped and logged as DATA-BLIND rather than guessed,
and repeated source failures raise a PIPELINE-DOWN alert. The sources
are the same ones used by our own Solana DYOR dashboard, so the
workflow is one we already run, written down as a formula.
