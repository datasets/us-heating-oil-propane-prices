Heating oil for US homes hit a record $6.23 a gallon in October 2026. By 21 December it was down to $4.76, still $1.11 more than a year before. This dataset has the price of heating oil and propane for homes, in winter since 1990, for the US, its regions and up to 38 states. It is weekly from 2000 and updated each week in winter.

## What stands out

- **The October 2026 price is the highest in the weeks collected, in dollars. After inflation it is not a record.** The old high, $5.90 in November 2022, is about $6.70 in October 2026 money.
- **Prices jumped in March 2026**, from $4.27 to $5.09 a gallon in one week.
- **Propane moved much less.** It was $2.82 on 21 December 2026, 28 cents more than a year before. Its record is $4.01, in January 2014.
- **Where you live matters most for propane.** A gallon cost $5.18 in Florida and $1.77 in Iowa in the week of 21 December 2026.

## Data

- `data/us-weekly.csv`: one row per week: average US price of heating oil and of propane.
- `data/by-area-weekly.csv`: the same for each region and state.

Prices are for home delivery, in US dollars a gallon, before tax and discounts. A blank means the EIA gives no price.

## Caveats

- **There are few summer prices.** The EIA collects weekly prices from October to March. It added one a month in summer from 2024, but this file has them only for April to September 2024 and April and May 2025. So peaks in the summers of 2008 or 2026, if there were any, are missing.
- **Winters before 2000 have about two prices a month.** From 2000 the series is weekly, though some weeks are missing for the US average, mostly in late March, until October 2014.
- **Some areas have gaps or start late.** Propane prices for Florida, Texas and other southern and western states start in October 2014. Heating oil prices cover the East Coast and Midwest only; Illinois stops in 1991 and Washington, DC, in 2019.
- **The EIA changed its sample in October 2019**, and has revised its US and regional prices for October 2009 to March 2013.
- **A gallon of propane holds about a third less heat than a gallon of heating oil**, so the two prices do not compare directly.
- **The newest week can be revised** for late answers.

## Source and licence

US Energy Information Administration, [Heating Oil and Propane Update](https://www.eia.gov/petroleum/heatingoilpropane/), release of 23 December 2026, retrieved 26 December 2026. US government work in the [public domain](https://www.eia.gov/about/copyrights_reuse.php). We put the two fuels side by side and gave regions plain names.

See also [US diesel prices](https://datahub.io/core/us-diesel-prices) and [US natural gas storage](https://datahub.io/core/us-natural-gas-storage).

## Upkeep

Updated weekly from October to March: the EIA publishes on Wednesday, and a job fetches and checks the prices. Figures quoted here and in the chart text are as of the week of 21 December 2026.
