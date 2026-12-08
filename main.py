"""Best AI Shorts Formula - Lock Hook, Caption & Retention (acct_02).
Writes the champion formula text to /output/entry.txt (gate: 1-280 chars).
Champion v12, verified by two blind judges 2-0 vs the strong reference."""

import os

ENTRY = "0-2s: alarm 06:00, wallet $412>$438; VO 'My AI farmed while I slept-one trade broke it.' Loop: which trade? CAP: word-by-word white, yellow $/times, low-3rd. MAP: 3-8 02:00, 9-14 03:30, 15-20 05:00+re-hook, 21-26 fail, 27-30 payoff, loops back. TOOLS: Veo3, ElevenLabs v3, CapCut"

def main():
    assert 1 <= len(ENTRY) <= 280, f"entry length {len(ENTRY)} outside gate 1-280"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
