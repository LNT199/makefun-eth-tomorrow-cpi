"""Write the ETH price call for December 10 to entry.txt."""

import os

ENTRY = (
    "Long ETH tomorrow: November core CPI prints +0.1% m/m or below "
    "at 13:30 UTC, the softest core print in four months, and buyers "
    "push it back to $1,467. Dead on a daily close below $1,401."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
