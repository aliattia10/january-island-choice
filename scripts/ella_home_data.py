"""Confirmed Ella home-flight options from Google Flights.

3 Dec 2026 snapshot, except OVD→HAJ 23 Dec (home-23) rechecked 5 Dec 2026
and OVD→FRA 24 Dec (home-08) rechecked 6 Dec 2026.

Do not invent airline, times, or prices. Calendar-only / unverified rows
are labelled as such. gf() is passed in so generated extra-date URLs match
the rest of the site.
"""

from __future__ import annotations


HOME_IATA = {
    "OVD": "Oviedo",
    "BIO": "Bilbao",
    "SDR": "Santander",
    "HAJ": "Hannover",
    "HAM": "Hamburg",
    "BRE": "Bremen",
    "DUS": "Düsseldorf",
    "CGN": "Cologne",
    "FRA": "Frankfurt",
}

# Near Hannover first. Frankfurt is the backup even though the train is similar to Düsseldorf.
NEAR_ORDER = ["HAJ", "HAM", "BRE", "DUS", "CGN", "FRA"]

TRAIN_TO_HAJ = {
    "HAJ": "S5 about 15–18 min to Hannover Hbf — you land at home.",
    "BRE": "About 1 hour plus the airport tram.",
    "HAM": "ICE about 1h15 after the airport S-Bahn.",
    "DUS": "ICE about 2h25 to Hannover Hbf.",
    "FRA": "ICE about 2h20 from Flughafen Fernbahnhof.",
    "CGN": "ICE about 2h33.",
}

BUS = {
    "BIO": "Add a bus from Gijón: about €31–50 and 4.5–6 hours (ALSA + airport bus). Mid-December tickets not live-verified.",
    "SDR": "Add a bus from Gijón: about €20–23 and 3–4 hours. Mid-December tickets not live-verified.",
}


def opt(
    rank: int,
    origin: str,
    dest: str,
    dates: list[str],
    price: int,
    airline: str,
    stops: int,
    via: str,
    duration: str,
    times: str,
    gf_url: str,
    extra_links: list[dict] | None = None,
    badges: list[str] | None = None,
    note: str = "",
    fetch: bool = True,
    primary: str | None = None,
) -> dict:
    primary = primary or dates[0]
    links = [{"date": primary, "gf_url": gf_url}]
    for item in extra_links or []:
        if item["date"] != primary:
            links.append(item)
    return {
        "id": f"home-{rank:02d}",
        "rank": rank,
        "origin": origin,
        "destination": dest,
        "date": primary,
        "dates": dates,
        "price_eur": price,
        "price_status": "known",
        "airline": airline,
        "stops": stops,
        "via": via or None,
        "nonstop": stops == 0,
        "duration": duration,
        "times": times,
        "gf_url": gf_url,
        "links": links,
        "train_to_haj": TRAIN_TO_HAJ[dest],
        "bus": BUS.get(origin),
        "badges": badges or [],
        "note": note,
        "verified": True,
        "fetch": fetch,
        "adults": 1,
    }


def cal_row(origin: str, dest: str, date: str, price: int, airline: str, gf_fn, url: str | None = None, fetch: bool = True) -> dict:
    return {
        "id": f"cal-{origin.lower()}-{dest.lower()}-{date[5:7]}{date[8:10]}",
        "origin": origin,
        "destination": dest,
        "date": date,
        "price_eur": price,
        "price_status": "known",
        "airline": airline,
        "gf_url": url or gf_fn(date, origin, dest, 1),
        "verified": True,
        "fetch": fetch,
        "adults": 1,
        "nonstop": False,
    }


def payload(gf) -> dict:
    options = [
        opt(
            1, "BIO", "DUS", ["2026-12-21"], 60, "Eurowings", 0, "",
            "1h55", "15:40–17:35",
            "https://www.google.com/travel/flights/search?tfs=CBwQAhoeEgoyMDI2LTEyLTIxagcIARIDQklPcgcIARIDRFVTQAFIAXABggELCP___________wGYAQI&curr=EUR&hl=en",
            badges=["nonstop"],
            note="The only confirmed nonstop. Flight-only is €60 (the €17 Google Flights figure looked like a glitch, so we kept €60). After the bus the door-to-airport total is usually higher than flying from Oviedo, but the hop itself is a short afternoon.",
        ),
        opt(
            4, "OVD", "DUS", ["2026-12-24"], 68, "Air Europa", 1, "MAD",
            "12h30", "21:05–09:35+1",
            "https://www.google.com/travel/flights/search?tfs=CBwQAhoeEgoyMDI2LTEyLTI0agcIARIDT1ZEcgcIARIDRFVTQAFIAXABggELCP___________wGYAQI&curr=EUR&hl=en",
            note="Overnight 24 Dec 21:05–09:35+1. The daytime Air Europa 10:35–17:45 is €76; Vueling 23:00 is €72. Hamburg €63 on 24 Dec (overnight) is cheaper from Oviedo.",
        ),
        opt(
            5, "OVD", "DUS", ["2026-12-17"], 76, "Air Europa", 1, "MAD",
            "12h30", "21:05–09:35+1",
            "https://www.google.com/travel/flights/search?tfs=CBwQAhoeEgoyMDI2LTEyLTE3agcIARIDT1ZEcgcIARIDRFVTQAFIAXABggELCP___________wGYAQI&curr=EUR&hl=en",
            note="Overnight 17 Dec. 21, 27 and 29 Dec are €68 on the same overnight hop.",
        ),
        opt(
            9, "OVD", "DUS", ["2026-12-21", "2026-12-27", "2026-12-29"], 68, "Air Europa", 1, "MAD",
            "12h30", "21:05–09:35+1",
            "https://www.google.com/travel/flights/search?tfs=CBwQAhoeEgoyMDI2LTEyLTIxagcIARIDT1ZEcgcIARIDRFVTQAFIAXABggELCP___________wGYAQI&curr=EUR&hl=en",
            extra_links=[
                {"date": "2026-12-27", "gf_url": gf("2026-12-27", "OVD", "DUS", 1)},
                {"date": "2026-12-29", "gf_url": gf("2026-12-29", "OVD", "DUS", 1)},
            ],
            note="Overnight €68 on 21, 27 and 29 December. 17 Dec is €76. Beats 21 Dec Frankfurt €71.",
            primary="2026-12-21",
        ),
        opt(
            6, "OVD", "HAM", ["2026-12-24"], 63, "Vueling", 1, "BCN",
            "11h35", "23:00–10:35+1",
            "https://www.google.com/travel/flights/search?tfs=CBwQAhoeEgoyMDI2LTEyLTI0agcIARIDT1ZEcgcIARIDSEFNQAFIAXABggELCP___________wGYAQI&curr=EUR&hl=en",
            note="Overnight 24 Dec, lands 10:35, then ICE about 1h15. Oviedo–Hamburg 20 Dec €51 is cheaper. The next option that day, 14:55 Vueling, is €120.",
        ),
        opt(
            7, "BIO", "DUS", ["2026-12-24"], 77, "Air Europa", 1, "MAD",
            "9h15", "08:30–17:45",
            "https://www.google.com/travel/flights/search?tfs=CBwQAhoeEgoyMDI2LTEyLTI0agcIARIDQklPcgcIARIDRFVTQAFIAXABggELCP___________wGYAQI&curr=EUR&hl=en",
            note="Add the bus. 17 and 28 Dec overnight are €69; 24 Dec daytime is €77.",
        ),
        opt(
            10, "BIO", "DUS", ["2026-12-17", "2026-12-28"], 69, "Air Europa", 1, "MAD",
            "12h30", "21:05–09:35+1",
            gf("2026-12-17", "BIO", "DUS", 1),
            extra_links=[
                {"date": "2026-12-28", "gf_url": gf("2026-12-28", "BIO", "DUS", 1)},
            ],
            note="Add the bus. Overnight 21:05–09:35+1. On 28 Dec the Eurowings nonstop 15:40 is €75.",
            primary="2026-12-17",
        ),
        opt(
            8, "OVD", "FRA", ["2026-12-24"], 60, "Air Europa", 1, "MAD",
            "7h20 or 12h40", "10:35–17:55 or 21:05–09:45+1",
            "https://www.google.com/travel/flights/search?tfs=CBwQAhoeEgoyMDI2LTEyLTI0agcIARIDT1ZEcgcIARIDRlJBQAFIAXABggELCP___________wGYAQI&curr=EUR&hl=en",
            note="Backup option. Rechecked 6 December 2026: €60. Cheapest confirmed Oviedo–Frankfurt in this window. Not in the city trip totals.",
            primary="2026-12-24",
        ),
        opt(
            28, "OVD", "FRA", [
                "2026-12-23", "2026-12-26", "2026-12-27",
                "2026-12-28", "2026-12-29", "2026-12-30", "2026-12-31",
            ], 71, "Air Europa", 1, "MAD",
            "7h20 or 12h40", "10:35–17:55 or 21:05–09:45+1",
            "https://www.google.com/travel/flights/search?tfs=CBwQAhoeEgoyMDI2LTEyLTIzagcIARIDT1ZEcgcIARIDRlJBQAFIAXABggELCP___________wGYAQI&curr=EUR&hl=en",
            extra_links=[
                {"date": d, "gf_url": gf(d, "OVD", "FRA", 1)}
                for d in [
                    "2026-12-26", "2026-12-27",
                    "2026-12-28", "2026-12-29", "2026-12-30", "2026-12-31",
                ]
            ],
            note="Backup option. Late-December Oviedo–Frankfurt cluster from the earlier check (€71). 24 December is now €60. 21 December is also €71. 25 December is €91.",
            primary="2026-12-23",
        ),
        opt(
            13, "OVD", "FRA", ["2026-12-21"], 71, "Air Europa", 1, "MAD",
            "7h20", "10:35–17:55",
            "https://www.google.com/travel/flights/search?tfs=CBwQAhoeEgoyMDI2LTEyLTIxagcIARIDT1ZEcgcIARIDRlJBQAFIAXABggELCP___________wGYAQI&curr=EUR&hl=en",
            note="Same €71 as the late-December Frankfurt cluster. Morning 7h20.",
        ),
        opt(
            14, "SDR", "FRA", ["2026-12-28"], 126, "Iberia", 1, "",
            "12h30", "10:05–22:35",
            "https://www.google.com/travel/flights/search?tfs=CBwQAhoeEgoyMDI2LTEyLTI4agcIARIDU0RScgcIARIDRlJBQAFIAXABggELCP___________wGYAQI&curr=EUR&hl=en",
            note="Iberia, 1 stop, 10:05–22:35. Plus the bus ~€20–23; worse than Oviedo–Frankfurt €71 that day.",
        ),
        opt(
            16, "SDR", "HAM", ["2026-12-19"], 82, "Vueling, Iberia", 1, "BCN",
            "16h00", "18:00–10:00+1",
            "https://www.google.com/travel/flights/search?tfs=CBwQAhoeEgoyMDI2LTEyLTE5agcIARIDU0RScgcIARIDSEFNQAFIAXABggELCP___________wGYAQI&curr=EUR&hl=en",
            note="Plus the bus; long layover. Oviedo options are usually better.",
        ),
        opt(
            17, "BIO", "HAM", ["2026-12-19"], 100, "Vueling, Iberia", 1, "BCN",
            "14h20", "19:40–10:00+1",
            "https://www.google.com/travel/flights/search?tfs=CBwQAhoeEgoyMDI2LTEyLTE5agcIARIDQklPcgcIARIDSEFNQAFIAXABggELCP___________wGYAQI&curr=EUR&hl=en",
            note="Plus the bus; long layover.",
        ),
        opt(
            18, "OVD", "HAM", ["2026-12-20"], 51, "Vueling, Iberia", 1, "BCN",
            "11h35", "23:00–10:35+1",
            "https://www.google.com/travel/flights/search?tfs=CBwQAhoeEgoyMDI2LTEyLTIwagcIARIDT1ZEcgcIARIDSEFNQAFIAXABggELCP___________wGYAQI&curr=EUR&hl=en",
            badges=["cheapest", "cheapest_ovd", "ham_ovd"],
            note="Cheapest overall and cheapest from Oviedo. Overnight 20 Dec, lands 10:35, then ICE about 1h15. Beats same-day Frankfurt €98.",
        ),
        opt(
            19, "BIO", "HAJ", ["2026-12-23"], 106, "Vueling, Iberia", 1, "BCN",
            "10h25", "23:00–09:25+1",
            "https://www.google.com/travel/flights/search?tfs=CBwQAhoeEgoyMDI2LTEyLTIzagcIARIDQklPcgcIARIDSEFKQAFIAXABggELCP___________wGYAQI&curr=EUR&hl=en",
            badges=["cheapest_haj"],
            note="Lands at home. Cheapest flight into Hannover (23 Dec). Plus the bus (~€31–50). The cheapest no-bus Oviedo fare into Hannover is 21 December €107. 23 December Oviedo is €124.",
        ),
        opt(
            20, "OVD", "FRA", ["2026-12-17"], 91, "Air Europa", 1, "MAD",
            "7h20", "10:35–17:55",
            "https://www.google.com/travel/flights/search?tfs=CBwQAhoeEgoyMDI2LTEyLTE3agcIARIDT1ZEcgcIARIDRlJBQAFIAXABggELCP___________wGYAQI&curr=EUR&hl=en",
            note="Düsseldorf €76 overnight is kinder on this date.",
        ),
        opt(
            21, "OVD", "HAM", ["2026-12-17"], 92, "Vueling, Iberia", 1, "BCN",
            "5h20", "14:55–20:15",
            "https://www.google.com/travel/flights/search?tfs=CBwQAhoeEgoyMDI2LTEyLTE3agcIARIDT1ZEcgcIARIDSEFNQAFIAXABggELCP___________wGYAQI&curr=EUR&hl=en",
            note="Short connection, close to home. 17 December Frankfurt is €91.",
        ),
        opt(
            22, "BIO", "HAJ", ["2026-12-30"], 112, "Vueling, Iberia", 1, "BCN",
            "10h25", "23:00–09:25+1",
            "https://www.google.com/travel/flights/search?tfs=CBwQAhoeEgoyMDI2LTEyLTMwagcIARIDQklPcgcIARIDSEFKQAFIAXABggELCP___________wGYAQI&curr=EUR&hl=en",
            note="Lands at home. Plus the bus versus Oviedo–Hannover €155 that day. From Oviedo, 21 December €107 is the cheaper no-bus option. 23 December Oviedo is €124.",
        ),
        opt(
            23, "OVD", "HAJ", ["2026-12-23"], 124, "Vueling, Iberia", 1, "BCN",
            "10h25", "23:00–09:25+1",
            "https://www.google.com/travel/flights/search?tfs=CBwQAhoeEgoyMDI2LTEyLTIzagcIARIDT1ZEcgcIARIDSEFKQAFIAXABggELCP___________wGYAQI&curr=EUR&hl=en",
            badges=["haj_ovd"],
            note="Lands at home, no bus. Rechecked 5 December 2026: €124 (next fare on this search €239). No longer the cheapest into Hannover — Bilbao 23 December €106 plus the bus, or Oviedo 21 December €107 with no bus.",
        ),
        opt(
            24, "OVD", "HAJ", ["2026-12-18"], 137, "Vueling, Iberia", 1, "BCN",
            "10h25", "23:00–09:25+1",
            "https://www.google.com/travel/flights/search?tfs=CBwQAhoeEgoyMDI2LTEyLTE4agcIARIDT1ZEcgcIARIDSEFKQAFIAXABggELCP___________wGYAQI&curr=EUR&hl=en",
            note="18 December lands at home. Same-day Frankfurt is €141.",
        ),
        opt(
            27, "OVD", "HAJ", ["2026-12-21"], 107, "Vueling, Iberia", 1, "BCN",
            "10h25", "23:00–09:25+1",
            gf("2026-12-21", "OVD", "HAJ", 1),
            note="Lands at home, no bus. Cheapest Oviedo fare that lands at home. 23 December Oviedo is €124.",
        ),
        opt(
            25, "OVD", "HAJ", ["2026-12-30"], 155, "Vueling", 1, "BCN",
            "10h25", "23:00–09:25+1",
            "https://www.google.com/travel/flights/search?tfs=CBwQAhoeEgoyMDI2LTEyLTMwagcIARIDT1ZEcgcIARIDSEFKQAFIAXABggELCP___________wGYAQI&curr=EUR&hl=en",
            note="Above Frankfurt €71 that day; lands at home.",
        ),
        opt(
            26, "OVD", "HAJ", ["2026-12-28"], 144, "Vueling", 1, "BCN",
            "10h25", "23:00–09:25+1",
            "https://www.google.com/travel/flights/search?tfs=CBwQAhoeEgoyMDI2LTEyLTI4agcIARIDT1ZEcgcIARIDSEFKQAFIAXABggELCP___________wGYAQI&curr=EUR&hl=en",
            note="Above Frankfurt €71; lands at home.",
        ),
        opt(
            2, "BIO", "BRE", ["2026-12-22"], 188, "KLM", 1, "",
            "5h55", "11:55–17:50",
            gf("2026-12-22", "BIO", "BRE", 1),
            note="Cheapest verified Bremen fare. Plus the bus. Still much worse than Hamburg or Düsseldorf.",
        ),
        opt(
            3, "BIO", "CGN", ["2026-12-18"], 235, "Lufthansa", 1, "",
            "4h55", "07:30–12:25",
            gf("2026-12-18", "BIO", "CGN", 1),
            note="Cheapest verified Cologne fare. Plus the bus. Still much worse than Hamburg or Düsseldorf.",
        ),
    ]

    fra_given = {
        "2026-12-17": "https://www.google.com/travel/flights/search?tfs=CBwQAhoeEgoyMDI2LTEyLTE3agcIARIDT1ZEcgcIARIDRlJBQAFIAXABggELCP___________wGYAQI&curr=EUR&hl=en",
        "2026-12-21": "https://www.google.com/travel/flights/search?tfs=CBwQAhoeEgoyMDI2LTEyLTIxagcIARIDT1ZEcgcIARIDRlJBQAFIAXABggELCP___________wGYAQI&curr=EUR&hl=en",
        "2026-12-24": "https://www.google.com/travel/flights/search?tfs=CBwQAhoeEgoyMDI2LTEyLTI0agcIARIDT1ZEcgcIARIDRlJBQAFIAXABggELCP___________wGYAQI&curr=EUR&hl=en",
    }
    ovd_fra = []
    fra_days = [
        ("2026-12-17", 91, "Air Europa"),
        ("2026-12-18", 141, "Air Europa"),
        ("2026-12-19", 116, "Air Europa"),
        ("2026-12-20", 98, "Air Europa"),
        ("2026-12-21", 71, "Air Europa"),
        ("2026-12-22", 169, "Air Europa"),
        ("2026-12-23", 71, "Air Europa"),
        ("2026-12-24", 60, "Air Europa"),
        ("2026-12-25", 91, "Air Europa"),
        ("2026-12-26", 71, "Air Europa"),
        ("2026-12-27", 71, "Air Europa"),
        ("2026-12-28", 71, "Air Europa"),
        ("2026-12-29", 71, "Air Europa"),
        ("2026-12-30", 71, "Air Europa"),
        ("2026-12-31", 71, "Air Europa"),
    ]
    for date, price, airline in fra_days:
        ovd_fra.append(cal_row("OVD", "FRA", date, price, airline, gf, fra_given.get(date)))

    haj_given = {
        "2026-12-18": "https://www.google.com/travel/flights/search?tfs=CBwQAhoeEgoyMDI2LTEyLTE4agcIARIDT1ZEcgcIARIDSEFKQAFIAXABggELCP___________wGYAQI&curr=EUR&hl=en",
        "2026-12-23": "https://www.google.com/travel/flights/search?tfs=CBwQAhoeEgoyMDI2LTEyLTIzagcIARIDT1ZEcgcIARIDSEFKQAFIAXABggELCP___________wGYAQI&curr=EUR&hl=en",
        "2026-12-28": "https://www.google.com/travel/flights/search?tfs=CBwQAhoeEgoyMDI2LTEyLTI4agcIARIDT1ZEcgcIARIDSEFKQAFIAXABggELCP___________wGYAQI&curr=EUR&hl=en",
        "2026-12-30": "https://www.google.com/travel/flights/search?tfs=CBwQAhoeEgoyMDI2LTEyLTMwagcIARIDT1ZEcgcIARIDSEFKQAFIAXABggELCP___________wGYAQI&curr=EUR&hl=en",
    }
    ovd_haj = []
    for date, price, airline in [
        ("2026-12-18", 137, "Vueling, Iberia"),
        ("2026-12-21", 107, "Vueling, Iberia"),
        ("2026-12-23", 124, "Vueling, Iberia"),
        ("2026-12-28", 144, "Vueling"),
        ("2026-12-30", 155, "Vueling"),
    ]:
        ovd_haj.append(cal_row("OVD", "HAJ", date, price, airline, gf, haj_given.get(date)))

    keep = set(NEAR_ORDER)
    options = [o for o in options if o["destination"] in keep]
    options.sort(
        key=lambda o: (
            NEAR_ORDER.index(o["destination"]),
            o["price_eur"],
            0 if o["origin"] == "OVD" else 1,
            o["date"],
        )
    )
    for i, row in enumerate(options, 1):
        row["rank"] = i

    return {
        "checked": "2026-12-06",
        "window_start": "2026-12-17",
        "window_end": "2027-01-04",
        "options": options,
        "calendar": {"ovd_fra": ovd_fra, "ovd_haj": ovd_haj},
        "near_order": NEAR_ORDER,
        "cheapest_by_airport": [
            {
                "airport": "HAJ",
                "name": "Hannover",
                "price_eur": 106,
                "from": "BIO",
                "verified": True,
                "note": "Closest. Cheapest flight is Bilbao 23 Dec €106 (add bus). Cheapest no-bus Oviedo fare into Hannover is 21 Dec €107. 23 Dec Oviedo is €124 (next fare on that search €239). Bilbao 30 Dec is €112 (add bus). From Oviedo: €107 on 21 Dec, €124 on 23 Dec, €137 on 18 Dec, €144 on 28 Dec, €155 on 30 Dec. Also opened: 17 Dec €467 and 26 Dec €363 (Air Europa+KLM, 2 stops); 19 Dec €300; 24 Dec €180 (skip the 34h25 itinerary). S5 about 15–18 min.",
            },
            {
                "airport": "HAM",
                "name": "Hamburg",
                "price_eur": 51,
                "from": "OVD",
                "verified": True,
                "note": "Vueling/Iberia via Barcelona, 20 Dec 23:00–10:35+1. Also €63 on 24 Dec, €92 on 17 Dec (short 5h20). The next option on 24 Dec, 14:55 Vueling, is €120. ICE about 1h15 after S-Bahn.",
            },
            {
                "airport": "DUS",
                "name": "Düsseldorf",
                "price_eur": 60,
                "from": "BIO",
                "verified": True,
                "note": "Eurowings nonstop, 21 Dec 15:40–17:35 (add bus). From Oviedo: €68 overnight 21:05–09:35+1 on 21, 24, 27 and 29 Dec; 17 Dec overnight is €76. ICE about 2h25.",
            },
            {
                "airport": "FRA",
                "name": "Frankfurt",
                "price_eur": 60,
                "from": "OVD",
                "verified": True,
                "note": "Backup. Air Europa via Madrid, 24 Dec €60 (rechecked 6 Dec 2026). 21, 23 and 26–31 Dec €71 from the earlier check. 17 Dec €91, 18 Dec €141, 19 Dec €116, 20 Dec €98, 22 Dec €169, 25 Dec €91. ICE about 2h20 from Flughafen Fernbahnhof.",
            },
            {
                "airport": "BRE",
                "name": "Bremen",
                "price_eur": 188,
                "from": "BIO",
                "verified": True,
                "note": "KLM, 1 stop, 22 Dec 11:55–17:50, 5h55 (add bus). From Oviedo: €210 on 24 Dec (Air Europa+KLM, 2 stops Madrid+Amsterdam), €287 on 21 Dec. Still much worse than Hamburg or Düsseldorf.",
            },
            {
                "airport": "CGN",
                "name": "Cologne",
                "price_eur": 235,
                "from": "BIO",
                "verified": True,
                "note": "Lufthansa, 1 stop, 18 Dec 07:30–12:25, 4h55 (add bus). From Oviedo: €361 on 24 Dec, €676 on 21 Dec. Still much worse than Hamburg or Düsseldorf. ICE about 2h33.",
            },
        ],
        "buses": {
            "sdr": "Santander Airport about €20–23 and 3–4 hours from Gijón. Not live-verified for the exact mid-December day.",
            "bio": "Bilbao Airport about €31–50 and 4.5–6 hours from Gijón (coach to Bilbao Intermodal plus Bizkaibus A3247, about 15–20 min). Not live-verified for the exact mid-December day.",
        },
        "gaps": [
            "Only airports about 2.5 hours or less from Hannover are listed, plus Frankfurt as a backup. Amsterdam, Berlin and Eindhoven are too far, so they are not options here.",
            "No December nonstop from Oviedo to Hannover, Frankfurt, Hamburg or Düsseldorf. Lufthansa’s Oviedo–Frankfurt nonstop starts March 2027. The one confirmed nonstop is Eurowings Bilbao–Düsseldorf.",
            "Oviedo–Hannover 17 Dec €467 and 26 Dec €363 (Air Europa+KLM, 2 stops) now loaded — not useful next to €107 on 21 Dec. 23 Dec Oviedo is €124 (rechecked 5 Dec; next fare on that search €239). 19 Dec €300; 24 Dec €180 (skip the 34h25 itinerary). 2–3 January still Google Oops.",
            "Bilbao–Frankfurt December calendar was incomplete (only 1–4 January priced, from €127) and is not a recommendation.",
            "Santander–Bremen calendar failed; Santander–Düsseldorf looked expensive where priced. Santander–Hannover calendar from €203, incomplete.",
            "Santiago (SCQ) was not fully scanned; Ryanair from Santander/Santiago does not fly these German airports.",
            "Secondary airports Dortmund, Paderborn, Hahn, Weeze: no useful priced calendar days from Oviedo or Bilbao in this scrape.",
            "Bremen and Cologne are listed because they are near Hannover, but the cheapest verified fares (€188 Bilbao–Bremen, €235 Bilbao–Cologne) are still much worse than Hamburg or Düsseldorf.",
            "Fares move. 6 December 2026 rechecked only Oviedo → Frankfurt on 24 December among home options (now €60). Oviedo → Hannover on 23 December is still from 5 December. Every other home option is still from 3 December 2026. Recheck before you pay.",
        ],
    }
