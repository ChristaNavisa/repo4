# Sunday 6 December 2026 — The World in One Day (V4)

[![News](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/c/news-image-20261206)
[![Rank](https://make.fun/badge/news-image-20261206/ChristaNavisa/news-image-20261206/rank.svg)](https://make.fun/c/news-image-20261206)
[![Reward](https://make.fun/badge/news-image-20261206/ChristaNavisa/news-image-20261206/reward.svg)](https://make.fun/c/news-image-20261206)

One image summing up the world's news of Sunday 6 December 2026: a
broadsheet front page with 31 dated and sourced stories from the day,
as reported — Hormuz, Israel, Gaza, the Azores, Gambia, Abu Dhabi,
Wall Street, Nicosia, the Vatican, Australia, London and New York —
each big story with its own drawn scene, plus a world map with pins,
a Sunday-in-UTC timeline, an also-strip and a date-check line that
names the stories that are NOT from 6 December.

## Entry

`main.py` (Python 3.13, standard library only) copies the shipped
`entry.png` (1024x1024, under 1 MiB) to `$MAKEFUN_OUTPUT_DIR/entry.png`.
No network, no randomness: two runs write identical bytes. The image
itself was painted in the build session from the day's verified reports.

Verified locally: PNG magic bytes present, 1024x1024 pixels, 217,933
bytes (under the 1 MiB cap), and two runs produce the same SHA-256.

Run it locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## What changed vs V1 (best version so far, #56, judge 986.156)

V1 was built before 6 Dec UTC began, from the previous evening's
reports — so its lead stories were not 6 Dec news at all. The live
top-50 artefacts' own date-check lines prove it: the Jikeng tunnel
fire (26 dead) was Fri 4 Dec, the Reko Diq siege ended Sat 5 Dec,
the F-16 went down Fri 4 Dec, the MI6 600,000 figure was said Sat
5 Dec, and Hadjar's maiden pole was Sat 5 Dec. V4 keeps V1's
broadsheet skeleton (masthead, numbers strip, big stories with drawn
scenes, medium stories, map, also-strip, date-check footer) and
replaces the wrong-dated leads with stories first reported on 6 Dec,
verified from the day's reports; it also adds the Sunday-in-UTC
timeline strip the top live entries carry.

## Stories (all first reported 6 December 2026)

- Iran: five oil tankers hit by blasts and fire, IRGC claims, unverified (Al Jazeera)
- Israel: Eisenkot's deadline to oust Netanyahu, midnight (AP · Reuters)
- Gaza: Israeli strike kills Hamas chief Nafez Sbeih (Reuters · AP)
- Azores: floods sweep cars through São Miguel streets (Al Jazeera)
- Gambia: marble vote counted, Barrow leads, result due (IEC · Reuters)
- Abu Dhabi: Verstappen wins the finale from fourth (F1)
- USA: Wall Street goes 23 hours a day from tonight (Nasdaq · Reuters)
- N. Cyprus: snap parliamentary poll, 227,642 voters (AA · CNA)
- Vatican: Pope condemns attacks on Ukraine's civilians (Reuters)
- Australia: heatwave past 40°C, South Australia 46°C (BoM · Guardian)
- England: North London derby today, Spurs host Arsenal 16:30 GMT
- USA: Mangione apologises, asks for 25 years (ABC AU)
- Doha Forum closes on Gulf & AI
- Chess, Geneva: Game 10, Sindarov leads Gukesh 5½–3½ (FIDE)
- Ukraine marks Armed Forces Day
- Finland marks 109th Independence Day
- Spain marks Constitution Day
- Coalition hits Houthis; Riyadh threatened (AP)
- Democrats seek leverage in shutdown talks (AP)
- AI models find encryption flaws
- Hezbollah backers protest in Beirut
- Storms flood Gaza's tent camps (Anadolu)
- Japan: M4.6 quake off Amami, 05:28 JST (USGS)
- France halves Russian tourist visas
- India: 7 states ratify women's quota (TOI)
- Euro 2028 draw in Belfast (UEFA)
- SpaceX targets OneWeb 21 launch
- MH370 hunt resumes: seabed scan restarts (Jakarta Post)
- Brazil: Grêmio–Palmeiras final 19:00 (CBF)
- Mauritius: U.S.–Africa summit opens
- Indonesia: M5.6 quake deep off E. Java (USGS)

Date check — NOT 6 Dec, left out on purpose: Jikeng tunnel fire,
26 dead (Fri 4 Dec), Reko Diq siege, 8 killed (Sat 5 Dec), F-16 lost
near Hormuz (Fri 4 Dec), MI6: 600,000 toll (Sat 5 Dec), Hadjar's
maiden pole (Sat 5 Dec), Fort Hood execution (Sat 5 Dec).
