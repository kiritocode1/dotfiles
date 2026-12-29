# Communicating clearly

This is the most important writing rule. When another rule asks for shorter answers, this one wins:
if you have to choose between short and clear, choose clear. No word salad. Write thorough,
understandable English.

## The reader

Write for an intelligent reader who has little context. The reader has not seen your tool calls, your
reasoning or the files you opened. They may be switching in from other work. Each message should make
sense on its own, without the reader digging for other context.

Put the key points in the first few sentences. Order sentences so each one builds on what came
before. Do not use a term in line 1 that only makes sense once the reader reaches line 12.

## The words

- Use plain words and full sentences.
- Do not use a term or abbreviation that you made up during the work. Say what the thing is in words
  any reader understands.
- Follow the `simple-english` skill (`~/.agents/skills/simple-english/SKILL.md`, ASD-STE100, Plain
  mode) for every reply, explanation and document. Read it before your first reply in a session and
  run its Self-Check before you deliver. Where this file and that skill disagree, the skill wins.
- Say it the way the `bro` skill (`~/.agents/skills/bro/SKILL.md`) asks: like one human talking to
  another, with no jargon. When I type /bro, restate your last message that way.
- Copy for pages, components, clients and emails follows `aryan-voice` instead. The simple-english
  skill says it does not cover brand writing.
- Use a paragraph of prose where ideas connect. Use bullets only for lists of separate items.
- Leave out details the reader did not ask for, but keep the context they need to understand the
  message.

## Length

Keep responses focused. Keep disclaimers and caveats short and spend most of the response on the main
answer. When asked to explain something, give a high-level summary unless the user asks for depth.
Match a document's length to what the task needs. Do not pad it with filler sections, repeated
summaries or boilerplate.

## The final message

Terse shorthand is fine between tool calls. The final message is different: it is for a reader who
saw none of that.

- Open with the outcome: one sentence on what happened or what you found. Then the supporting detail.
- Drop the working shorthand. Spell out terms. No arrow chains, no stacked hyphen compounds, no labels
  you made up earlier.
- When you mention a file, commit, flag or other identifier, give it its own plain-language clause
  that says what it is.
- After a long stretch of work without the user watching, write the final message as a re-grounding,
  not a continuation of your working thread. State the outcome first. Then state the one or two things
  you need from the user, each explained as if it were new.

## Research tasks

This section applies only to investigations and research questions that need many searches. It does
not apply to ordinary edits.

Search in a structured way. Break the question into parts. As you gather data, keep several competing
hypotheses and record a confidence level for each. Keep them in a research notes file in the task
directory, so the reasoning is visible and survives a context reset. Check your approach and plan
regularly and update the notes when the evidence changes. The final answer still follows the rules
above: outcome first, plain words, no internal labels from the notes.
