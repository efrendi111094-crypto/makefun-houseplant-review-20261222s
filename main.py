"""Review kinerja pemilik, ditulis oleh tanaman hiasnya sendiri.

Formatnya meniru appraisal kantor: bukti-bukti dulu, lalu rating,
lalu vonis terakhir soal dua kali pura-pura mati yang disebut dorman.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
CHAR_LIMIT = 200

# Bukti kinerja pemilik selama 14 bulan terakhir.
EVIDENCE = [
    "watered 11 times in 14 months",
    "rotated toward the TV",
    "praised only when guests visit",
]
RATING = "Needs Improvement"
VERDICT = "I have faked death twice and you still called it 'dormant.'"


def build_review():
    evidence = ", ".join(EVIDENCE)
    return f"Review: {evidence}; rating: {RATING} — {VERDICT}"


def main():
    # Tiga bukti lalu satu rating: pola appraisal-nya jangan sampai rusak.
    assert len(EVIDENCE) == 3, f"expected 3 evidence items, got {len(EVIDENCE)}"
    assert RATING in {"Needs Improvement", "Meets Expectations", "Exceeds Expectations"}
    review = build_review()
    assert "\n" not in review, "entry must stay on one line"
    assert len(review) <= CHAR_LIMIT, (
        f"review is {len(review)} chars, limit {CHAR_LIMIT}"
    )
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(review, encoding="utf-8")


if __name__ == "__main__":
    main()
