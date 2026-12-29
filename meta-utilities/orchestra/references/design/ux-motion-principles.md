# 20 principles of UX and animation

Values are starting points. The project's own tokens win.

## Animation

| # | Principle | Meaning | Apply |
|---|---|---|---|
| 1 | Squash & stretch | Things squish on impact and stretch in motion, which gives them weight | Keep volume: `scale(1.06, 0.94)` on impact, the reverse in flight. Not on text blocks. |
| 2 | Anticipation wind-up | A small pull back before the big move, so people see it coming | 2-4px or `scale(0.97)` opposite to the move, under 80ms. Never delay the response to a click. |
| 3 | Staging the focus | Direct the eye to one thing at a time | One leading movement per moment. Everything else is still, dimmed, or later. |
| 4 | Pose to pose | Set the key poses and let the browser fill in the frames between | Define start, extreme, and end states; use transitions or a few keyframes. |
| 5 | Follow through | Parts keep moving after the main body stops, then settle | Child elements lag 30-60ms, or use a spring with a small overshoot. |
| 6 | Slow in & slow out | Speed up and slow down, never move at a constant speed | Enter `ease-out`, exit `ease-in`, move `ease-in-out`. Linear only for steady rotation, time, and scroll-linked progress. |
| 7 | Moving in arcs | Move along curves, not straight lines | `offset-path`, or different easing on X and Y. For travel across space, not for small shifts. |
| 8 | Secondary action | A small flourish that backs up the main action | Weaker and slightly later than the main one. Remove it if the eye goes there first. |
| 9 | Snappy timing | Duration sets the feel, so keep UI animations under 300ms | Press 80-120ms, hover 100-150ms, menu 150-200ms, dialog 200-280ms. Exits shorter than entrances. |
| 10 | Exaggerated feedback | Push it past real so the moment lands | Save it for rare, meaningful moments: success, reward, error. |
| 11 | Solid drawing in 3D | Give flat things depth and volume | Consistent light direction, layered shadows, `perspective` for flips. |
| 12 | Overall appeal | The sum of every detail, done with care | Final pass at slow playback: alignment, first and last frame, interruptions. |

## UX

| # | Principle | Meaning | Apply |
|---|---|---|---|
| 13 | Fitts's law | Bigger, closer targets are faster to hit | Main action large and near where the pointer or thumb already is. Keep destructive actions apart. |
| 14 | Bigger hit areas | The clickable area can be bigger than it looks | About 44×44px on touch, through padding or a pseudo-element. Areas must not overlap. |
| 15 | Hick's law | More choices mean slower decisions | One primary action, a sensible default, the rest behind disclosure. |
| 16 | Miller's law | We hold about 7 things in mind at once, so chunk information | Group fields, digits, and navigation. It is a reason to chunk, not a limit on list length. |
| 17 | Doherty threshold | Respond within 400ms or it feels slow | Acknowledge input at once; update optimistically; show progress if the work takes longer. |
| 18 | Postel's law | Accept messy input, give back clean output | Accept spaces, dashes, and pasted formats; normalise; show the clean value. |
| 19 | Jakob's law | People expect your app to work like the apps they already use | Standard placement and behaviour for navigation, forms, and shortcuts. Be original elsewhere. |
| 20 | Frequency of use | The more often something is used, the less it should animate | Many times a day: none or a quick fade. Occasionally: standard motion. Rarely: room for delight. |

## When principles collide

1. **Reduced motion and usability** beat everything. Under `prefers-reduced-motion: reduce`, replace movement with an instant change or a short fade; keep the information.
2. **Frequency of use (20)** beats expression (1, 2, 5, 8, 10). A control used all day gets no wind-up or bounce.
3. **Doherty (17)** beats staging (3). Feedback starts immediately, even when the full sequence takes longer.
4. **Under 300ms (9)** applies to interface responses. Rare storytelling moments may run longer if they never block input.

Also: animate `transform` and `opacity` where possible, and make every animation interruptible from its current position.
