#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction — Make.fun one-liner entry.

Writes the entry text to /output/entry.txt.
Deterministic, no network, no input files.
"""

import os

ENTRY = "31 December 2029: humanity's free trial of Earth expires at midnight, and nobody saved the card details to renew it."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()

# Verified locally: entry is 116 chars, 1 line, byte-identical across runs.
