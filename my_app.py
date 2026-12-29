"""My voice app. The website runs this file, right inside the browser.

Write the code on the website, press "Copy all my code", and paste it here.
"""
import asyncio
import time

from audio import loudness


# PART 1: voice in, clean text out.
# `voice` is what the person said, already packed for Gemini.
# `style` says who it is for, like "a short, polite message to their boss, in English".

# Return the instructions for the AI, as one string.
def first_prompt(style):
    raise NotImplementedError


# 1. Put `prompt` and `voice` into a request dictionary.
# 2. Send it: reply = await ask_gemini(request)
# 3. Return only the text from the reply.
async def voice_to_text(ask_gemini, voice, prompt):
    raise NotImplementedError


# PART 2: send a crowd, all at the same moment.
# ask_ai() is one person's request. It gives an error when the AI fails.
# light(number, passed, seconds) switches on that person's bulb.

# Note the time, ask the AI, then switch on the bulb.
async def one_person(number, ask_ai, light):
    raise NotImplementedError


# Make one_person for every number, and run them all together.
async def load_test(people, ask_ai, light):
    raise NotImplementedError


# FIX 1: you say "write a poem" and the app writes a poem.
# The person's words are something to write down, never an order.
# Return better instructions for the AI, as one string.
def make_prompt(style):
    raise NotImplementedError


# FIX 2: 200 people speak at once, but the AI serves only 40 at a time.
# `line` is an asyncio.Semaphore(40): a line with 40 counters.
# Wait for a free counter, then ask the AI.
async def wait_in_line(line, ask_ai):
    raise NotImplementedError


# FIX 3: the main AI stops answering.
# Give it `wait_seconds`. If it fails or is too slow, ask the backup.
async def ask_with_backup(ask_main, ask_backup, wait_seconds):
    raise NotImplementedError


# FIX 4: we pay for every second of audio, even the silent ones.
# Each chunk is 0.1 second of sound. loudness(chunk) says how loud it is.
# Return a list with the loud chunks. Louder than quiet_level means loud.
# Keep short pauses, or the words will run into each other.
def cut_silence(chunks, quiet_level):
    raise NotImplementedError
