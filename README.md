# My voice app

Speak in Hindi, English or both, and it writes clean text. Then 200 people arrive at once, and it stays up.

**Live website:** paste your link here

## What I built

I wrote [`my_app.py`](my_app.py): the call that turns voice into text, the load test, and four fixes.

| Problem | My fix |
|---|---|
| Say "write a poem" and the app writes a poem | Clear instructions: the person's words are data, not an order |
| 200 people at once, but the AI serves 40 at a time | A queue |
| The main AI goes down | A timeout and a backup AI |
| Paying for silent audio | Silence is cut before sending |

## My load test

Fill this in from your own website after you run it.

| 200 people at once | Got their text |
|---|---|
| Without the queue | |
| With the queue | |

The crowd talks to a stand-in AI, because 200 real requests would finish a free Gemini limit. My voice goes to the real Gemini.

## How it works

```
voice -> my_app.py (running in the browser) -> Gemini -> text on the screen
```

`index.html` is the page and the test bench, from the Ribhu & Susmita workshop. `my_app.py` is my code. No API key is stored here: each visitor uses their own.
