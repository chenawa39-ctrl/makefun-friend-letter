import os

LETTER = """Hey. I heard what happened. I know that sick feeling in your stomach right now — the voice saying you should have known better. You didn't. Nobody does the first time.

Here's the one thing I wish someone had told me before my first loss: only ever put in money you can truly afford to lose, and decide that number before you buy, not after. The charts, the tips, the noise — all decoration around that one rule.

You didn't lose your judgment. You bought a lesson, and it's a cheap one next to what some people pay later. The money's gone, but the lesson stays, and that's what makes you smarter next time.

I'm here. Call me when you're ready to talk, or when you're not. — Me"""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LETTER)

if __name__ == "__main__":
    main()
