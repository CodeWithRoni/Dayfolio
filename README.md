# Dayfolio

Bilingual newspaper • local design preview

Run `python3 -m http.server 8080 --bind 127.0.0.1` from this directory and visit http://127.0.0.1:8080.

Choose Wallet to add simulated credits. Open the business story to spend 0.50 demo coins for seven days. Saved keeps bookmarks. Editor publishes bilingual stories on this browser only.

## Testing

Install Python Playwright with `pip install playwright`, run `python -m playwright install chromium` and then `python smoke.py`. The manual Build Dayfolio preview workflow tests two viewport sizes and packages the web files.

## Scope

This is an offline UI prototype. Anyone can open Editor. Content, balances and access are local and editable. Never enter private material or use this for actual sales. Clearing site data resets the demo.

Planned production work includes Flutter clients, Next.js web and admin, NestJS and PostgreSQL on a VPS, authentication, server-enforced article access, verified billing, ad-free subscriptions, translation, moderation, advertising and store builds.
