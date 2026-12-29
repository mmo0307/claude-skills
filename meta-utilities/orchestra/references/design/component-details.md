# Component details: micro-interactions, tables, dashboards

Distilled from 88 reels and the carousels of web_balash (Instagram, read December 2026). Behaviour comes from speech and sampled frames; durations and web implementation without a stated source are this skill's suggestions. The author's claims were not checked. Basic control choice is in [interface-patterns.md](interface-patterns.md), whole pages in [website-craft.md](website-craft.md).

## Micro-interactions

| Component | Behaviour | Watch for |
|---|---|---|
| Button | Hover: slight growth, stronger shadow, or edge light. Press: shrinks a little, shadow moves inward. Strong ease-out (quart-out), not linear. | One effect per state, not all at once |
| Like | Colour spreads from the centre, one light bounce, only the changed digit of the counter rolls | Show the result at once, roll back if the server refuses |
| Tabs | One soft highlight slides to the chosen tab; its label unfolds while the others move aside | Icon-only tabs need accessible names |
| Search field | Example queries rotate in the placeholder; on focus the field lifts and gets an outline; clear button appears after the first character; suggestions after the first letters | Keep a real label; stop rotation on focus |
| One-time code | Submits after the last digit, fills from SMS (`autocomplete="one-time-code"`). Wrong: short shake, message, then cells clear. Right: cells merge into a tick. | Clearing is an exception for codes; other fields keep their text |
| Quantity stepper | Changes on press. Held: pause ~400ms, then repeats faster and faster; stops on release; respects minimum and maximum; total updates live | Also stop on pointer cancel and blur; allow typing the number |
| Number ruler | Draggable scale with snapping and inertia, large number above, light motion blur | For approximate values. For exact ones add an input. |
| Slider | Alone only for rough values; for an exact number, slider plus text field | Keep both in sync |
| File upload | Type and size limits shown before choosing, checked before sending, progress in percent | |
| Deleting from a list | The row fades but its space stays until the pointer leaves, then the list closes up. Nothing moves under the cursor. | On touch and keyboard close after a short delay and move focus sensibly |
| Scroll area inside a page | Scrolls only if the gesture began inside, passes scrolling to the page at its end, shows a cut or faded edge | Do not set `overscroll-behavior: contain` here; it is for modals |
| Image carousel | Thumbnails instead of dots, video among them | Dots suit onboarding steps; make them at least 8px |
| Card without a background | Hover shows a second photo | Touch users need another way to see it |

Sound on focus, tabs, or scales is an extra: off by default, only after a user action, never the only signal.

## Transitions between screens

| Relation | Transition |
|---|---|
| Same structure, new content (tabs, filters) | Content changes in place, frame stays still |
| One level deeper (list to item) | Moves forward, and back in the opposite direction |
| Same object grows (card to page, mini-player to full) | Shared element transforms into the next state (View Transitions API or FLIP) |

## Perceived speed

- Skeleton matches the real content, shimmer in reading direction.
- Optimistic update for likely successes, with rollback and a message on failure. Not for payments.
- A progress bar may start fast and slow down, but must not claim false completion.

## Forms

- Error appears after leaving the field and disappears as soon as it is fixed. The text is specific: "The address has no @".
- Phone: country code visible, spaces added automatically, confirmation that the number is valid before submitting.
- Long forms: steps with the current and finished ones marked, or groups by meaning (direction, dates, passengers). First ask what changes the rest (one way or return).
- Related fields can share one container, such as from and to with a swap button on the border.
- Labels above the field are the default. Floating labels are acceptable to save height, with fields of at least 56px and the label always visible after input.
- Sign-in: quick services first, email folded into one button, actions low on the screen within thumb reach, links to terms.
- Checkbox on the left; with long text aligned to the first line, not to the middle.

## Tables

- Row actions: up to three familiar icons with tooltips, the rest under "⋯".
- Bulk editing: checkboxes, a counter of selected rows, actions beside it. Expanding a row is separate from selecting it.
- Edit in a side panel so the table stays visible. Mark changed values; point errors to the exact field.

## Dashboards

Each figure answers its own question, so it gets its own form:

| Question | Show |
|---|---|
| How many in total? | Just the number |
| Is it growing? | Comparison with a named period |
| What is the trend? | Small line |
| Are we on target? | Share of the goal |
| Is the level good enough? | Threshold and status |
| What needs handling? | Breakdown by status |

- One leading metric large, the others smaller. Different kinds of data go into separate tabs.
- Label, value, short explanation. A tooltip for unfamiliar terms.
- Signs of a generated dashboard, to remove: purple-blue gradients, a coloured tile behind every icon, four identical cards, the same radius and shadow on everything, "Welcome back 👋".

## Cards and surfaces

- Three parts: header, main content on a raised surface, footer with the action. The eye goes in a Z to the button.
- Merge small facts into one line with a dot between them. One main value large, related ones under it.
- Label left, value right, in rows, for sums and specifications.
- Variants of one product live in one card with colour swatches, not in separate cards.
- Do not mix themes: in dark mode raised surfaces are lighter shades of dark, never white blocks. Top and bottom bars share a mode.
- Shadow means "floats above the page": menus, floating button, dialogs. What lies on the page stays flat or gets a thin translucent border.
- One typeface, two weights. A filled icon next to outlined ones only by rule, for example the active tab.
- Centre icons by eye: play and arrow shapes need a small shift.

## Shops and complex purchases

- After "Add to cart" keep the person on the page. Show a notice long enough to read, with a link to the cart, or a side cart.
- Header on a phone hides on scroll down and returns on scroll up. Cart top right, where people expect it.
- Tariffs: few key conditions, the rest in a table; monthly and yearly switch with the saving shown; popular plan marked; cancellation terms under the button.
- Button formula: verb + product + value ("Try … free"). Sign-in stays a quiet text button next to it.
- Expensive or configurable goods: filters by budget and size, price on the card, comparison of two, configuration builder with a running total, delivery calculator, the chosen set saved to a file.
- Send the chosen configuration with the enquiry, so the manager does not ask again.
- Trust for builders and contractors: real photos instead of renders, stages of work, map of finished projects, client reviews.

## First screen makeover

1. Replace the abstract background with the real product or its result.
2. Rewrite the heading as a concrete offer: what, where, how fast.
3. Two or three proven advantages near it.
4. One button naming what the person gets ("Get catalogue and prices"), not "Consultation".
5. A typeface that fits the niche, then small interactive details last.

Portfolio pieces add a scene that carries the subject: a large condensed heading partly behind the hero, one brand colour through all blocks, an object that changes with scrolling. The effect must explain the product, not just spin it.

## Principles behind this

- **Tesler's law:** complexity does not vanish; take it on in the product instead of leaving it to the user.
- **Jakob's law:** be predictable in structure, original in content.
- A large clickable card must still tell scrolling from tapping.
