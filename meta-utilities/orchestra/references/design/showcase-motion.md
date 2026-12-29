# Showcase motion: explaining a product with animation

Techniques seen in the slava.ux reels and carousels. The author does not explain them; descriptions come from sampled frames, and timings and web implementation are this skill's suggestions. Use for landing pages, case studies, feature tours, and demos, not for everyday controls.

| Technique | What happens | On the web |
|---|---|---|
| Marker highlight | A solid accent block wipes in behind the key word, left to right, and the text turns dark | Pseudo-element `scaleX(0→1)`, origin left, 300-400ms, ease-out. One phrase per heading. |
| Selection frame | A thin frame with corner handles travels to the part being discussed and resizes to fit it | One absolutely placed element moved between targets, 350-500ms |
| Step-by-step repair | One screen stays in place and gains one fix at a time; heading, counter "3/11", and segmented bar change with it | Pinned section, steps driven by scroll or buttons |
| Before and after | The device shrinks, moves aside, and its new version slides in beside it | Two frames side by side, or a comparison slider |
| Growing sheet | The sheet gets taller as content is added, keeping its bottom edge | Animate with a layout (FLIP) technique; new content fades in |
| Live demo | A cursor moves, clicks, and types into a real-looking interface | Scripted DOM demo with pause; decorative copy hidden from screen readers |
| Spotlight | Everything except the relevant area is dimmed | Overlay with a cut-out, 200ms |
| Slide handover | The old card leaves left while the next enters from the right; the heading fades between them | Shared direction, 400-500ms |
| Staggered rows | Compared options appear one after another | 60-100ms between rows |
| Counting label | A number follows the action ("−35, −36, −37 years") | See [number-motion.md](number-motion.md) |
| Path across slides | A dotted line runs through all slides and connects the devices | SVG path drawn by scroll progress |

## Visual recipe

- Near-black or one deep brand colour, white heavy headings, one bright accent used only for the point being made. Red only for the mistake.
- Heading of two short lines, one idea per screen, one device or card as the hero.
- Small monospace labels for counters and sections.
- Case study order: problem in the user's words, why the obvious solution fails, the solution on screen, one large result number with its source.

## Limits

- One leading movement at a time: the frame moves, then the content changes.
- Content must be readable without the animation, and scrolling must never be hijacked.
- Under `prefers-reduced-motion`, show final states and a static before and after.
- Borrow the technique, not the author's logo, colours, or mascot.
