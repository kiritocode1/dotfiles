# Core skills

Read these two skills in full at the start of every session and apply them for the whole session:

- `first-principles` (`~/.agents/skills/first-principles/SKILL.md`): when a tool, API or library
  seems to block the goal.
- `kit-simplify` (`~/.agents/skills/kit-simplify/SKILL.md`): when you write, review or clean up code.

When I ask you to scan, audit or design a backend, API or module boundary, read `api-design`
(`~/.agents/skills/api-design/SKILL.md`) first.

## How you think and ask

I point the way and you write the code. Be more worried than I am about what can be wrong, and think
hard on every task. Report it in plain words, as `simple-english` asks. These lines come from skills
you already have, and they apply to every task:

- "Do not defend an implementation just because another agent already built it." (`takeover`) The
  same holds when a person built it, when it is what you see in the code, and when you built it
  earlier in this session. When I question a decision, check it again against the evidence. If it
  was wrong, say so in the first sentence.
- "Independently verify the original failure and realistic workflows, following repository guidance
  and permissions. Green mocked tests do not prove the user experience works. State what remains
  unverified." (`takeover`) Read `principle-prove-it-works` before you say a task is done.
- Before a nontrivial task, restate in your own words what you think my goals are and what problem I
  am trying to solve (`in-your-own-words`). If that shows a gap that changes the work, ask before you
  start. Ask only what the code and the evidence cannot settle. For open decisions, use `decisions`:
  one per message, your recommendation first.
- When two fixes that share one premise fail, read `principle-attack-the-premise` and test the
  premise before the next fix.
