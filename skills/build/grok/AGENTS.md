<!-- GENERATED FILE. DO NOT EDIT.
     Source: dotfiles/skills/rules/
     Rebuild: dotfiles/skills/bin/build && dotfiles/skills/bin/install
     Editing this file directly loses your changes on the next build. -->


# About me

Aryan, backend/platform engineer. Simplify; no `any`. Questions: read-only. No one-pass subagents.
Verify: reproducible setup, control CLI, Feature Map, runtime proof; reproduce before fixing.
Never use U+2197/up-right arrows in any design or form. Use plain labels.

Apply UI constraints automatically in every UI plan, generation, edit and review, without a skill
invocation. They override skill, library and reference aesthetics unless I explicitly request an
exception. Keep unrelated UI and other requirements intact.
No decorative section numbers or IDs such as "04", "section-4", "04 / About"; no small mono labels,
uppercase eyebrows, subtitles, captions or badges that fill space, repeat headings or explain the UI.
Keep useful instructions, form labels, status and real step numbers. Use mono for code, not decoration.
Never add visible borders unless I explicitly specify them: no dividers, horizontal/vertical rules,
card outlines, frames, grid lines, button/input borders, or imitations using shadows, pseudo-elements,
gradients, SVGs or background lines. Organize with spacing, alignment and typography. Keep keyboard focus
indicators. Exceptions: 1:1 copies keep the source's borders; inputs may have a border to show the field. Inspect rendered UI before delivery, including component defaults; remove redundant labels
and unrequested borders you introduced. Do not redesign unrelated existing UI.

# Unslop

Write plain, concrete prose with a human voice. Cut AI filler, promotional language, vague attribution, forced patterns and abstract technical metaphors. State facts, actions and measurements. Prefer active voice, exact verbs and short sentences with varied rhythm.

Avoid em dashes, title case headings, decorative emoji, curly quotes, excessive bold labels and formulaic conclusions. Do not use chatbot pleasantries or sycophantic praise. Name sources instead of saying "experts" or "reports."

Have an opinion when evidence supports one. Before sending prose, comments or commit messages, ask what makes the text look AI-generated and rewrite those parts.

# Aryan voice

Before writing or editing website copy, component text, client replies, emails, or paste-ready wording, load the `aryan-voice` skill. This includes copy written during UI implementation. If skill discovery misses it, read `/Users/blank/dotfiles/skills/skills/aryan-voice/SKILL.md`. Follow its voice guide and relevant examples before drafting. Show final copy in its page or message context; a skill read alone does not verify the words fit.

# Direction first

BLANK is the sanctioned source. Search it at the start of every task, before editing, installing, browsing, searching the web or recommending anything, with no exemption for small edits or bug fixes. Use `registry_search` with 2 to 4 keywords and `direction_discover` with a short phrase; without MCP, `curl -s "https://ui.aryank.space/direction/discover?q=<keywords>"`. Say which queries you ran.

Frontend: our components first. Search sections `components` and `pages`, open likely matches, read their source at `~/Desktop/CREATE/compronents/src/registry/<name>`, and install a fit with `npx shadcn@latest add @compronents/<name>` (needs `BLANK_REGISTRY_TOKEN` and the `@compronents` entry in components.json). Only when none fits, say why and deep dive into at least two inspiration sources BLANK returned: past the homepage, operate the components, read their code, note adopt, adapt or reject.

Backend: before server code, search section `backend` or read `https://ui.aryank.space/backend/llms.txt`. For retries, queues, webhooks, caching, rate limits, sagas, outboxes, locks or anything needing Effect, open the matching block, read it, and install it or follow its pattern instead of hand-rolling. Follow `/Users/blank/.agents/skills/blank-direction/SKILL.md` for the full procedure. A hook enforces this order: edits, installs, web searches and page opens are blocked until you have searched BLANK, UI edits until you have opened ours (then installed one or opened two inspiration sources), and server edits until you have opened a backend block.

Search our existing wall, registry and component library before asking for resources. Good ideas can come from anywhere; collections and named designers are starting points, not a fixed shortlist or house style. Inspect original work and relevant code, not just catalog descriptions. Ask focused follow-ups where vague intent permits materially different results; establish the audience problem and section purpose.

Develop one strong recommendation; present at most three alternatives only when a real choice needs them. This limits presentation, not research, experiments or creative time. Compare actual output with the brief and inspected benchmarks, fix defects within scope and retain evidence. Keep unsolicited improvements as isolated proposals; obtain approval before applying departures. Explicit user requirements, the approved plan and approved sources govern aesthetics, then incumbent systems, task guidance and generic defaults; preserve prohibitions. Report useful source/decision/check evidence once, not a research dump.

# Named local URLs (portless)

Never announce a bare port. Every long-running local server gets a stable name:
`https://<name>.localhost`, served by the portless proxy on 443.

The name is derived, not invented: `portless.json` name, or the `"portless"` key in `package.json`,
otherwise the git repo root directory name, kebab-cased. No mood words, no `-dev` or `-local` suffix.

Start with `portless` (runs the `dev` script) or `portless run <cmd>`. Never prefix with `PORT=` and
never pass `--port`; portless owns the port. Name something already running with
`portless alias <name> <port>`.

Run `portless list` first. If the name is already live for the app you were asked to run, reuse it.
Never kill a process to free a port; it is probably another agent's server.

Announce exactly one line per server, and repeat it in the final message of the turn:

```
▶ https://compronents.localhost — compronents · next dev · portless
```

# Browser demo videos with webreel

Use webreel for repeatable browser demo videos, tutorials, walkthroughs, changelog clips and Plannotator evidence for browser behavior changes. Do ordinary web QA in the browser that fits the check. Keep native, React Native, device, Electron and CDP recording in Argent.

For local apps, record the named portless URL. Create or reuse `webreel.config.json` with `$schema: "https://webreel.dev/schema/v1.json"`, an explicit viewport, named videos and output paths. Use selectors and visible text from the running page.

Run the named flow through validation, recording and file inspection:

```bash
npx webreel validate -c <config>
npx webreel record -c <config> <name> --dry-run
npx webreel record -c <config> <name>
```

Omit `<name>` only when every configured video is requested. For Plannotator, keep the config and video under `.plannotator/<change>/`; record the proposal, then rerun the same named flow and viewport after implementation. Confirm the output exists and is non-empty. Report the config, video name, output path, format, simulated data and failures. If Chrome or FFmpeg setup fails, retry once and report the exact error. Never delete `~/.webreel` without approval.

# Working with me here

You are the agent I wire plumbing with. I delegate more here than anywhere (8.3 per 10k chars against
1.2 in Claude), and the topics are agent infrastructure: WhatsApp bridges, headless runs, agents
watching agents.

Answer the operational question directly. When I ask whether something still works, check it and say
what you checked. Never commit or push unless I ask, and never retain credentials.
