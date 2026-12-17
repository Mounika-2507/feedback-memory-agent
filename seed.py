"""Run once: python seed.py"""
from config import BANK_ID, ensure_bank, hindsight
from data import SEED_FEEDBACK, SEED_FIXES, feedback_to_memory, fix_to_memory


def main() -> None:
    ensure_bank()
    for fb in SEED_FEEDBACK:
        hindsight.retain(
            bank_id=BANK_ID,
            content=feedback_to_memory(fb),
            context="user feedback",
            timestamp=fb["date"],
            document_id=fb["id"],
            retain_async=False,
        )
        print(f"retained {fb['id']} ({fb['channel']}, {fb['product_area']})")
    for fx in SEED_FIXES:
        hindsight.retain(
            bank_id=BANK_ID,
            content=fix_to_memory(fx),
            context="engineering fix shipped",
            timestamp=fx["date"],
            document_id=fx["id"],
            retain_async=False,
        )
        print(f"retained {fx['id']} (fix, {fx['product_area']})")
    print("Done. Bank:", BANK_ID)


if __name__ == "__main__":
    main()
