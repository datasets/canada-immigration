Canada admitted about 480,000 permanent immigrants in 2024, the most in any year since quarterly records began in 1946; the 1957 peak of 280,000 stood until 2016. The number of temporary residents (workers, students and asylum claimants) swung even harder: it grew by about 760,000 in 2023, then in 2025 more left or moved to permanent status than arrived, and it shrank by about 90,000. Net international migration fell from 1.2 million in 2023 to 240,000 in 2025. This dataset gives Statistics Canada's quarterly estimates of immigrants, emigrants, returning emigrants and the net change in non-permanent residents for Canada since 1946 and for every province and territory, with calendar-year totals for Canada.

## What stands out

- **Immigration fell in 2025** to about 390,000, after four years above 400,000; in the year to September 2026 it was about the same.
- **Temporary residents fell by about 230,000** in the 12 months to September 2026: about 420,000 arrived, while about 650,000 left, became permanent residents or lost their status.
- **Ontario took 43% of immigrants in 2025**; Quebec took about 15%, and Alberta and British Columbia about 13% each.
- **About 110,000 people emigrated in 2025**; after those who returned, Canada lost about 60,000.

## Data

- `data/annual.csv`: Canada by calendar year, 1946-2025: immigrants, emigrants, net emigration, the net change in non-permanent residents and net international migration (immigrants minus net emigration plus the net change in non-permanent residents, Statistics Canada's definition). A column is blank for years without all four quarters; emigrants start in 1952 and the other components in 1972.
- `data/quarterly.csv`: one row per region per quarter, from January 1946 to the latest quarter, for Canada and each province and territory: the same components plus returning emigrants, net temporary emigration (1991 to mid-2016) and, from July 2021, non-permanent residents arriving and leaving. Northwest Territories and Nunavut are combined before July 1991.

Recent quarters are preliminary or updated and Statistics Canada revises them: immigrants are final to December 2025, emigrants to June 2024 and non-permanent residents to June 2023. Non-permanent residents leaving includes those who became permanent residents (who then also count as immigrants) and asylum claimants whose status was revoked. From July 2016 emigrants include short-term emigrants, so compare earlier decades with care. National totals are kept as published and occasionally differ from the sum of the provinces. Statistics Canada's figures for non-permanent residents differ from the permit and asylum counts Immigration, Refugees and Citizenship Canada publishes.

Related: [canada-population](https://datahub.io/core/canada-population) has the quarterly population totals, and [net-migration-us-uk-canada](https://datahub.io/core/net-migration-us-uk-canada) compares Canada's net migration with the US and UK.

## Source and licence

Statistics Canada, [Table 17-10-0040-01, Estimates of the components of international migration, quarterly](https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=1710004001), released 16 December 2026 with estimates to the third quarter of 2026. Reproduced and distributed under the [Statistics Canada Open Licence](https://www.statcan.gc.ca/en/terms-conditions/open-licence), which allows reuse, including commercial, with attribution; this package is labelled CC BY 4.0, as the closest standard licence, but the Statistics Canada terms govern. Adapted from Statistics Canada, Table 17-10-0040-01 Estimates of the components of international migration, quarterly. This does not constitute an endorsement by Statistics Canada of this product.

Changes made here: the long table pivoted to one column per component, provinces kept, and calendar-year totals for Canada added.

## Upkeep

Updated quarterly. A GitHub Actions job checks Statistics Canada every week, rebuilds the files with `python3 scripts/build.py` (which checks that net emigration and the net change in non-permanent residents equal their parts in every row), runs a data check (no empty files, large loss of rows or changed headers) and commits to the main branch if it passes.
