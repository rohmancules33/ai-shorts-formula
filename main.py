"""Best AI Shorts Formula - Lock Hook, Caption & Retention (acct_02).
Writes the champion formula text to /output/entry.txt (gate: 1-280 chars).
Round-2 iteration: v1 ranked #151/2039 (65.45%) in blind round 1, so this
revision adds what the judge rubric rewards and v1 lacked - a named caption
font with a highlight rule and its reason, a concrete re-hook line, a
tomorrow question at the payoff, and exact tool settings (9:16, auto-cap)."""

import os

ENTRY = "0-2s:alarm06:00,wallet$412>$438;VO'AI farmed as I slept-1 trade broke it.'Loop:which?CAP:word-by-word InterXB white low-3rd,yellow$/times=scan,red=fail.MAP:3-8 02:00,9-14 03:30,15-20 05:00 'then it slipped',21-26 fail,27-30 payoff+tmrwQ.Veo3 9:16,ElevenLabs v3,CapCut auto-cap."

def main():
    # Gate: /output/entry.txt must be UTF-8, 1-280 characters.
    assert 1 <= len(ENTRY) <= 280, f"entry length {len(ENTRY)} outside gate 1-280"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
