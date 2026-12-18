# Chrome Web Store (DR 99) — 5-Minute Submission Guide (Copy-Paste Ready)

Because you already verified **`xoenglish.com` (`sc-domain:xoenglish.com`)** in Google Search Console under **`en580.net@gmail.com`**, logging into the Chrome Web Store Developer Console with that **same Google account** automatically grants your extension the **Verified Official Website (`xoenglish.com`)** link right under the title on `chromewebstore.google.com` (DR 99)!

---

## 1. Upload Package
- **Developer Console**: `https://chrome.google.com/webstore/devconsole`
- Click **New Item** and upload:
  `dist\xoenglish-chrome-extension-v1.0.0.zip`

---

## 2. Store Listing Tab (Copy-Paste Fields)

- **Title** *(already in `manifest.json`)*:
  `XO English: Hear Words & Idioms in TV & Movies`
- **Summary** *(already in `manifest.json`, 130 chars)*:
  `Search 4.77M+ authentic English lines across TV shows, movies, TED talks, and books with timestamps and 4-register usage stats.`
- **Detailed Description**:
  ```text
  Stop memorizing isolated dictionary definitions — hear how native speakers actually use any English word, phrasal verb, or idiom in real conversations.

  The official XO English extension connects your browser directly to XOEnglish.com's 4.77M+ sentence multi-register English corpus spanning TV series, movies, TED talks, and classic books.

  KEY FEATURES
  • Right-Click Context Lookup: Highlight any word or idiom on any webpage, right-click "Hear in TV & Movie Clips (XO English)", and jump straight to authentic timestamped scenes.
  • Instant 4-Register Popup Breakdown: Click the toolbar icon to check whether an expression belongs in casual TV/film banter, formal public speeches, or literary prose — before you use it in real life.
  • Smart Idiom & Pronoun-Slot Matching: Search dictionary forms like "worth one's while" or "go right over one's head" and automatically match real spoken inflections ("worth her while", "went right over my head") with exact show, episode, and second timestamps.
  • 17,000+ Free Reference Pages: Explore IELTS, TOEFL, GRE, and BEC vocabulary alongside 2,600+ everyday English idioms and spoken patterns.

  PRIVACY FIRST
  Zero background tracking, zero browsing history access, and no <all_urls> permissions. Queries are sent to xoenglish.com only when you actively search or click the context menu.
  ```
- **Category**: `Education`
- **Language**: `English`
- **Store Icon (`128×128`)**: Upload `icons\icon128.png`
- **Screenshots (`1280×800`)**: Upload `store_assets\cws_screenshot_1280x800.png`
- **Small Promo Tile (`440×280`)**: Upload `store_assets\cws_promo_tile_440x280.png`
- **Official URL**: Select **`https://www.xoenglish.com/`** from the dropdown (pre-verified via Google Search Console!)
- **Homepage URL**: `https://www.xoenglish.com/`
- **Support URL**: `https://www.xoenglish.com/about/`

---

## 3. Privacy Practices Tab (Fast-Track 24h Approval Answers)

- **Single Purpose Description**:
  `Allows English learners and readers to look up selected words or idioms in XO English's 4.77M-sentence TV, movie, speech, and book corpus.`
- **Permission Justification — `contextMenus`**:
  `Adds a right-click menu item on user-selected text so users can look up a highlighted English word or idiom on xoenglish.com in one click.`
- **Permission Justification — `host_permissions` (`https://www.xoenglish.com/*`)**:
  `Used solely when the user submits a search inside the extension popup to fetch public corpus register counts and dialogue examples from xoenglish.com/api/star.`
- **Are you using remote code?**: Select **`No, I am not using remote code`**
- **Data Usage**: Leave **all checkboxes unchecked** (we collect zero user data), and check the 3 standard certification boxes at the bottom.
- **Privacy Policy URL**: `https://www.xoenglish.com/privacy/` (or `https://github.com/xoenglish/xoenglish-chrome-extension/blob/main/PRIVACY.md`)
