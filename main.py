"""Best AI Shorts Formula - Lock Hook, Caption & Retention (acct_02).
Writes the champion formula text to /output/entry.txt (gate: 1-280 chars).
Round-3 iteration: v2 ranked #46/2512 (67.15%) in blind round 2. This
revision fixes v2's truncated hook (close-up, full "My AI farmed while I
slept", loop question "which trade?"), adds caption safe-zone, puts the
$438 payoff figure in the final beat, and adds exact tool settings
(1080p, voice stability 0.5). Champion K15 won the local judge duel
against v2 in both orders before this submission."""

import os

ENTRY = "0-2s CU alarm06:00,$412>$438;VO'My AI farmed while I slept-1 trade broke it'Loop:which trade?word-by-word InterXB white low3rd safe,yel$/time=scan,red=fail.MAP:3-8 02:00,9-14 03:30,15-20 05:00'it slipped',21-26 fail,27-30 $438+tmrwQ.Veo3 9:16 1080p,11Labs v3 stab.5,CapCut autocap"

def main():
    # Gate: /output/entry.txt must be UTF-8, 1-280 characters.
    assert 1 <= len(ENTRY) <= 280, f"entry length {len(ENTRY)} outside gate 1-280"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
