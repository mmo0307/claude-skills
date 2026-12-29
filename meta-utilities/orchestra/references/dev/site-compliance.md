# Site compliance: 20 checks before launch

The 20 items come from a reel by plotnikov_ai; the "Do" column is this skill's elaboration. This is an engineering checklist, not legal advice. Which items are mandatory depends on the country, audience, and business.

| # | Item | Do |
|---|---|---|
| 1 | Privacy policy | Page linked from the footer and every form. It must describe the data the code really collects, why, where it goes, and for how long. |
| 2 | Terms of use | Linked from the footer and from sign-up or checkout. |
| 3 | Refund policy | For anything sold: conditions, deadline, how to ask. Reachable before payment. |
| 4 | Cookie policy | List of actual cookies and similar storage: name, purpose, lifetime, owner. |
| 5 | Cookie consent banner | Where consent is required, non-essential scripts do not load before it. "Reject" is as visible as "Accept". The choice can be changed later. |
| 6 | Consent in forms | Separate, unticked checkbox per purpose, marketing apart from the service itself. Store when and to which text the person agreed. |
| 7 | No excess data | Remove every field and log entry with no use. Optional fields are marked as optional. |
| 8 | Third-party SDK audit | List scripts, pixels, fonts, embeds, and packages that send data out. Remove the unused; disclose the rest. |
| 9 | No dark patterns | No hidden refusal, fake timers, guilt wording, or cancelling that is harder than subscribing. |
| 10 | No hidden fees | Full price with taxes, delivery, and renewal terms before the pay button. |
| 11 | No fake reviews | Only real reviews with a known source. Delete generated or placeholder ones. |
| 12 | No loud claims | "Best", "No. 1", "guaranteed" need proof on hand, otherwise rewrite. |
| 13 | Alt text | Meaningful images described; decorative ones have `alt=""`. |
| 14 | Colour contrast | 4.5:1 for text; 3:1 for large text and interface parts. |
| 15 | Keyboard navigation | Everything works with Tab, Enter, Space, Esc; focus is visible; no traps. |
| 16 | Company details | Legal name, address, registration number, and contact, as local law requires. |
| 17 | Age consent | Where content or data rules depend on age, check it and ask for a parent's consent when needed. |
| 18 | Unsubscribe link | In every marketing email, works without login, takes effect promptly. |
| 19 | Font and photo licences | Keep the licence or source for every font, image, icon, and video. Replace the unknown. |
| 20 | Data deletion on request | A clear way to ask, plus a real process: database, files, third parties, and a rule for backups. |

## How to work

1. Check what the site actually does first: network requests, cookies, forms, dependencies. Policies written without this are wrong.
2. Report each item as done, missing, not applicable, or needs a person, with evidence.
3. Fix what is code: 5-10, 13-15, 18, 20.
4. For texts (1-4, 16), draft from facts and leave clear placeholders. Never invent company details, reviews, licences, or claims.
5. Say which decisions need the owner or a lawyer, and for which countries.
