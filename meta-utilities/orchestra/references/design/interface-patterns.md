# Interface patterns: which one, and how it breaks

Distilled from 62 reels and the carousels of slava.ux (Instagram, read December 2026). Apple, Google, Baymard, and legal references are as the author reports them and were not checked against the source: verify before quoting one as a requirement. Most examples are mobile; on the web keep the reasoning and adapt the control.

## Choose the pattern

| Question | Answer |
|---|---|
| Sheet or full screen? | Picking something: sheet. Typing, or more than two fields: full screen. |
| Toggle or checkbox? | Applies at once: toggle. Applies on submit, or several can be chosen: checkbox. |
| Radio or dropdown? | Few options and room for them: radio, whole row clickable. Many options or little room: dropdown. |
| How to enter a date? | Known date (birthday): typed. Date chosen by weekday, or a range: calendar. Hours and minutes on a phone: wheel. |
| How to page a list? | Aimless feed: infinite scroll. Catalogue: "Show more". Orders and payments, where one record is sought: numbered pages plus a date filter. |
| Where does search go? | Searches everything: top of the app. Searches one table: directly above that table. |
| Search tab or search button? | User is browsing: a tab with suggestions and recent queries. User knows the item: a button that opens the keyboard. |
| Which loader? | Under 1s: none. Whole screen: skeleton in the shape of the content. One card: spinner inside it. Over 10s: percentage or steps, with cancel. |
| Confirm or undo? | Reversible: do it at once and offer Undo. Irreversible: confirm. |
| Button or overflow menu? | Frequent or main action: visible button. Rare: menu. Only one or two actions: no menu. |
| Boolean or list property in a component? | Something appears or disappears: boolean. The look changes: one list (`variant`, `size`), so impossible combinations cannot exist. |

## Buttons

- One primary button per view. Same size for the secondary, different style. The primary is what the user most likely wants next: after payment that is "View order", not "Buy more".
- Label is verb plus result: "Pay 1,490 ₽", "Show 12 tours". Not "Next", "OK", or "Yes".
- States: default, hover, focus, pressed, disabled, loading. One overlay in the content colour covers three of them: hover 8%, focus and pressed 10%.
- Acknowledge a press at once and block a second one while loading, otherwise people pay twice. Then show the result.
- Disable a button only when the reason is visible on the same screen. Otherwise keep it active: on press, scroll to the missing field and explain there.
- Icon 24, touch area 44×44 pt (iOS) or 48×48 dp (Android) with 8 dp between areas.
- Keep buttons above the bottom safe area, taken from the system (`env(safe-area-inset-bottom)`), not hard-coded. Backgrounds run to the edge.
- The way out (close, skip, decline) is as easy to see and press as the way in.

## Forms

- Label outside the field, always visible. Placeholder only for an example; important hints go under the field.
- Field states: default, focus, filled, error, disabled. Read-only is separate: not greyed out, and its text can be copied.
- Errors use text as well as colour, and never clear what was typed.
- Phone: format in groups while typing, accept pasted `+`, dashes, and repeated country codes, keep the caret in place when editing the middle.
- Submit automatically only when the length is fixed (SMS code). A phone number needs a button.
- Password: show button, requirements listed up front and ticked off while typing, paste allowed, `autocomplete="new-password"`.
- The keyboard must not cover the action. Use the right keyboard: `inputmode="numeric"` for codes.
- Marketing consent: separate, unticked, normal-size text, and the order goes through without it.
- Toggle label names the setting ("Notifications"), not the action ("Turn on"). State is shown by position, not only colour.
- Sliders show their limits, and the calculated result sits next to them and updates live.

## Sheets, dialogs, messages

- One sheet at a time. A next step replaces the content of the same sheet, with a back arrow. Only an alert may sit on top.
- Back returns one step, Cancel or × closes. System back follows the same rule. Ask before closing if input would be lost.
- Dialog buttons: main action right, cancel left. Stacked: main action on top.
- Action sheet: destructive item first and red, cancel in its own block at the bottom.
- Title names the object ("Delete receipt?"), button repeats the verb. Never "Are you sure?" with Yes and No.
- Red is for destruction the user did not expect. If they chose "Empty cart" themselves, a normal style is enough.
- No alert for success: let the button turn into "Saved" for about 1.5s. Failure is always stated in place, with the reason and Retry.
- Warnings: name the threat in the title, turn the paragraph into short items with icons, make the urgent action stand out, turn phone numbers into buttons.

## Navigation

- Three to five tabs, each with a one-word label. If it does not fit, find a shorter word, not a smaller font.
- Drop labels only in an app opened many times a day. "Instagram does it" is not a reason for a shop or a bank.
- Mark the selected tab by more than colour: a backing shape or a filled icon.
- Tabs navigate; they are not for actions. Exception: the main daily action with its own screen, in the centre.
- Keep an empty section visible and explain inside why it is empty.
- Put main sections in the bar, only rare ones under "More" or a hamburger.
- An icon needs a label or a truly familiar shape. Sparkles do not say "AI".
- Going back from an item restores the position in the list. A footer must be reachable: no endless loading above it.

## Data and screens

- Tables: text left, numbers right, each header aligned with its column.
- Start from the user's main question. A bank home answers "how much do I have and what can I do with it": balance, three frequent actions, recent operations.
- Order of work: total, grouping, urgency, dates, and only then background and decoration.
- Overdue items first in their own group. Say "19 days ago" next to the date.
- Show the exception, not the norm: a status on pending operations only, no tick on every completed row.
- Transactions: recognisable name, logo and category, converted amount, daily and monthly totals. Search and filters always visible.
- Sensitive sums can be hidden with one tap.

## Empty, search, and error states

- Empty screen: what is missing plus a button for the next step.
- No results has three cases. Typo: search the corrected word, say so, link to the original query. Filter: "9 without this filter" plus a button to remove it. Nothing at all: keep the query and offer close categories.
- Speak the user's language: "Not enough money on the card", not "Code 51". Get the list of error codes from developers and write a phrase and next step for each.

## Permissions, onboarding, accounts

- Ask for a permission when its feature is first used, and say what for. Design the refusal path (manual entry).
- Ask for push after the first useful action, not at launch.
- Onboarding can be skipped from every screen.
- Cookie banner: where consent is required, Reject is as prominent as Accept. Rules depend on the country.
- Accounts can be deleted where they are created. The dialog says what is lost and that subscriptions are cancelled separately.

## Layout and system

- Inner radius = outer radius − padding (24 − 8 = 16). If the result is zero or less, use a small radius of its own.
- The closer the relation, the smaller the gap: title to text 8, then button 16, next block 24. Equal gaps everywhere hide the structure.
- Test with the largest text size: rows wrap, heights grow with content.
- Quarterly component audit: count uses, then keep, merge, or archive. Merge duplicates before archiving.
- Generated screens: use only the project's components and tokens, then check for stray hex values and stretch the text to find fixed heights.
- A brief for a generated screen states product and audience, the screen's job, constraints with reasons, output format, and permission to ask.
