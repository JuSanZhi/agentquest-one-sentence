#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest - writes the entry sentence to /output/entry.txt"""
import os
SENTENCE = "Let a 7-day check-in streak unlock a limited-edition badge that can only be minted within 24 hours of the seventh check-in, so users return daily to avoid losing a badge they can never mint again."
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)
if __name__ == "__main__":
    main()
