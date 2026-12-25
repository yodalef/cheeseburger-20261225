import os

ENTRY = (
    "Steam-toast a soft bun, sear a thin 45g beef patty 40s a side till "
    "crisp-edged, salt, melt on American cheese, add 2 pickles, diced "
    "onion, ketchup and mustard."
)
LIMIT = 160


def main():
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars (limit {LIMIT})")


if __name__ == "__main__":
    main()
