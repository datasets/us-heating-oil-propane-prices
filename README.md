Heating oil for US homes hit a record $6.23 a gallon in October 2026. By 21 December it was down to $4.76, still $1.11 more than a year before. This dataset has the price of heating oil and propane for homes, every winter week since 1990, for the US, its regions and up to 38 states.

## What stands out

- **The October 2026 price is a record in dollars, not after inflation.** The old high, $5.90 in November 2022, is about $6.70 in October 2026 money.
- **Prices jumped in March 2026**, from $4.27 to $5.09 a gallon in one week.
- **Propane moved much less.** It was $2.82 on 21 December 2026, 28 cents more than a year before. Its record is $4.01, in January 2014.
- **Where you live matters most for propane.** A gallon cost $5.18 in Florida and $1.77 in Iowa in the week of 21 December 2026.

## Data

- `data/us-weekly.csv`: one row per week: average US price of heating oil and of propane.
- `data/by-area-weekly.csv`: the same for each region and state.

Prices are for home delivery, in US dollars a gallon, before tax. A blank means the EIA gives no price.

## Caveats

- **There are no weekly prices from April to September.** The EIA collects them in the heating season only, so the summer peak of 2008, for example, is missing.
- **Some areas have gaps or start late.** Propane prices for Florida, Texas and other southern and western states start in October 2014. Heating oil prices cover the East Coast and Midwest only. Some weeks before 2005 are missing for the US average.
- **A gallon of propane holds about a third less heat than a gallon of heating oil**, so the two prices do not compare directly.
- **The newest week can be revised** for late answers.

## Source and licence

US Energy Information Administration, [Heating Oil and Propane Update](https://www.eia.gov/petroleum/heatingoilpropane/), release of 23 December 2026, retrieved 26 December 2026. US government work in the [public domain](https://www.eia.gov/about/copyrights_reuse.php). We put the two fuels side by side and gave regions plain names.

See also [US diesel prices](https://datahub.io/core/us-diesel-prices) and [US natural gas storage](https://datahub.io/core/us-natural-gas-storage).

## Upkeep

Updated weekly from October to March: the EIA publishes on Wednesday, and a job fetches and checks the prices. Figures quoted here and in the chart text are as of the week of 21 December 2026.
