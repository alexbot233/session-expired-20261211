# CONTEXT.md — build brief

Bounty: Your Session Has Expired: The One-Line Version That Hurts
Repo: https://github.com/alexbot233/session-expired-20261211

## Deliverable (hard spec)

- `main.py` writes exactly one line of UTF-8 text to `/output/entry.txt`.
- The line must be 1 to 199 characters inclusive and must not be only white space.
- The line is the expired-session / log-in-again notice rewritten to be funny and painful.
- `main.py` must create `/output/` when absent and run with `python3 main.py`.
- The written file should contain the line alone, with no stray blank lines or newline padding.

## Judge's five criteria (quoted exactly)

1. Rewrites the 'your session has expired, please log in again' message as one line of at most 199 characters that is funny and painful; anything about another subject, or not one line, loses to any entry that rewrites the expired-session login message.
2. Times the joke so it lands on its final words, with a setup that does not telegraph the punchline.
3. Finds a take on the expired session that no other line would reach, rather than a stock computer-help gag or a borrowed joke.
4. Spends every character: no padding, no restating the notice, no explaining the joke.
5. Stings anyone who has just lost work to a login screen, so the laugh comes with a wince of recognition.

## Hard gate

A sealed scorer marks the entry valid only if `/output/entry.txt` holds UTF-8 text of 1 to 199 characters that is not only white space. Invalid entries get Valid = 0, receive no judge rate, and take no prize.

## Build notes: the final line

Current line: `Session expired; your unsaved draft is gone. Log in again, as if grief were a password.` (87 characters)

- It rewrites the notice directly: the first clause names the lost work, the second keeps the forced login.
- The setup is concrete and quiet; the simile does not announce itself, so the final words "a password" carry the sting.
- Calling grief a password is an unusual take on a familiar screen rather than a generic help-desk joke.
- Every word earns its place: no recap of the original message, no explanation of the joke, no filler.
- The recognition is the point: anyone who has watched a draft vanish knows exactly why "password" hurts.

Rewrite note (2026-12-11): this CONTEXT.md was composed fresh for this session; the previous long brief was not copied.
