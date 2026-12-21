# Gas turbine supply and the pace of US gas additions (research note, 21 Dec 2026)

Why: with the gas pipeline fitted to EIA-860M's planned months, the model brought about 38 GW of gas online in
Nov 2028 - Oct 2029 and about 30 GW a year after, as plants that slipped past the two-year window arrived together.
The question was what manufacturers can deliver. Labels: [G] company guidance, [3P] third-party estimate,
[M] measured or reported. Figures from secondary reporting are marked as such and need checking against the original.

## Manufacturer output (global, GW of gas turbines a year)

- GE Vernova [G]: "on track to deliver 20 GW of annual gas turbine output in the third quarter of 2026, with 24 GW in
  2028, and ... 30 GW in 2030" (2Q26 release, SEC 8-K, 22 Jul 2026). Expects to be "mostly sold out through '30";
  a heavy-duty unit "could take another 18 months at site after it's actually shipped" (2Q26 webcast transcript).
  Shipments [M]: 3 GW in Q2 and 5 GW in Q3 2026; backlog plus slot reservations 122 GW (64 firm, 58 reserved)
  (Q3 release, 28 Oct 2026; Turbomachinery Magazine, 29 Oct 2026).
- Siemens Energy [G]: "could deliver 15-16 GW of gas turbines this year" (FY2026); about 35 large units a year,
  15 more from 2027 (Utility Dive, 10 Aug 2026); 104 GW of commitments at end FY2026 (65 backlog, 39 reservations).
- Mitsubishi Power [G]: 37 GW large-frame backlog; plan to double production capacity by 2030 (Utility Dive,
  23 Nov 2026). Absolute output in GW not found.
- Global [3P]: IEA (Coal 2026) puts 2025 manufacturing capacity "below 80 GW", two-thirds with the three makers;
  Wood Mackenzie (1 Apr 2026) 60-70 GW of capacity against 110 GW of orders and "six-year lead times".

## US share, lead times, history

- US share of 2025 heavy-duty orders [M/3P]: 51 of over 100 GW (McCoy / S&P Platts), 52 of 114 GW (IEA), 43.1 of
  100.3 GW (EPRI): 43-50%. The US share of deliveries is not published.
- Lead times [3P]: about 3 years (Power Engineering, Apr 2026), over 5 (CoBank, 28 Jul 2026), 6 (Wood Mackenzie).
- US record [M]: about 57 GW of gas added in 2002 (EIA); about 237 GW in 2000-10.

## Forecasts of US gas additions

- EIA STEO Dec 2026, Table 7e: net gas capacity +5.0 GW in 2026 and +7.3 GW in 2027 (net of retirements).
- CoBank [3P]: "15 to 20 GWs of annual additions appears more realistic" for 2027-35. Wood Mackenzie [3P]: 63 GW
  over 2026-30. S&P CERA [3P]: 85 GW of US gas reaching operation by 2030.

## What the model uses (`GAS_CAP_GW` in `baaja/params.py`, `gas_cap` 0 / 0.5 / 1)

US gas capacity able to reach operation, GW per model year (Nov-Oct, year k about calendar 2027+k), held at the
last value after 2032:

| year | low | central | high |
|---|---|---|---|
| 2027 | 7 | 12 | 18 |
| 2028 | 12 | 24 | 31 |
| 2029 | 15 | 31 | 39 |
| 2030 | 15 | 35 | 45 |
| 2031 | 15 | 38 | 50 |
| 2032+ | 15 | 39 | 53 |

Central: three-maker output of about 50, 62 and 78 GW in 2026, 2028 and 2030 (GE guidance, Siemens with its 2027
expansion, MHI doubling by 2030, checked against IEA's ~50 GW for the three), times a 45% US share, lagged about 18
months from shipment to operation, less a haircut for shipments below the run rate, times about 1.33 for the steam
turbine of a combined cycle: the steam turbine adds about half the gas turbines' rating in a 1x1 or 2x1 plant, and
combined cycle is 66% of the gas planned for 2027-28 in EIA-860M (45.8 of 69.8 GW), so plant capacity is about
0.66 x 1.5 + 0.34 = 1.33 times gas-turbine capacity. (The first version of this table used 1.10-1.15, which a review
found too low; central and high are 18% higher than in that version.) The low path is CoBank's and Wood
Mackenzie's plant-level rates and needs no uplift. Low: CoBank's and Wood Mackenzie's rates. High: a 50-55% US share and
aeroderivatives as a bridge, still below the 2002 record. Plants queue in the order they are ready; the wait does
not feed back into withdrawal or the grid. On the low path about 150 GW of finished gas is still waiting at the
2041 horizon; had those plants withdrawn instead, GW online by 2041 would be the same, since a binding cap sets
the total, and only the order of the plants that get in would change. The cap applies to current law and the bill alike.

Gaps: US share of deliveries; MHI, Ansaldo, Baker Hughes and aeroderivative output in GW; AEO2026 by year; the
original McCoy table; the Jefferies and Gabelli figures (secondary sources only).
