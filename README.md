# December getaway choice

A public, mobile-friendly page so Ella and Ali can pick a December 2026 city. Live: [https://aliattia10.github.io/january-island-choice/](https://aliattia10.github.io/january-island-choice/)

This is a GitHub Pages *project* site. Asset URLs are relative (`./styles.css`, `./photos/…`) so they resolve under `/january-island-choice/`. Pages serves `main` from `/`. No custom domain.

## The trip shape

Every destination uses the same itinerary, in **1, 2, 3 or 7 nights**. Ella’s flight home is separate, so she can stay longer in Asturias.

1. Ella: Hannover (HAJ) → the city
2. Ali: Oviedo / Asturias (OVD) → the city
3. Stay: N nights in a private room or whole place for two. Check-in on arrival day, check-out on the day you both fly to Asturias. Totals use the cheapest verified private option — never a shared room.
4. Both: the city → Asturias (OVD), two people
5. Days together in Asturias at home (no hotel). Stay as long as you like.
6. Ella flies home whenever she chooses — see **Ella’s flight home**. Not in the trip totals.

A euro trip total is Ella inbound + Ali inbound + dest→OVD (already a two-adult pair) + cheapest verified private stay. Her Asturias → Germany flight is listed separately.

There is no December nonstop from Oviedo. Lufthansa’s direct starts in March 2027. The one confirmed nonstop in this window is Eurowings Bilbao → Düsseldorf.

## What the numbers are

Prices come from [`data/prices.json`](data/prices.json). Flight fares can be refreshed with [`scripts/update_prices.py`](scripts/update_prices.py) (`fast-flights`) and by the daily GitHub Action at 06:30 UTC, which stops after 14 December 2026. That script also refreshes `ella_home` options and the Oviedo date lists. Rebuild the page with [`scripts/_rebuild.py`](scripts/_rebuild.py).

Flight snapshot is 6 December 2026 (sample recheck of listed Google Flights legs plus Oviedo → Frankfurt 24 December; other fares stay on their earlier dates). Economy, no checked bags. Inbound is one adult. The dest→OVD figure in the totals is for two adults.

Rooms were checked 3 December 2026 on Airbnb (airbnb.es, EUR stay totals for 2 adults, fees included). Listings shown unavailable that day keep their earlier price and are labelled unconfirmed. Booking.com hotel euro prices were last checked 22 November 2026 except Brick Palma 3 nights and NV Palacio 7 nights (3 December) — the page labels the rest **recheck live**, but they still compete with Airbnb when choosing the cheapest stay. Nicer 3–4★ rooms from the Booking check came back in USD and stay out of euro totals. 1 USD ≈ 0.911 EUR (EUR/USD ~1.0975 on 27 November) is only for those USD cards.

Google Hotels one-night lines are display only, not in the trip total.

Home flights (`ella_home`) were checked 3 December 2026 on Google Flights, except Oviedo → Hannover on 23 December (home-23), rechecked 5 December, and Oviedo → Frankfurt on 24 December (home-08), rechecked 6 December (`home_flights_checked`). Near Hannover only: HAJ, HAM, BRE, DUS, CGN, plus FRA as a backup. Cheapest into Hannover is Bilbao 23 December €106 (add bus). Cheapest no-bus Oviedo fare into Hannover is 21 December €107. Cheapest overall home flight is Oviedo → Hamburg 20 December €51.

**Cheapest complete trip** (city flights + room, no home flight): 1 night Palma €268. **Best value** per city is the cheapest full city stay (room + all three city flights).

| City | 1 night | 2 nights | 3 nights | 7 nights |
| --- | --- | --- | --- | --- |
| Palma | €268 complete (Airbnb €59) | €346 complete (Airbnb €117) | €485 complete (Airbnb €176) | €756 complete (Airbnb €410) |
| Las Palmas | €378 complete (Airbnb €48) | €582 complete (Airbnb €110) | €412 complete (Booking Isleta €155) | €815 complete (Airbnb €446) |
| Maspalomas | flights €330 + room check live | €606 complete (Airbnb €134) | €397 complete (Airbnb €140) | €892 complete (Airbnb €523) |
| Málaga | €304 complete (Airbnb €39) | €406 complete (Airbnb €112) | €504 complete (Booking NV €115) | €546 complete (Booking NV €314) |
| Barcelona | €321 complete (Airbnb €42) | €405 complete (Airbnb €84) | €443 complete (Airbnb €126) | €738 complete (Booking House €410) |

Maspalomas 1 night had no Airbnb in town within €35–85 — check live. All other 1n/2n stays now have a stored Airbnb price.

Still needs a live check:

- Maspalomas 1n 16–17 December private stay
- Booking.com hotel euro prices (22 November snapshot, except Brick Palma 3n and NV Palacio 7n on 3 December)
- Airbnb listings unconfirmed on 3 December (keep earlier price)
- ALSA buses Gijón → Bilbao / Santander for Ella’s home flight (mid-December tickets not live-verified)

All 1n/2n **returns to Asturias are verified**. Do not fetch those again unless they look stale.

Málaga 18–21 December is not a headline plan: Ella’s return to Asturias on 21 December was not priced.

Prices jump after 22 December, so arriving 14–18 December is best. Food, local buses, airport transfers, attraction tickets, bags and insurance are not included. Self-transfers are separate tickets.

## Local preview

```bash
python3 -m http.server 8080
```

Then visit `http://localhost:8080/`.

## Photographs

Real Wikimedia Commons files in `photos/`. Booking hotel cards use a city photograph labelled as the city, not a hotel façade. Airbnb cards use the listing photo when we have one, otherwise a city photograph. Credits: [`photos/CREDITS.md`](photos/CREDITS.md).

## Licence

Site code is MIT (see `LICENSE`). Photographs remain under their Wikimedia licences.
