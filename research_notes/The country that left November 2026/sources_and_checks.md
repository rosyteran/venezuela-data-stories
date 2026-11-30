# The country that left: sources and checks

Story: [emigration/emigration.py](../../emigration/emigration.py), started 30 November 2026.

## How the research was done

- **Deep-research run (30 November 2026):** 19 sources fetched and 55 claims extracted. 25 claims were checked by three verifiers each: 20 survived and 5 were refuted. It found nothing verified on why people left, so a second, targeted search went after the surveys.
- **Targeted search:** an agent downloaded the ENCOVI presentations (2017-2025), IOM's Venezuela Crisis Response Plan 2026, R4V's August 2026 population update and the OPEC Annual Statistical Bulletins, and saved their text.
- **Own checks:** I downloaded the UNHCR, World Bank and V-Dem data myself through their APIs. I re-read the key passages myself before anything went into `facts.csv`, `reasons.csv` or the text: the Pew page, the ENCOVI 2021 and 2024 slides, the IOM returns passage, the R4V stock map and the OPEC tables. The two IOM press releases block automated downloads, so a fetch agent read them and returned the exact sentences.

## Findings

| Figure | Value | Source | Confidence |
|---|---|---|---|
| Venezuelans displaced abroad | 12,831 (2014); 7,726,768 (2026) | UNHCR Refugee Data Finder API | high |
| Change in counting | From 2018 UNHCR counts "other people in need of international protection": 2,592,947 that year | UNHCR API | high |
| Share of all Venezuelans abroad, 2025 | about 21% | UNHCR total divided by (World Bank population + UNHCR total) | medium. The World Bank counts residents; the UNHCR total leaves out Venezuelans abroad on ordinary visas |
| Host countries, 2026 | Colombia 2.84 M, Peru 1.63 M, Brazil 797,299, Chile 669,408, Ecuador 440,450 | UNHCR API. Matches R4V's August 2026 stock map for Latin America | high |
| US and Spain in the UNHCR data | 408,111 and 311,521 | UNHCR counts only refugees and asylum seekers there | high. Not the full Venezuelan population in either country |
| Latin America and the Caribbean | 6.98 million, August 2026 | R4V stock map | high |
| Main reason for leaving: work | 69% (2017), 70% (2018), 83% (2019-20), 86% (2021), 77% (2023), 78% (2024) | ENCOVI 2024 presentation, slide 33 | medium-high. Read from chart labels; the three groups add up to 99-101 in every year |
| 2021 detail | work 86, family 6, study 1, health 1, insecurity 1, political 1, other 4 | ENCOVI 2021 presentation | high (printed values) |
| Brazil border survey, Jan-Mar 2018 | 67% economic or labour reasons; 22% lack of food and medical services | IOM press release | high, but old |
| Income per person | $4,643 (2013) to $1,256 (2020), constant 2015 dollars | World Bank NY.GDP.PCAP.KD | high |
| Liberal democracy index | 0.109 (2013) to 0.042 (2025) | V-Dem 2026, via Our World in Data | high |
| Corruption Perceptions Index | 20 (2013) to 10 (2025) | Transparency International (same file as the Worse than a war story) | high |
| Remittances | $130 million (2014) to $4.305 billion (2025) | World Bank BX.TRF.PWKR.CD.DT, updated 11 Nov 2026 | high. The 2025 figure may be revised |
| Oil export value | $71.7 billion (2014), $5.2 billion (2020), $18.4 billion (2024) | OPEC ASB Table 2.5, latest edition per year | medium. OPEC revises past years by large amounts |
| People of Venezuelan origin in the US | 1.2 million (2024), +119% since 2019 | Pew, ACS 2024 | high. Includes people born in the US |
| Bachelor's degree or more | 49% (Venezuelan origin), 37% (all US), 21% (other Hispanics) | Pew | high |
| Spending by Venezuelan households, 8 countries | over $10.6 billion a year; tax payments about 1.2% of tax revenue | IOM press release, 18 Dec 2025 | medium. Gross spending, not a net effect |
| Colombia | $529.1 million "economic impact" in 2022; almost 2% of tax revenue | IOM press release, 25 Apr 2024 | medium. The release does not define the "economic impact" |
| Land border crossings | end of 2024: 58% leaving, 42% returning. 2025: 57% returning, 43% leaving | IOM Crisis Response Plan 2026 (DTM data) | high. Crossings, not people |

## Corrected before publishing

- **The 2018 jump:** the first draft named 2018 as the year with the biggest increase. Most of that increase is UNHCR's new counting group, so the text now gives the yearly growth from 2019 on, and the chart shows the new group separately with a note.
- **Growth after 2023:** the draft said the count "stopped growing" between 2023 and 2026. It grew by about 430,000 in that time. The text now says growth slowed, with the yearly figures.
- **IOM tax share:** a quoted fragment did not read as a sentence. The text now gives the number and links the release.
- **"Income per person fell 73%":** the [Worse than a war](../Worse%20than%20a%20war%20November%202026/sources_and_checks.md) note lists "World Bank GDP per person fell 73% (2013-2020)" as refuted 0-3. That verdict was about a secondary source's claim. This story computes the figure itself from the World Bank API (NY.GDP.PCAP.KD, last updated 11 November 2026): 4,642.55 in 2013 and 1,255.86 in 2020, a fall of 72.9%.

## Refuted in verification (do not use)

- "8 to 9 million Venezuelans abroad, 25-28% of the population."
- "IOM ranks economic collapse above political causes." The plan describes drivers; it does not rank them from a survey.
- "Migration patterns did not change after Maduro's removal."
- A secondary article's version of IOM's $10.6 billion figure, which mixed up yearly and cumulative.

## Left out (not verified well enough)

- IOM border counts for January-September 2026 (61% of land entries). Only a search snippet of a press article was found.
- NFAP's model of the fiscal effect of Venezuelans with Temporary Protected Status. It is an advocacy group's projection.
- Labour force participation, income, business ownership and taxes paid by Venezuelans in the US. No primary source was fetched.
- Doctors and other professionals abroad, and notable individuals. Nothing survived verification.
- The OPEC 2025 oil export value. The 2026 bulletin could not be downloaded.

## Open items

- ENCOVI chart values were read from the PDF text, not from the rendered slides. A visual check of slide 33 (2024) is still worth doing.
- What happened to returns after January 2026.
- The share abroad uses only the UNHCR count, so it is a floor.
