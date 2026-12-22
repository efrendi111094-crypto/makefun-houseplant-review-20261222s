"""The annual performance review a houseplant files on its owner.

The form is pure corporate appraisal -- a review heading, counted
evidence, a formal rating -- but every metric is a plant metric:
waterings per month, being rotated toward the television, praise
that only arrives with guests, and two faked deaths reclassified
by management as dormancy.
"""

import os

REVIEW = (
    "Review: watered 11 times in 14 months, rotated toward the TV, "
    "praised only when guests visit; rating: Needs Improvement — "
    "I have faked death twice and you still called it 'dormant.'"
)

LIMIT = 200


def main() -> None:
    assert 1 <= len(REVIEW) <= LIMIT, len(REVIEW)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(REVIEW)


if __name__ == "__main__":
    main()
