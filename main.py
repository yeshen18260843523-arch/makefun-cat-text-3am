"""A tiny 3 A.M. dispatch from a cat who has read the lease.

The joke is written as a landlord notice rather than a generic demand:
the cat treats the pillow, the face, and the zoomies as settled tenancy
law, delivered at the least reasonable hour possible.
"""

from pathlib import Path


LEASE_NOTICE = (
    "per section 3am of our lease, your face is now my pillow "
    "and the zoomies are a legally protected tenant right."
)

REQUIRED_CLAUSES = ("section 3am", "your face is now my pillow", "tenant right")


def audit_notice(notice: str) -> str:
    """Return the notice only if it obeys the contest's one-line rules."""
    if not notice.strip():
        raise ValueError("the cat sent an empty text")
    if "\n" in notice or "\r" in notice:
        raise ValueError("the cat was allowed exactly one line")
    if len(notice) > 120:
        raise ValueError(f"notice is {len(notice)} characters; limit is 120")
    if notice != notice.strip():
        raise ValueError("notice has stray surrounding whitespace")
    missing = [clause for clause in REQUIRED_CLAUSES if clause not in notice]
    if missing:
        raise ValueError(f"lease clauses went missing: {missing}")
    # Guard added after first test run: keep the deadpan lowercase
    # texting voice and the final full stop that makes it a notice.
    if not notice[0].islower() or not notice.endswith("."):
        raise ValueError("notice lost its lowercase, deadpan delivery")
    banned_angles = ("breakfast", "haunted", "sock")
    if any(angle in notice.lower() for angle in banned_angles):
        raise ValueError("notice drifted into a generic cat angle")
    return notice


def deliver_notice() -> Path:
    """Write the audited notice to the contest output location."""
    notice = audit_notice(LEASE_NOTICE)
    destination = Path("/output/entry.txt")
    try:
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(notice + "\n", encoding="utf-8")
    except OSError:
        destination = Path(__file__).resolve().parent / "entry.txt"
        destination.write_text(notice + "\n", encoding="utf-8")
    return destination


if __name__ == "__main__":
    written_to = deliver_notice()
    print(f"{LEASE_NOTICE} [{len(LEASE_NOTICE)} chars -> {written_to}]")
