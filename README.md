Wind and solar made more US electricity than coal in 2024, and again in 2025: 762 billion kilowatt-hours against 735 billion. This dataset shows how the US makes its electricity, from coal and gas to nuclear and rooftop solar, by month since 1973 and by year since 1949.

## What stands out

- **Coal has lost about two thirds of its output.** It made 2,016 billion kilowatt-hours in 2007, its peak, and 735 billion in 2025. Its share fell from 49% to 17%.
- **Natural gas is now the main source**, at 41% in 2025. Wind and solar made 17%, nuclear 18%.
- **Solar more than tripled in five years**, from 89 billion kilowatt-hours in 2020 to 300 billion in 2025. It made more than wind in July, August and September 2025, and again in July and August 2026.
- **The US made more electricity in 2025 than in any year since 1949.** Output was no higher in 2021 than in 2007. July 2026 was the highest month since 1973.
- **Coal has not disappeared.** It made 13% more in 2025 than in 2024, then 7% less in the first nine months of 2026 than a year before.

## Data

- `data/annual.csv`: one row per year since 1949.
- `data/monthly.csv`: one row per month since 1973.

Figures are in billion kilowatt-hours. A blank means the EIA gives no figure for those years, for example wind before 1983.

## Caveats

- **Rooftop solar is kept apart.** The total and the solar column cover plants of at least 1 megawatt. Smaller panels are in `small_scale_solar`, which the EIA estimates: 93 billion kilowatt-hours in 2025.
- **Before 1989 the figures cover electric utilities only**, except for hydro. From 1989 they include other power producers, so compare across that year with care.
- **Two sources changed definition.** Pumped storage is inside `hydro` through 1989. From 2001 `waste` leaves out plastics and other waste made from oil, which is one reason it falls that year.
- These notes are from the [EIA's own footnotes](https://www.eia.gov/totalenergy/data/monthly/pdf/sec7.pdf).
- **It is what was generated, not what was used.** Imports, exports and losses in the grid are not included.
- **Figures can be revised.** In the December 2026 release the EIA revised most of 2025.
- **Months differ with the weather.** Compare a month with the same month a year earlier.

## Source and licence

US Energy Information Administration, [Monthly Energy Review](https://www.eia.gov/totalenergy/data/monthly/), tables 7.2a and 10.6, retrieved 26 December 2026. US government work in the [public domain](https://www.eia.gov/about/copyrights_reuse.php). We turned the EIA's long tables into one column per source.

See also [US electricity prices](https://datahub.io/core/us-electricity-prices) and [electricity by source in every country](https://datahub.io/core/electricity-mix).

## Upkeep

**No new months until spring 2027.** The EIA has [paused this publication](https://www.eia.gov/totalenergy/data/monthly/) while it modernises its systems. When it returns the dataset goes back to being updated monthly: a job looks for new figures and checks them. Figures quoted here and in the chart text are as of the December 2026 release.
