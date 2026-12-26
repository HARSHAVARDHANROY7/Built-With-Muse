# Vastra Vault

Single-file export of the My Closet app.

## How to use

Open `index.html` in any browser. No server, no internet, no dependencies. All data is saved in that browser's `localStorage`.

The closet **starts empty** — no clothes are seeded. Add your own jeans, shirts, t-shirts, shorts and everything else.

## What's included

- **Catalogue** — add pieces (name, category: Shirts / T-Shirts / Jeans / Shorts / Shoes / Formals / Ethnic / Gym / Outerwear / Accessories, colour, occasion, favourite), bulk-add one per line (`Name, Category, Colour`), filter and search
- **Today's Look** — outfit suggestion generator by occasion (top + bottom + shoes + extra, clean pieces only), shuffle, save outfit, wear today
- **Saved outfits** — wear or delete
- **Laundry** — wear-today moves pieces to the laundry basket; wash-all marks everything clean; wear history log
- **Insights** — counts by category, colour palette, favourites, most-worn pieces

## Difference from the Muse version

The Muse version of My Closet has photo upload with AI auto-detect (name/category/colour/occasion), weather-aware suggestions, and private per-person closets so each person sees only their own clothes. This standalone file is single-user and local: no photos, no AI, no accounts — whoever opens it on that browser sees the one closet stored there.

Data is per-browser: clearing browser storage deletes it. There is no sync or backup.

## Branch status

A v2 (Muse-interface rebuild with calendar, Eenadu-only Capricorn horoscope, Hyderabad weather and 3-day repeat avoidance) lives on branch `my-closet-v2` and is **not merged** — it awaits Royyyy's approval. This folder is the older standalone copy.
