import os

TEXT = (
    "06:00 UTC daily. 1) DexScreener+Birdeye: price, 24h volume, liquidity. "
    "2) GMGN security: mint/freeze authority, honeypot, top-10 holders. "
    "3) RugCheck score. 4) Helius on-chain: new pairs, whale moves. "
    "5) Kolscan+Syra sentiment. Score 0-100: liquidity 25, safety 25, "
    "momentum 25, sentiment 25 (equal weights, retuned every Friday). "
    "Alert only if score>=80 AND 2 independent sources agree. "
    "One Telegram alert per token, 4h silence after. "
    "Missing data=SKIP + log DATA-BLIND, never guess; free API tiers only. "
    "Cache 5m, retry 3x backoff; 2 failures=alert PIPELINE-DOWN."
)


def main():
    if not 1 <= len(TEXT) <= 600:
        raise ValueError("entry text outside the 1-600 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
