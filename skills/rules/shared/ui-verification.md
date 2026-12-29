# UI verification: Argent, a web browser or Agent Desktop

Pick by surface and by fit, not by habit. Argent drives devices, native and RN apps, and Chromium
runtimes already on CDP. Several web browsers are installed, and no one of them is the default. The
table under "Choosing a web browser" says what each is best at. Agent Desktop is the CLI for native
desktop apps.

## Decision, first match wins

1. **Argent** (MCP `mcp__argent__*`). The thing under test is an iOS simulator, Android emulator,
   physical Android device, React Native app (Metro, Hermes, component tree, profilers), native iOS
   or Android app, Electron app, Apple TV or Android TV or Vega (Fire TV), or a Chromium browser
   already exposing CDP (`chromium-cdp-*` in `list-devices`). Also Argent when the request says
   simulator, emulator, device, tap, swipe, Metro, permissions, or "on the phone".
2. **A web browser, chosen for the job.** The thing under test is a public URL, a local web app with
   no device in play, or live-page evidence after fetch and search both failed. Pick the browser from
   the table below whose strengths match the task. When you report, name the browser and the reason
   in one clause.
3. **Agent Desktop** (CLI `agent-desktop`). The thing under test is a native desktop app with no
   CDP endpoint and no device: Finder, System Settings, a menu bar app, a native dialog or sheet.
   Run `agent-desktop skills get desktop` and `agent-desktop skills get platform` before the first
   command. It is headless by default. Add `--headed` only when I allow physical input.
4. Both could work, for example a local Next or Vite app on desktop. Use the browser that fits the
   check against the named `https://<name>.localhost` URL. Switch to Argent the moment a
   simulator, emulator, RN runtime, real device, or Electron and CDP Chrome enters the picture.

Do not use `agent-browser -p ios` or Appium Safari as a substitute for Argent. That path drives Safari
web pages on a simulator. It cannot launch native apps, describe UIKit, grant permissions, or talk to
Metro.

Do not use Argent to open a random public URL unless a CDP Chrome session is already the intended
surface.

## Argent workflow, devices and CDP apps

Read `/Users/blank/dotfiles/skills/reference/argent.md` and the matching interaction skill before device work. That procedure owns availability, discovery before every tap, running-device preference and cleanup. This rule owns surface selection, including when a source's research instructions name a different browser.

## Choosing a web browser

| Browser | Best for | Not for |
| --- | --- | --- |
| `agent-browser` CLI | Fast headless checks, scripted interaction through snapshot refs, disposable sessions, auth vault, HAR, `eval`, cloud browsers | Tasks that need my real logins or open tabs |
| Ardia (MCP `mcp__ardia__*`) | Tasks that need my logged-in sessions, cookies, or a tab I already have open | Throwaway checks. It is my real browser, so do not change account settings, send messages or buy anything unless I asked |
| T3 Code preview (`preview_*`) | Browser work I asked for and want to watch beside the chat, including recordings | Silent checks of your own edits |
| chrome-devtools MCP | Performance traces, Lighthouse, heap snapshots, network, console and CSS detail | Plain click-through checks |
| Playwright | A repeatable test that belongs in the project's test suite | One-off checks, where a throwaway script is slower than the tools above |

If the first choice cannot do a step, switch to the one that can and say why.

## Working in a web page

1. Wait on a specific element, URL or network idle. Use fixed waits only as a last resort.
2. Read the page structure (snapshot or accessibility tree) before you interact. Do not guess
   selectors or coordinates.
3. Read it again after any navigation, modal, submit, or dynamic DOM change. Old references go stale.
4. Screenshot when layout, responsive behavior, or rendering correctness matters.
5. Close the sessions and tabs you opened when the task finishes.

## After starting a local dev server

Confirm the app loads on the surface that matches the product.

Web-only desktop goes to the browser that fits the check, against the named portless URL. Mobile, RN, simulator,
emulator, Electron, or CDP Chrome goes to Argent.

Report the exact URL or the device plus app, the flow, and any failures.

## Finish against evidence before delivery

Inspect actual output against the accepted brief and relevant inspected benchmarks. Compare layout at matched viewports, exercise ordinary audience behavior, and watch actual transitions rather than inferring motion from stills. Check interruption and reduced motion where relevant. Inspect final copy in context; listen to narration when supported. A successful render or audio metadata cannot establish performance quality.

Fix finish defects within the authorized scope: places where the output fails the accepted brief, source or applicable check. Inspect again after changes. Missed opportunities are proposals unless the brief leaves that choice open; prototype them only in isolation, not in approved or reproduced work. Mention only material, relevant proposals rather than producing a mandatory suggestion list. Keep the source, comparison, experiment and observed result in task artifacts. Continue while iterations make meaningful progress within the user's budget; escalate persistent gaps or unavailable capabilities rather than silently lowering the target. Self-approval without external evidence is not a quality check.

Check every UI change in both light and dark themes, whenever the product has both. Screenshot each changed state in each theme and read both before reporting. A check in only one theme leaves the other unverified, and the closeout must say so.

Use focused app-specific checks for affected states, such as overflow, clipped content, keyboard behavior and console errors. Exact-source work also requires the comparisons in `fidelity-first`. Failed applicable checks or missing required evidence must be reported as failures or unverified properties, not softened into claims such as "looks identical" or "near pixel-perfect". Automated checks establish specific properties, not taste. Distinguish verified execution, creative judgment and user acceptance.

## One closeout

Present the result, compact evidence links, material deviations and any blocker. Include the inspected source and decision it changed when relevant, not a separate compliance report. Keep research logs and discarded attempts available in artifacts without making the user sort them. If inspection or playback is unavailable, say what remains unverified. A build, skill read or authored walkthrough does not establish that the experience works.
