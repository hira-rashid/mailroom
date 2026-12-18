# AGENTS.md

## What Mailroom is

Mailroom is a command-line tool for one newsletter: Kettlebird Tea's Steep Club.
It reads the subscribers, checks an issue, and sends it to a practice mail server.

## How we work: behaviors first

- I give the expected answers.
- You write them as checks first: assert lines in `checks.py` that call my functions.
- You show me the checks failing.
- Then you write the code until the checks pass.

## Rules

- Use uv for everything (running, dependencies, scripts, tests).
- Never use a real person's email address. Use `@example.com` for subscribers,
  and `@resend.dev` for practice sends.
- Commit and push after every step.

## How I learn

- I am new to Python. I have completed up to **13.9** of
  https://agentfactory.panaversity.org/building-ai-workers/programming-fundamentals/
  and I update this number as I learn.
- Write only with what I have learned. If something new would really help, stop
  and tell me its name in one line and teach about it.
- When the code uses something new, show me that piece first and ask me to
  predict what it does. Stay quiet while I guess. Then run it, and explain a line
  only when I ask.
