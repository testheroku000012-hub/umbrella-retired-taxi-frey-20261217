"""Umbrella excuse, second version after peer review.

Reviewers flagged the first ending as too warm and generic because
taxi-retirement umbrellas already crowd the field. This version
keeps the retirement premise but swaps the ending for a concrete
driver ritual: ribs dried on the dashboard, and a strict rule
against opening the umbrella indoors for luck.
"""

# Judged line, 126 of the 280 characters allowed. First person,
# because the brief asks for the umbrella speaking for itself.
ENTRY = "I didn't vanish; I retired to a taxi in March — the driver dries my ribs on his dashboard and never opens me indoors for luck."


def emit() -> None:
    """Place the excuse where the sealed scorer reads it."""
    from pathlib import Path

    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(ENTRY, encoding="utf-8")


# Second pass: writer separated from wording so a future twist
# revision only touches ENTRY, never the output plumbing.
if __name__ == "__main__":
    emit()
