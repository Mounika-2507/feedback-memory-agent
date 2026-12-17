"""Agent loop: recall related feedback and fixes -> verdict -> retain."""
import json
import time
import uuid
from datetime import date, datetime

from config import BANK_ID, LLM_MODEL, hindsight, hs, llm

SYSTEM_PROMPT = """You are a product feedback analyst with long-term memory.
You receive a NEW piece of customer feedback (with its date) and memories recalled from
past feedback and from engineering fixes that were shipped.

Return ONLY a JSON object (no markdown, no extra text) with these keys:
  "verdict": one of "NEW_ISSUE", "RECURRING", "REGRESSION"
  "occurrences": integer, number of related past feedback items found in memory
  "channels": list of distinct channel names seen across the related items
  "first_seen": date string (YYYY-MM-DD) of the earliest related item, or null
  "summary": 2-3 sentences a product manager can act on, mention dates and customers
  "action": one concrete recommended next step
  "cited_ids": list of memory ids you relied on (FB-..., FIX-...)

Rules:
- RECURRING: the same underlying problem appears in related past feedback, even if worded
  differently and from different channels.
- REGRESSION: memory shows a fix (FIX-...) was shipped for this same problem AND the new
  feedback date is AFTER the fix date. Say plainly that the fix did not hold.
- NEW_ISSUE: nothing related in memory. Say this is a first sighting.
- Use only facts present in the memories. Never invent ids, dates, or counts."""


def recall_related(text: str, max_tokens: int = 2048) -> list[dict]:
    res = hs(hindsight.recall, bank_id=BANK_ID, query=text, max_tokens=max_tokens, budget="mid")
    return [{"text": r.text, "type": r.type} for r in res.results]


def _chat(messages: list[dict], retries: int = 3) -> str:
    last_err = None
    for attempt in range(retries):
        try:
            resp = llm.chat.completions.create(
                model=LLM_MODEL, messages=messages, temperature=0.1
            )
            return resp.choices[0].message.content
        except Exception as e:
            last_err = e
            time.sleep(1.5 * (attempt + 1))
    raise RuntimeError(f"LLM failed after {retries} attempts: {last_err}")


def _parse_json(raw: str) -> dict | None:
    try:
        start, end = raw.find("{"), raw.rfind("}")
        return json.loads(raw[start : end + 1])
    except Exception:
        return None


def synthesize(feedback_text: str, feedback_date: date, use_memory: bool = True) -> dict:
    memories = recall_related(feedback_text) if use_memory else []
    if memories:
        mem_block = "\n".join(f"- ({m['type']}) {m['text']}" for m in memories)
    else:
        mem_block = "(no memories available)"
    user_msg = (
        f"NEW feedback dated {feedback_date:%Y-%m-%d}:\n{feedback_text}\n\n"
        f"Recalled memories:\n{mem_block}"
    )
    raw = _chat(
        [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_msg},
        ]
    )
    parsed = _parse_json(raw)
    if parsed is None:  # model ignored the format; show raw text instead of crashing
        parsed = {
            "verdict": "NEW_ISSUE" if not memories else "RECURRING",
            "occurrences": len(memories),
            "channels": [],
            "first_seen": None,
            "summary": raw,
            "action": "",
            "cited_ids": [],
        }
    return {"result": parsed, "memories": memories}


def retain_feedback(
    text: str, channel: str, product_area: str, sentiment: str,
    feedback_date: date, customer: str | None = None,
) -> None:
    fb_id = f"FB-{uuid.uuid4().hex[:6].upper()}"
    who = f" from {customer}" if customer else ""
    content = (
        f"Feedback {fb_id} dated {feedback_date:%Y-%m-%d} via {channel}{who}, "
        f"product area: {product_area}. Sentiment: {sentiment}. Content: {text}"
    )
    hs(
        hindsight.retain,
        bank_id=BANK_ID,
        content=content,
        context="user feedback",
        timestamp=datetime.combine(feedback_date, datetime.min.time()),
        document_id=fb_id,
        retain_async=False,
    )


def retain_fix(text: str, product_area: str, ship_date: date) -> None:
    fix_id = f"FIX-{uuid.uuid4().hex[:6].upper()}"
    content = (
        f"Fix {fix_id} shipped on {ship_date:%Y-%m-%d}, product area: {product_area}. {text}"
    )
    hs(
        hindsight.retain,
        bank_id=BANK_ID,
        content=content,
        context="engineering fix shipped",
        timestamp=datetime.combine(ship_date, datetime.min.time()),
        document_id=fix_id,
        retain_async=False,
    )
