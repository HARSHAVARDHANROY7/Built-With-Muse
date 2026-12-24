# My Closet — standalone (v2)

Single-file export of the My Closet app.

## How to use

Open `index.html` in any browser. No server, no dependencies. All wardrobe, calendar, outfit, laundry, and manually pasted horoscope data is saved only in that browser's `localStorage`.

The closet **starts empty** — no clothes are seeded. Add your own jeans, shirts, t-shirts, shorts and everything else.

## What's included

- **Catalogue** — add pieces (name, category: Shirts / T-Shirts / Jeans / Shorts / Shoes / Formals / Ethnic / Gym / Outerwear / Accessories, colour, occasion, favourite), bulk-add one per line (`Name, Category, Colour`), filter and search
- **Today's Look** — shows today's calendar events (or notes there are none), current Hyderabad weather (or honest failure + manual fallback), outfit suggestion generator (top + bottom + shoes + extra, clean pieces only) biased by repeat avoidance, Hyderabad weather, and today's calendar event type (with Eenadu lucky colour as tie-breaker only), shuffle, save outfit, wear today, plus the Eenadu Capricorn (Makara) horoscope card
- **Calendar** — add manual events (date, title, type: office / birthday / travel / free / formal / other), import `.ics` calendar files, delete events
- **Saved outfits** — wear or delete
- **Laundry** — wear-today moves pieces to the laundry basket; wash-all marks everything clean; wear history log
- **Insights** — counts by category, colour palette, favourites, most-worn pieces

## New in v2

### 1. Calendar connection
- Add events for any date with a title and type (`office`, `birthday`, `travel`, `free`/casual, `formal`, `other`), stored in `localStorage`.
- Import an `.ics` calendar file (parses `DTSTART` and `SUMMARY` with basic RFC 5545 line unfolding, skipping `VALARM` blocks and duplicate date+title entries). Imported events get a best-guess type based on title keywords (or `other`).
- Delete any event from the Calendar tab.
- **Today's Look integration:** displays today's events and biases the outfit suggestion (`formal`/`office` -> formal pieces, `birthday` -> party/best pieces, `travel` -> comfortable pieces, `free` -> casual pieces, `other` -> selected occasion as before). If there are no events today, it says so and suggests based on the selected occasion as before.
- **Honest limit:** a standalone HTML file cannot read your phone or OS calendar directly. Export/import via `.ics` or manual entry is the connection.

### 2. Horoscope (Eenadu only)
- Displays a Capricorn / Makara card dated today on the Today view with birth detail: **6 February, Capricorn (Makara)**.
- Uses **Eenadu (`eenadu.net`) only** — attempts a browser `fetch` to `https://www.eenadu.net/` when no manual entry is saved for today.
- **Honest limit:** browsers normally block cross-origin `fetch` requests from a standalone/local HTML file (or the page structure may not expose parseable Makara text). Whenever Eenadu data cannot be obtained, the card plainly states it could not be fetched today and links to `https://www.eenadu.net` so you can read Makara rashi phalam there. It **never** substitutes another horoscope source and **never** invents horoscope text or lucky colours.
- You can manually paste today's Eenadu Makara rashi phalam text (and optionally a lucky colour if Eenadu states it), stored by date in `localStorage` and labelled as from Eenadu (pasted by user).
- If a lucky colour is provided by the user from Eenadu, it is used **only as a tie-breaker** among already-suitable outfit candidates — it never forces an unsuitable outfit.

### 3. Hyderabad weather-aware outfit suggestions
- Fetches current Hyderabad weather (`17.385, 78.4867`) from **Open-Meteo** (`https://api.open-meteo.com/v1/forecast?...&current=temperature_2m,precipitation,weather_code&timezone=auto`), a public no-key CORS-friendly API.
- Displays temperature (°C), condition (and precipitation when `> 0 mm`), source label (`Open-Meteo (api.open-meteo.com)`), and fetch time on the **Today** screen.
- **Outfit biasing:**
  - **Hot (`>= 32°C`):** prefers light/breathable items and avoids heavy/warm items when alternatives exist.
  - **Cool (`<= 20°C`, or manual condition `cool`):** prefers warmer items when alternatives exist.
  - **Rain (`precipitation > 0`, rain/drizzle/shower/thunderstorm weather codes, or manual condition `rain`):** avoids white/light-coloured and delicate items when alternatives exist and notes rain.
- Uses existing optional item metadata (`tags`, `fabric`, `warmth`) if present; otherwise infers simply from category and name keywords (e.g. `jacket`/`hoodie`/`sweater`/`wool`/`Outerwear` = warm; `shorts`/`t-shirt`/`linen`/`cotton` = light) without requiring any new mandatory fields.
- **Honest failure & manual fallback:** if the fetch fails or is blocked/offline, the card plainly states that Hyderabad weather could not be fetched and never invents weather. Manual fallback inputs (temperature in °C and condition: `sunny`, `cloudy`, `rain`, `cool`) are stored for today in `localStorage`, labelled `manual`, and drive the exact same biasing. Clicking **Retry live fetch** attempts Open-Meteo again and only clears today's manual override if the live fetch succeeds.
- **Constraint order:** repeat avoidance, weather, and calendar bias are stronger constraints than the Eenadu lucky colour, which remains a tie-breaker only.
- **Limits:** live weather reflects current conditions at fetch time (not an hourly forecast) and depends on browser network access to `api.open-meteo.com`. Keyword-based warmth/delicacy inference is heuristic and may misclassify unusual item names.

### 4. Repeat avoidance (last 3 days)
- Reads existing `wearLog` history to avoid suggesting items worn in the last 3 days (`today-1`, `today-2`, `today-3`). New wear entries store `itemIds` alongside `label` and `when`; older `wearLog` entries without `itemIds` are still matched cleanly by splitting `label` on `" + "` against item names.
- Clean items logged as worn today (`today-0`, e.g. if marked clean again after wearing) are also skipped when other fresh options exist.
- Shows a small note whenever repeat avoidance skipped recently worn items.
- **Fallback rather than empty screen:** if exclusion leaves no suitable clean item for a needed slot, the suggestion area states plainly that all suitable items for that slot were worn in the last 3 days (or today) and falls back to the **best repeat** (least recently worn item).
- **Limits:** legacy `wearLog` entries without `itemIds` rely on item name matching, so renaming or deleting an item can prevent matching older entries.

## Difference from the Muse version

The Muse version of My Closet has photo upload with AI auto-detect (name/category/colour/occasion) and private per-person closets so each person sees only their own clothes. This standalone file is single-user and local: no photos, no AI, no accounts — whoever opens it on that browser sees the one closet stored there.

Data is per-browser: clearing browser storage deletes it. There is no sync or backup.
