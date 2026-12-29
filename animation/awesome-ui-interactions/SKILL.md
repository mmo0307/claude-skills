---
name: awesome-ui-interactions
description: Adds polished small interactions (buttons, toggles, inputs, menus, loading and empty states) to an interface by porting working examples from the awesome-ui-interactions collection of plain HTML, CSS and JavaScript. Use when building or restyling a web page or app screen, when the user asks for hover, press, loading, menu or other micro-interactions, or when an interface looks generic or AI-made.
license: MIT
---

# Awesome UI interactions

Use this collection as the reference for the small interactive details in whatever the user is building, so it doesn't end up looking like every other AI-generated interface. If it isn't clear what they want built, ask first.

## Where the files are

- **Installed as a full clone:** `CATALOG.md`, `components/` and `src/` sit next to this file. Read them from there.
- **Only this file is installed:** read the same paths from `https://raw.githubusercontent.com/shifulegend/awesome-ui-interactions/40094047551d09eda05bc3aa139e5974ad91722c/`.

Every interaction runs live at https://shifulegend.github.io/awesome-ui-interactions/

## Steps

1. **Find candidates.** `CATALOG.md` lists every interaction by category, with a one-line description and its folder. It is long, so search it for the control you need instead of reading it all.
2. **Pick few.** For each control or moment in the interface (buttons, toggles, inputs, menus, loading, empty states and so on), pick the interaction that fits best. One or two good details per screen beat decorating everything.
3. **Port, don't paste.** Read the `style.css` and `script.js` in the interaction's folder and rewrite them for the user's stack.
   - Keep the behaviour, the keyboard support, the ARIA attributes and the `prefers-reduced-motion` handling.
   - Replace the shared helpers (`q`, `drag`, `ic` and the rest in `src/core.js`) and the colour tokens in `src/core.css` with the project's own.
4. **Match the project.** Use its existing colours, fonts and spacing.
5. **Check it.** Try each interaction with a mouse, with the keyboard alone and with reduced motion turned on. Say so if you couldn't run it.
6. **Report.** List the interactions you used, by number and name, and where each one went.

## Avoid

- Purple-to-blue gradients everywhere
- Glassy cards on every surface
- Emoji standing in for icons
- A wall of identical rounded cards
- Bouncing on things that don't need attention
