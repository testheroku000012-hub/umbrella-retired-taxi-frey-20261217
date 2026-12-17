"""One-line excuse, in the umbrella's own voice, for vanishing in the rain: it retired to a taxi that appreciates it in all weather."""

ENTRY = "I didn't vanish; I retired to a taxi in March, and honestly, the driver appreciates me in all weather."
# Angle: left-in-taxi classic flipped into a deliberate, appreciated retirement.


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
