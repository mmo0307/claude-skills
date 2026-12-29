# Website craft: pages that read well and bring enquiries

Distilled from 53 reels of radikdesign (Instagram, read December 2026), mostly small-business sites and shops. Studies and conversion figures are as the author reports them and were not checked: never quote them to a client without the source. Pixel values are starting points; the project's tokens win. Controls and app patterns are in [interface-patterns.md](interface-patterns.md).

## Page blocks

| Block | Do | Avoid |
|---|---|---|
| Desktop header | About five sections in one row, most important first, ~32px apart, current one marked. Phone and messengers at the right edge. | Hiding the menu behind a hamburger |
| Mobile header | Logo left, linking home. Only search, cart, menu, call. Hides on scroll down, returns on scroll up. | Centred logo, banners in the header, a tall sticky bar over the product |
| Mobile menu | Key sections in a sideways strip under the header; the full menu in one column, rows 48px, 8px inside groups and 24px between | Two columns, an icon on every item |
| First screen | One offer, one button | Auto-playing slider: later slides are hardly seen |
| Text on a photo | Soft dark gradient at the bottom, text left-aligned on it, photo cropped so its calm area is under the text, icons in solid circles | White text straight on a light photo |
| Services list | Groups with jump buttons on top, price in every row | Twenty mixed rows without prices |
| Price table on a phone | Each row becomes a card: name left, price right on one line, details smaller and grey below | Sideways scrolling to reach the price |
| Tariff card | One left edge; who it is for; price with its period; button near the price; tick marks | Centred and left text mixed, empty checkbox squares, a vague name alone |
| Team card | Large name, role in grey under it, experience and reviews as number plus caption, one main button | Everything centred in one grey, two equal buttons |
| Horizontal row of cards | The last visible card is cut off, which shows there is more | Cards that fit the width exactly |
| Footer | Heading and one button, large phone, address, hours, map, about ten links in two groups, legal line last | Thirty small grey links and no action |
| Pop-up | Smaller than the screen, contrasting 44×44 close button, "No, thanks" link | Covering the page on a phone, thin cross on a photo |

## Product cards and catalogue

- Keep four things: photo, name in one or two lines, price, one argument (size, term, or rating). One badge at most. The rest goes on the product page.
- Drop the frame and white backing; let the photo fill the card width. Text starts at the photo's left edge, ~8px below it; ~32px between rows.
- The whole card is the link, with a small arrow as a hint. The main button lives on the product page. Exception: catalogues where people add many items without opening them.
- Discount: new price first and large, old one smaller, grey, struck through. Percent for cheap goods, money for expensive ones. A real end date under the price.
- Premium product: remove stickers and side banners, enlarge the photo to about half the screen, leave space around it, keep one button.

## Enquiries and payment

- For every field ask "can we do without it?". Usually a name in one field and a phone are enough.
- Two to seven options: show them as buttons, not a dropdown, and phrase the label as a question ("What are we building?").
- A longer form becomes a quiz, one question per step: "Question 1 of 5", with honest progress that starts above zero.
- Pop-up form: heading says what the person gets ("Estimate in one day"), button repeats it ("Get the estimate"), one line below removes the fear ("We call back within 15 minutes"). Promise only what the business really does.
- One column, fields ~50px high, error shown after leaving the field, not while typing.
- Checkout: quick payment methods first; item, delivery, and total beside the form; button "Pay" with the exact sum. No surprise costs.
- Phone number: `tel:` link, digits in groups, hours below; on a phone a call icon in the header.
- On mobile keep the main action pinned to the bottom, full width, at least 48px, and add the same bottom padding to the page.

## Copy that persuades

- Answer the client's main fear with a concrete action, not "quality and guarantee": "We dry the logs for 4 months so the walls do not warp; we come back in a year to check, free".
- A number needs a meaning. Test it with "so what?": "500 houses, every third order by recommendation". Put the strongest fact next to the button.
- Real figures only. Never invent numbers, reviews, or deadlines.

## Type

- Body 16-18px. Three or four sizes on the whole site, each about 1.25 times the previous (16, 20, 25, 31).
- Line length about 65 characters. Use the free space for a picture.
- More than two lines: align left. Centre only short headings and captions under icons. Heading, text, and button share one edge.
- Hierarchy: one leading element per block, then weight (bold title, semibold price, regular text), then lighter colour for the secondary, keeping contrast.
- Prices: `font-variant-numeric: tabular-nums`, right-aligned, spaces between thousands, no ",00", the ₽ sign.

## Colour and depth

- 60% calm background, 30% dark for text and header, 10% one accent. The accent belongs to the main action only.
- Finding an accent: take the colour opposite the brand colour on the wheel and use a drop of it. Then check text contrast on the button.
- Dark theme: background near `#121212` rather than pure black, text slightly dimmed, cards one tone lighter than the background.
- White on dark looks heavier. Use a slightly thinner logo version with wider letter spacing, and text one weight lighter.
- Gradient between opposite colours turns grey in the middle. Add a stop of the colour between them, or interpolate in another space (`linear-gradient(in oklch, …)`).
- Shadow: two layers, one wide and faint, one small and tight at the edge, shifted down and tinted with the background colour. Starting point: `0 12px 26px rgb(29 84 148 / .2), 0 1px 3px rgb(29 84 148 / .2)`.
- Corners set the mood: round is friendly (children, food), sharp is forceful (sport). Font and buttons follow the same character.
- A button must look pressable: solid contrasting fill, larger than nearby text, light shadow, visible press.

## Spacing, lines, icons

- Inner spacing is always smaller than outer: 8 inside, 24 between groups, from one scale. Values such as 13, 17, 22 mean it was done by eye.
- Group with space, not frames. Keep a backing only for the main block. A divider starts where the text starts.
- Empty space is not a gap to fill.
- Icons: one stroke (1.5 or 2px), one style, 24px box, round ones slightly larger to look equal.
- Promo poster: the product nearly fills the banner, one huge figure, everything else small, the product overlapping the figure for depth.

## Motion and loading

- Text and prices appear at once. Only pictures may fade in, up to 0.3s. Test by scrolling the page fast.
- Reserve room for banners and late content, or show them over the page. Nothing moves under the finger (CLS below 0.1).
- Skeleton repeats the real card in shape and size, shimmer left to right; none if loading takes under a second.

## Quick checks

1. Squint, or blur a screenshot: only the main thing and the button should stand out.
2. Draw a vertical line at the left edge: everything in the block should rest on it.
3. On a phone: can you find the price, call, and send a request with a thumb from anywhere on the page?
4. Say "so what?" after every claim.
