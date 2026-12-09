# Best Excuse Wins — candidate lines

Brief: one single-sentence excuse for missing a deadline, ≤140 characters.
Judged on (in order): (1) on-subject — an excuse for a missed deadline;
(2) sounds like a real excuse a person would say out loud, specific voice/detail;
(3) laugh from surprise, understatement or a sharp turn — no stock phrases, no obvious puns;
(4) lands on first reading; (5) tight, every word earns its place.

## Candidates

1. **"Sorry it's late — I finished it on Tuesday, showed it to one person, and that person showed it to Legal."**
   On-subject ✓. Deadpan office voice anyone would actually say; the specific
   detail (Tuesday, one person) builds a tiny story. The turn is "showed it to
   Legal" — understatement doing the work: nothing after Legal is ever on time,
   and it needs no explanation. Lands instantly, nothing wasted. **Winner.**

2. "I missed the deadline because my laptop died, my charger quit in protest, and the cloud chose that exact hour to stop believing in me."
   Sayable and escalating, but the triple-failure pile-up is a familiar comedy
   shape, and "stop believing in me" tips into whimsy rather than a sharp turn.

3. "I know it's late — I spent the weekend training my replacement, and then he quit, so technically I've been covering two jobs."
   Good turn ("covering two jobs"), real voice. Slightly long, and the laugh
   depends on the listener picturing the whole HR saga — a half-beat slower
   than #1.

4. "The doc was ready Thursday; then my manager asked for one small change, and the change had dependents."
   Very tight and very programmer-true, but "dependents" is a double-meaning
   pun, and the brief explicitly discounts obvious puns. Strong runner-up.

5. "Apologies for the delay: the meeting about this deadline ran so long that it became the reason for the next one."
   Neat recursive idea, sayable. The laugh is more "clever" than funny — it
   reads written rather than spoken.

6. "My dog didn't eat my homework — he ate the password-reset email, and IT hasn't forgiven either of us."
   Riffs on the most stock excuse there is; even with the modern twist, the
   brief says stock excuses fall away early. The dog framing costs it.

7. "It was done early, actually; then someone wrote 'quick question' in the thread, and it became a redesign."
   Relatable and specific, but "quick question → redesign" is a well-worn
   office meme by now; the turn is expected by the second clause.

## Pick

Candidate 1 goes in `main.py`: the most sayable voice, the sharpest
understated turn, zero wasted words, and it survives being read cold.

## Round 2

A second drafting pass, aiming specifically at the winner's structure:
a small chain of events that ends somewhere worse than it started.

1. "Sorry — I sent it on time, just to the version of you that still worked here in March."
   The strongest challenger. One clean pivot, very sayable, and "the version
   of you" is a genuinely funny phrase. But it is a single joke rather than
   an escalation, and "version of you" takes a half-beat to parse — the
   winner's three beats each land instantly.

2. "I had it in before the deadline, technically; then my boss read the first line and asked me to make it 'less honest.'"
   "Less honest" is a sharp, true turn and the voice is real. It loses on
   shape: the laugh sits mid-sentence in the quote, and the line ends on a
   period instead of a punch — the winner saves Legal for the last word.

3. "Sorry it's late — it's been done since Friday, but every time I went to send it, someone replied-all to ask if it was done yet."
   Recursive office pain, completely sayable. But reply-all pile-ons are a
   well-worn office complaint, and at ~130 characters it spends words the
   winner doesn't need.

4. "Sorry — the file was finished Thursday, but it spent the weekend in a folder only Dave can open, and Dave was on a silent retreat."
   The most specific detail of the round (Dave, the silent retreat) and a
   warm laugh. Warm is the problem: it reads charming rather than deadpan,
   and the delay is Dave's fault, not a chain the speaker set in motion.

5. "It's late because I sent the draft to the one person who could approve it, and he's been in 'focus mode' since March."
   Closest in structure to the winner — one person, one worsening detail —
   but "focus mode" is softer than "Legal": everyone knows exactly what
   Legal does to a timeline, while focus mode needs a beat of goodwill.

**Decision: keep the round-1 winner.** Two challengers (1 and 2) are real
contenders, but both trade the winner's instant, escalating three-beat
landing for a single pivot. The Legal line still reads fastest cold, and
fastest is what this brief rewards first. `main.py` keeps the line; its
docstring now documents the construction and the 104-character count.
