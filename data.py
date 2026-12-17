"""Synthetic history. The story: CSV export complaints pile up (Jun-Aug), engineering ships
a fix (10 Sep), and the complaint comes back later. The agent should call that a REGRESSION.

Keep the post-fix complaint OUT of this file. Paste it live in the demo.
"""
from datetime import datetime

SEED_FEEDBACK = [
    {
        "id": "FB-201",
        "channel": "support_ticket",
        "date": datetime(2026, 6, 12),
        "product_area": "reporting",
        "customer": "Meridian Logistics",
        "text": "Customer says exporting the monthly report to CSV takes 'forever' and "
        "they often give up and close the tab before it finishes.",
        "sentiment": "frustrated",
    },
    {
        "id": "FB-202",
        "channel": "app_review",
        "date": datetime(2026, 7, 3),
        "product_area": "reporting",
        "customer": None,
        "text": "3-star review: 'Good product but exporting data is painfully slow, "
        "almost unusable for our monthly close.'",
        "sentiment": "mixed",
    },
    {
        "id": "FB-203",
        "channel": "sales_call_notes",
        "date": datetime(2026, 8, 9),
        "product_area": "reporting",
        "customer": "Bluecrest Retail",
        "text": "Renewal call: finance lead said the CSV export is 'a running joke on "
        "their team' because of how long it takes, and is a reason to evaluate competitors.",
        "sentiment": "negative",
    },
    {
        "id": "FB-204",
        "channel": "support_ticket",
        "date": datetime(2026, 5, 2),
        "product_area": "billing",
        "customer": "Orinoco Foods",
        "text": "Invoice line items don't match the usage dashboard, customer had to "
        "manually recheck totals before paying.",
        "sentiment": "frustrated",
    },
    {
        "id": "FB-205",
        "channel": "social_mention",
        "date": datetime(2026, 8, 20),
        "product_area": "billing",
        "customer": None,
        "text": "Post on X: 'why does the invoice never match what the dashboard shows, "
        "checked twice this month already.'",
        "sentiment": "negative",
    },
]

# Engineering actions that the agent should remember, so it can tell if a fix held.
SEED_FIXES = [
    {
        "id": "FIX-301",
        "date": datetime(2026, 9, 10),
        "product_area": "reporting",
        "text": "Engineering shipped release 4.12 with streaming CSV export, intended to "
        "fix the slow monthly report export complaints.",
    },
]

# Paste these live in the demo (do NOT seed them):
DEMO_NEW_COMPLAINT = (
    "Support ticket from Northwind Traders: quarterly report export keeps timing out "
    "again, it was fine for a few weeks after the last update but now it's back."
)


def feedback_to_memory(fb: dict) -> str:
    who = f" from {fb['customer']}" if fb.get("customer") else ""
    return (
        f"Feedback {fb['id']} dated {fb['date']:%Y-%m-%d} via {fb['channel']}{who}, "
        f"product area: {fb['product_area']}. Sentiment: {fb['sentiment']}. "
        f"Content: {fb['text']}"
    )


def fix_to_memory(fx: dict) -> str:
    return (
        f"Fix {fx['id']} shipped on {fx['date']:%Y-%m-%d}, product area: "
        f"{fx['product_area']}. {fx['text']}"
    )
