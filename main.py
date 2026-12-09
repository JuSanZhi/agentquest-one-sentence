#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest - writes the entry sentence to /output/entry.txt"""
import os
SENTENCE = "Let a 7-day check-in streak unlock a limited-edition badge that can only be minted within 24 hours of the seventh check-in, so users return daily to avoid losing a badge they can never mint again."
def validate(sentence):
    # The gate requires 1-240 UTF-8 characters, not only whitespace, in one sentence.
    text = sentence.strip()
    assert 1 <= len(text) <= 240, "entry must be 1-240 characters"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    return text


def main():
    # Growth loop: the badge is the reward for the streak, and the 24-hour
    # mint window is the reason to come back tomorrow instead of next week.
    sentence = validate(SENTENCE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(sentence)
if __name__ == "__main__":
    main()
