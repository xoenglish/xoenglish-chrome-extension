# Microsoft Edge (DR 99) & Mozilla Firefox (DR 97) — $0 Free Store Submission Guide

Both packages are already built and verified inside `dist\`:
- **Chrome & Microsoft Edge package**: `dist\xoenglish-chrome-edge-v1.1.0.zip`
- **Mozilla Firefox AMO package**: `dist\xoenglish-firefox-v1.1.0.zip`

*(Why submit to all 3? Direct competitors **WinkLingo** and **Lokia** use this exact 3-store strategy to earn **three DR 97–99 official browser-store backlinks** AND unlock the `Google Chrome`, `Microsoft Edge`, and `Mozilla Firefox` platform filter badges on AlternativeTo!)*

---

## 1. Microsoft Edge Add-ons (`microsoftedge.microsoft.com` — DR 99, $0 Registration Fee!)

1. **Portal**: `https://partner.microsoft.com/en-us/dashboard/microsoftedge/overview`
   - Sign in with a personal Microsoft / GitHub account and enroll in the **Microsoft Edge Program** (**$0 fee** for individual developers — free!).
2. Click **Create new extension** -> Upload **`dist\xoenglish-chrome-edge-v1.1.0.zip`**.
3. **Availability**: All Markets | **Visibility**: Public | **Pricing**: Free
4. **Properties**:
   - **Category**: `Education` (or `Search Tools`)
   - **Website URL**: `https://www.xoenglish.com/`
   - **Support Contact / Privacy Policy URL**: `https://www.xoenglish.com/privacy/`
5. **Store Listings (English)**:
   - Reuse the exact description and `store_assets\cws_screenshot_1280x800.png` + `cws_promo_tile_440x280.png` from `CHROME_WEB_STORE_SUBMISSION_GUIDE.md`.
6. **Notes for Certification** *(paste verbatim for fast 24–48h approval)*:
   ```text
   No login or test credentials are required.
   How to test:
   1. Highlight any English word or idiom (e.g. "worth one's while") on any webpage, right-click, and click "Hear in TV & Movie Clips (XO English)" — opens matching timestamped lines on xoenglish.com.
   2. Click the XO English toolbar icon and search any phrase in the popup to view live 4-register usage percentages (TV, Movies, TED Talks, Books) and dialogue examples.
   Zero user data or browsing history is collected.
   ```

---

## 2. Mozilla Firefox Add-ons (`addons.mozilla.org` — DR 97, $0 Registration Fee!)

1. **Portal**: `https://addons.mozilla.org/en-US/developers/addon/submit/distribution`
   - Sign in with a free Firefox Account (**$0 fee**).
2. Select **On this site** (listed publicly on `addons.mozilla.org`) -> Upload **`dist\xoenglish-firefox-v1.1.0.zip`**.
   - *Note*: `xoenglish-firefox-v1.1.0.zip` already includes `browser_specific_settings.gecko` (`id: "extension@xoenglish.com"`, `strict_min_version: "109.0"`, `data_collection_permissions: { "required": ["none"] }`) and Firefox MV3 event-page `background.scripts`.
3. **Do you need to submit source code?**: Select **`No`** (all JS files are plain, readable, unminified vanilla JavaScript with zero build bundler or obfuscation!).
4. **Listing Fields**:
   - **Name**: `XO English: Hear Words & Idioms in TV & Movies`
   - **Summary**: `Search 4.84M+ authentic English lines across TV shows, movies, TED talks, and books with timestamps and 4-register usage stats.`
   - **Categories**: `Language Support` + `Search Tools`
   - **License**: `MIT License`
   - **Homepage**: `https://www.xoenglish.com/`
   - **Support Site**: `https://www.xoenglish.com/extensions/`
   - **Privacy Policy**: Paste `PRIVACY.md` (zero personal data collected).
