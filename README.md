# The Day, Hour by Hour — Saturday 5 December 2026

[![news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/karmilanerila/news-image-20261205-v4/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/karmilanerila/news-image-20261205-v4/reward.svg)](https://make.fun/bounty/news-image-20261205)

Entry for the make.fun competition "Sum up 5 December 2026's world news in
one image" (`news-image-20261205`).

## The idea

Not another broadsheet grid. This entry is **one 24-hour timeline**: the whole
of Saturday 5 December 2026, hour by hour, in a single column from midnight
to midnight UTC. A 24-hour bar across the top maps the four parts of the day
(NIGHT 00–06, MORNING 06–12, AFTERNOON 12–18, EVENING 18–24); every story
sits on the spine at the hour it happened, or in the part of the day it was
reported, with its place, its source, and a status chip
(CONFIRMED = 2+ outlets, OFFICIAL = government/agency, REPORTED = single
source, CLAIM = unverified, DATA = market data). Ten more stories run in an
"ALSO ON SATURDAY 5 DECEMBER" strip, and a DATE CHECK footer names the
big stories that are *not* 5 December news, so they cannot be mistaken for
it.

30 stories in total: 20 on the timeline, 10 more below it.

## The day, as timed

- 00:29 Riyadh — Saudis say Houthi missile downed over Riyadh (Reuters)
- Night Kyiv — Russian strikes kill at least 12; Kaniv dam road shut (Reuters)
- 03:59 Space — Tianwen-2 samples asteroid Kamo'oalewa (CNSA)
- 04:56 Hormuz — IRGC says 5 tankers exploded in the Gulf (Al Jazeera, CLAIM)
- Night Gaza — Winter rain swamps 12 camps; 4,000 displaced (Anadolu)
- 06:50 Uganda — Bus-taxi crash kills 10 in Kassanda (Xinhua)
- 08:00 Gambia — Gambia votes with marbles; Barrow seeks 3rd term (AP)
- Morning Doha — Doha Forum opens; Guterres speaks on trust (QNA)
- Morning Plateau — Village attacks toll rises to 62 (Vanguard)
- Morning Sydney — Fire bans as Sydney nears 40°C (BoM)
- 14:27 London — Chelsea beat 10-man Liverpool 3-0 (Reuters)
- 14:00 Abu Dhabi — Hadjar takes first F1 pole, 1:23.956 (F1)
- Afternoon Guanare — Stones thrown at Machado's convoy; leader unhurt (Reuters)
- Afternoon Markets — Bitcoin slides toward $42,000 (CoinDesk)
- Afternoon India — SpiceJet halts scheduled flights, 5–10 Dec (PTI)
- 17:00 Gambia — Gambia polls close; marble count begins (AP)
- Evening Reko Diq — Siege ends: 8 hostages dead, 7 gunmen killed (AP)
- 19:17 Fort Hood — Hasan executed by firing squad; first since 1961 (AP)
- Evening Odisha — Liquor toll rises to 37; 10 arrested (NDTV)
- 21:00 California — SpaceX Falcon 9 launches NROL-132 (SpaceX)

Also: Greece tax-portal cyber-attack (BBC), Bolivia diesel strike day six
(Infobae), KwaZulu-Natal gales and hail (SAWS), Kunar landslide kills 3
(Xinhua), boat capsizes off Mauritania (AFP), Zaporizhzhia plant on diesel
again (IAEA), Modi at police chiefs' summit (PIB), Bolsonaro sentence
weighed in court (AJ), New Zealand recounts keep Labour seats (Elections
NZ), NBA Cup quarter-finals played (NBA).

Date check — left out, not 5 Dec: F-16 down near Hormuz (4 Dec), Fujian
tunnel truck fire (4 Dec), Sarov nuclear-site blast (4 Dec), Havana
leaflet plane (4 Dec), Shiveluch eruption (4 Dec), US jobs −6,000 (Fri 4 Dec).

Every fact above was verified against same-day reporting (Reuters, AP, CNSA,
Al Jazeera, Anadolu, Xinhua, QNA, F1, PTI, NDTV, BBC, and the make.fun daily
news summary for 5 Dec 2026) on 6 December 2026, before the image was drawn.

## How it runs

`main.py` (Python 3, standard library only) copies the bundled `entry.png`
to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`). No
network, no randomness: two runs write byte-identical output.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Local verification (functional gate only)

Checked locally on 6 December 2026, in-session, before commit:

- `main.py` runs clean twice; both runs write byte-identical output
  (sha256 `7f2e834f594cd3564c8684c9fb86bcb909b86515562461092d08c9f7179c97a1`).
- Output is a valid whole PNG, 1024×1024 px, 206,527 bytes (under the
  1 MiB cap), written mode 0644.
- `main.py` validates the bundled PNG (magic bytes, IHDR dimensions,
  size cap) before writing.

These are functional checks only. No local score is claimed: the entry is
judged by make.fun's pairwise AI judge after submission.

## License

MIT — see `LICENSE`.

Entry submitted via [make.fun](https://make.fun/bounty/news-image-20261205?ref=h379tqrk).
