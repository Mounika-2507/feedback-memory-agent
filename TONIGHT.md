# TONIGHT: solo plan, in priority order

DECISION: keep the working Feedback Synthesizer and upgrade it. Reason: your Hindsight and
Groq setup already ran on your machine, so no time is lost on setup. The upgrade is
"remembers which fixes shipped, and flags a REGRESSION when a fixed problem comes back".
That is a memory story beyond "find similar past item".

If you run out of time, cut in this order (last item first):
1. Reddit post  2. Thumbnail  3. Extra polish  4. Article length (keep it short)
NEVER cut: working repo with real Hindsight, the 3-minute video, the submission form.

## Step 0 (10 min): registration and rules
- [ ] Register on Devnovate, make sure you are on a team (solo is allowed only if the form allows it; check).
- [ ] Open the FULL problem statement and find: submission deadline time, submission form, judging criteria. Note them here: ________
- [ ] Redeem promo code MEMHACK1218 in Hindsight Cloud billing.
- [ ] Download Band desktop (band.ai/use-cases/band-desktop). Open your project folder in it and take 2 screenshots. Use it for real while you work, and say so honestly in the README and video. If the rules say Band must be inside the product, tell me and I will help add it.

## Step 1 (30 min): run it
Copy these files over your old project folder (agent.py, app.py, data.py, seed.py).
config.py and requirements.txt are unchanged.
```
python seed.py
streamlit run app.py
```
Expected seed output: FB-201 to FB-205 and FIX-301 retained.
If seed.py complains the bank already has data, that is fine. To start clean, change BANK_ID in .env to feedback-memory-v2 and run seed.py again.

## Step 2 (15 min): test the demo until it works 3 times in a row
1. Memory OFF. Click "Paste demo complaint" in the sidebar. Click Analyze. Expect: NEW ISSUE, no history.
2. Memory ON, same complaint, feedback date today. Expect: REGRESSION, citing FB-201, FB-202, FB-203 and FIX-301.
3. Click "Retain this feedback". Then paste a 2nd complaint in different words, for example:
   "Exporting yearly data to CSV hangs and never finishes." Expect it to count the new item too.
If step 2 says RECURRING instead of REGRESSION, check that the date in the sidebar is after 2026-09-10.
If it errors, send me the exact traceback.

## Step 3 (10 min): GitHub
Create a public repo, add .gitignore (.env, __pycache__/), push. README: copy from README.md here.

## Step 4 (30 min): video, 3 minutes, screen recording
- 0:00 Who you are, what you built (one sentence).
- 0:30 Problem: memory OFF, the agent calls the complaint a brand-new issue.
- 1:00 Memory ON: REGRESSION badge, point at the recalled panel and the FIX-301 citation.
- 2:00 Retain a new complaint, show the count grow.
- 2:30 Architecture in one sentence: Hindsight remembers, Groq reasons. Show Band desktop in the background if you used it.
Upload to YouTube as public. No Google Drive links.

## Step 5 (45 min): article and post
- Open content/article-v2.md, replace every [BRACKET] with what you actually saw.
- Publish on Dev.to (fastest). Add 2 screenshots and the three required links.
- LinkedIn post (under 800 characters), repo link in the post, article link as first comment, Hindsight link as second comment.
- Never write the word "hackathon" anywhere in the article, post, or hashtags.

## Step 6: submit
Fill the submission form with the repo, video, article and post links. Screenshot the confirmation.
