# Number motion: 36 ways to change a number

Pattern names come from the specimen sheet "36 Ways to Change a Number" (Number Motion Specimen, vol. 05), credited there to @AWED_IO. The sheet is a still image, so the motion and usage notes below are this skill's interpretation.

## Choose

1. **What does the change mean?** Pick from the matching group, not by looks.
2. **How often does it happen?** Values that update constantly get an instant swap, Digit Roll, or Push Up. Showpieces are for rare moments.
3. **One pattern per kind of value.** All prices behave alike across the product.

| Meaning | Start with | Rare or themed |
|---|---|---|
| Value went up or down | Digit Roll, Push Up, Delta Badge | Elevator, Odometer |
| Total revealed once | Count Up, Stagger | Big Count, Slot Machine, Particles |
| User changed it | Stepper, Pop, Like +1 | Dial, Ruler |
| Share of a whole | Progress, Ring | Gauge |
| Time | Countdown, Stopwatch | Flip Card, Calendar, 7-Segment |
| Trend or comparison | Sparkline, Bar Labels | |
| Price or offer | Price Drop, Digit Roll | |
| Unread or score | Badge, Rating, Scoreboard | Tally, Dice, Abacus |

## Catalogue

| # | Pattern | Motion | Use for |
|---|---|---|---|
| 1 | Count Up | Value runs from old to new, easing out; the underline grows with it | One-time stats |
| 2 | Odometer | Digit wheels turn; the last wheel leads and carries over | Distance, running totals |
| 3 | Flip Card | Top half folds down on a centre hinge, with shading | Clocks, launch countdowns |
| 4 | Slot Machine | Reels spin with blur and stop left to right | Random results, rewards |
| 5 | Digit Roll | Only the changed digits slide to their new value | Prices, balances, live metrics |
| 6 | Scramble | Random glyphs, then each position locks in | Codes, technical brands |
| 7 | Motion Blur | Old value leaves with vertical blur, new one arrives sharp | Fast, large jumps |
| 8 | Push Up | New value pushes the old one out; direction shows the sign | Compact counters |
| 9 | Pop | Swap at the peak of a small scale-up, then settle | Confirming a user action |
| 10 | Retype | Caret deletes the old digits and types the new ones | Editable or generated values |
| 11 | Stagger | Digits rise in one after another | Hero numbers |
| 12 | Dot Matrix | Dots switch on and off to form the digits | Transit or retro displays |
| 13 | 7-Segment | Only the segments that differ switch | Timers, devices |
| 14 | Countdown | Number ticks while the ring drains | Resend code, auto-advance |
| 15 | Progress | Bar fills and the label follows the same value | Uploads, long tasks |
| 16 | Ring | Arc sweeps to the value around the label | Goals, quotas |
| 17 | Gauge | Needle swings, slightly overshoots, settles | Speed, load, risk |
| 18 | Stopwatch | Hand sweeps steadily as the time counts | Elapsed time |
| 19 | Price Drop | Old price is struck through and fades; new one enters in accent | Discounts |
| 20 | Delta Badge | Number updates, then a badge with arrow and percent appears | Dashboard metrics |
| 21 | Bar Labels | Bars grow from the baseline, each label riding on top | Small comparisons |
| 22 | Sparkline | Line draws to the end; dot and value land last | Trend beside a value |
| 23 | Big Count | Large number runs and settles, caption fades in after | Milestones |
| 24 | Stepper | Pressed side reacts; the value slides in the direction of change | Quantity |
| 25 | Like +1 | Icon squashes and pops while the count rolls by one | Reactions |
| 26 | Badge | Bell swings from its top; the badge pops in | Notifications |
| 27 | Rating | Stars fill in order, with a partial last star, as the score counts | Reviews |
| 28 | Dice | Die tumbles in an arc, lands with a squash, shadow tightens | Random pick, games |
| 29 | Abacus | Beads slide along the rods, one group at a time | Learning, playful totals |
| 30 | Tally | Strokes are drawn; every fifth crosses the group | Streaks, small counts |
| 31 | Scoreboard | Only the scoring side flips | Matches, head-to-head |
| 32 | Calendar | Top page tears or folds away to the next date | Dates, streak days |
| 33 | Elevator | Arrow lights up, floors pass by, the number stops | Levels, ranks |
| 34 | Dial | Dial rotates until the value meets the marker | Precise settings |
| 35 | Ruler | Scale slides under a fixed marker as the value updates | Height, weight, ranges |
| 36 | Particles | Dots scatter and regroup into the new number | Rare celebration, art |

## Rules

- **Timing:** in-place updates under 300ms. One-time reveals (1, 4, 11, 23, 36) up to about 1000ms, never blocking input. Real time (14, 18) follows the clock.
- **No layout shift:** `font-variant-numeric: tabular-nums`, and reserve width for the longest expected value.
- **True values:** the final number is exact and formatted for the locale. Do not count up a value the user is waiting to act on, such as a payment total.
- **Direction means something:** increase moves up, decrease moves down. Never signal the sign by colour alone. A 0-9 strip rolls backwards on 9 → 0, so use Push Up where direction matters.
- **Interruptions:** a new value starts from what is on screen now, not from zero.
- **Screen readers:** expose only the final value and hide moving digits. Announce changes only when they matter, and never on every tick.
- **Reduced motion:** show the final value immediately. Nothing flashes more than three times a second.

## Building blocks

Most of the catalogue is one of these two plus decoration.

**Tween** (1, 15, 16, 17, 21, 23, 27, 35): one value drives both the label and the shape.

```js
function tweenNumber(el, to, { duration = 280, render = (v) => (el.textContent = Math.round(v).toLocaleString()) } = {}) {
  cancelAnimationFrame(el._raf);
  const from = el._value ?? 0; // continues from the value on screen
  const set = (v) => render((el._value = v));
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) return set(to);
  let start;
  const tick = (now) => {
    start ??= now;
    const t = Math.min((now - start) / duration, 1);
    set(t === 1 ? to : from + (to - from) * (1 - (1 - t) ** 3));
    if (t < 1) el._raf = requestAnimationFrame(tick);
  };
  el._raf = requestAnimationFrame(tick);
}
```

**Digit column** (2, 4, 5, 8, 24, 25, 33): a strip of 0-9 behind a one-line window.

```css
.roll { display: inline-flex; line-height: 1; font-variant-numeric: tabular-nums; }
.roll-col { height: 1em; overflow: hidden; }
.roll-strip { display: block; transform: translateY(calc(var(--d) * -1em)); transition: transform 240ms cubic-bezier(0.2, 0, 0, 1); }
.roll-strip > span { display: block; height: 1em; }
@media (prefers-reduced-motion: reduce) { .roll-strip { transition: none; } }
```

```js
// <span class="roll" role="img"></span>
function rollTo(el, value) {
  const chars = [...value.toLocaleString("en-US")];
  el.setAttribute("aria-label", chars.join(""));
  while (el.children.length > chars.length) el.firstElementChild.remove();
  while (el.children.length < chars.length) el.prepend(document.createElement("span"));
  chars.forEach((ch, i) => {
    const col = el.children[i];
    if (!/\d/.test(ch)) {
      col.className = "roll-sep";
      col.textContent = ch;
      return;
    }
    if (col.className !== "roll-col") {
      col.className = "roll-col";
      col.innerHTML = `<span class="roll-strip">${[..."0123456789"].map((d) => `<span>${d}</span>`).join("")}</span>`;
    }
    col.firstElementChild.style.setProperty("--d", ch);
  });
}
```
