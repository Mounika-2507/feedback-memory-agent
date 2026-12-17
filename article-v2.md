# My feedback agent noticed a fixed bug had come back

[Replace every [BRACKET] with what you actually saw when you ran it. Do not publish with
brackets left in. Never write the word "hackathon" anywhere in this article.]

Three months of complaints said the CSV export was slow. Engineering shipped a fix on
10 September. Then a new support ticket arrived: "quarterly report export keeps timing out
again, it was fine for a few weeks after the last update." No keyword search links that
ticket to the fix. My agent did.

## What it does

You paste a piece of customer feedback with its date. The agent recalls related feedback
from every channel, plus any engineering fixes that were logged, and returns one of three
verdicts: a new issue, a recurring pattern, or a regression, meaning the same problem is back
after a fix shipped. It also lists which channels reported it, when it was first seen, and
exactly which memories it used.

The memory is [Hindsight](https://hindsight.vectorize.io/). Groq runs the reasoning model.
Hindsight remembers, Groq reasons.

## The design decision: fixes are memories too

Most feedback tools store complaints only. The regression check needs one more thing: what
the team did about it. So a shipped fix is retained exactly like feedback, with a date:

```python
def retain_fix(text, product_area, ship_date):
    fix_id = f"FIX-{uuid.uuid4().hex[:6].upper()}"
    content = f"Fix {fix_id} shipped on {ship_date:%Y-%m-%d}, product area: {product_area}. {text}"
    hindsight.retain(
        bank_id=BANK_ID,
        content=content,
        context="engineering fix shipped",
        timestamp=datetime.combine(ship_date, datetime.min.time()),
        document_id=fix_id,
        retain_async=False,
    )
```

When a new complaint comes in, one recall call pulls both the old complaints and the fix:

```python
res = hindsight.recall(bank_id=BANK_ID, query=text, max_tokens=2048, budget="mid")
```

The model is told a verdict is a REGRESSION only if a fix memory exists for the same problem
and the new feedback is dated after the fix. It returns JSON, so the interface can show a
badge, a count and the cited memory ids instead of a paragraph.

## Before and after

Same complaint, memory off: [PASTE THE REAL OUTPUT, probably "NEW ISSUE, no history"].

Same complaint, memory on: [PASTE THE REAL OUTPUT: verdict, which FB and FIX ids it cited,
the first-seen date].

[ADD A SCREENSHOT OF EACH]

## What went wrong

[WRITE ONE REAL PROBLEM YOU HIT. Examples if true for you: the model returned text instead
of JSON, so I added a parser with a fallback; it said RECURRING instead of REGRESSION until I
made the feedback date explicit in the prompt and in the retained text.]

## Lessons

- Retain the action as well as the problem. Memory of what was tried is what makes the
  second sighting more valuable than the first.
- Put dates in the memory text itself, not only in metadata, so the model can compare them.
- Ask for structured output and keep a fallback for when the model ignores it.
- [ONE MORE LESSON FROM YOUR OWN RUN]

If you are building agents with persistent memory, the
[Hindsight GitHub repo](https://github.com/vectorize-io/hindsight) and
[Vectorize's explainer on agent memory](https://vectorize.io/what-is-agent-memory) are good
starting points. Code: [YOUR REPO URL].
