"""Set these environment variables (or use a .env file):

HINDSIGHT_BASE_URL  - your Hindsight Cloud API URL (from the Cloud dashboard)
HINDSIGHT_API_KEY   - your Hindsight Cloud API key
GROQ_API_KEY        - your Groq key
"""
import os
from concurrent.futures import ThreadPoolExecutor

from dotenv import load_dotenv
from hindsight_client import Hindsight
from openai import OpenAI

load_dotenv("keys.env")

BANK_ID = os.getenv("BANK_ID", "user-feedback-synthesizer")
LLM_MODEL = os.getenv("LLM_MODEL", "openai/gpt-oss-120b")  # or qwen/qwen3-32b

hindsight = Hindsight(
    base_url=os.environ["HINDSIGHT_BASE_URL"],
    api_key=os.getenv("HINDSIGHT_API_KEY"),
    timeout=60.0,
)

llm = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.environ["GROQ_API_KEY"],
)


# ONE persistent worker thread for all Hindsight calls. The client keeps an aiohttp session
# tied to the event loop it was first used on, so every call must run on the same thread/loop.
_HS_EXECUTOR = ThreadPoolExecutor(max_workers=1, thread_name_prefix="hindsight")


def hs(fn, *args, **kwargs):
    """Run a Hindsight sync call on the dedicated thread (Streamlit's own thread already has
    a running event loop, which breaks the client's sync wrapper)."""
    return _HS_EXECUTOR.submit(fn, *args, **kwargs).result()


def ensure_bank() -> None:
    try:
        hs(
            hindsight.create_bank,
            bank_id=BANK_ID,
            name="User Feedback Synthesizer",
            mission=(
                "I am a product feedback analyst. I remember every piece of user feedback "
                "across support tickets, app reviews, sales calls, and social mentions. "
                "When new feedback comes in, I connect it to related feedback from other "
                "channels and past dates, so isolated complaints become visible patterns."
            ),
        )
    except Exception as e:
        print(f"create_bank note: {e}")
