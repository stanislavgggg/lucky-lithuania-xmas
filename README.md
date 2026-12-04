# Lucky Guru LT – Christmas pre-landing (Lithuanian twin of lucky-latvia-xmas)

Single vanilla `index.html` + dependency-free `server.js` (`/health`, `/assets/*`, everything else → index.html).

Flow: intro (Snieguolė) → chat (18+ confirm, casino/sport, wish) → pick 1 of 3 gift boxes → win screen
(teaser of exclusive group offers with partially masked codes, one CTA → Telegram group, no casino links). Sticky Telegram CTA appears only after the gift is opened.

## Edit (top of the `<script>` in index.html → `CONFIG`)
- `TELEGRAM_URL` – group invite link
- `PIXEL_IDS` – Meta Pixel IDs (same as Lucky Latvia). Empty = nothing loaded. `PageView` on load, `Lead` on Telegram CTA click, custom `OfferClick` on offer clicks.
- `offers` – teaser headlines and masked codes of the 4 offers (no URLs; the full codes live in the Telegram group)
- `t.*` – all Lithuanian copy

## dataLayer events
`view`, `start`, `age_confirm`, `step_answer`, `gift_view`, `gift_pick`, `gift_open`, `code_copy`, `offer_click`, `cta_click`.

## Run / QA
`PORT=4181 node server.js`, then `python3 qa.py http://localhost:4181/ local` (Playwright; screenshots → /workspace/lucky-lt-xmas-shots/).
