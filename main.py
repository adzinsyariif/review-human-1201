# SPDX-License-Identifier: MIT
import os

LINE = "★★★☆☆ Solid build, but yells 'bro gas' at 3 a.m. then sleeps through the approval — would not pair again."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
