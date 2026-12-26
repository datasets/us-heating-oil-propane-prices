# Provenance

Two workbooks behind the EIA's Heating Oil and Propane Update, from https://www.eia.gov/dnav/pet/xls/, gzipped, release of 23 December 2026:

- `pet_pri_wfr_a_epd2f_prs_dpgal_w.xls.gz` (home heating oil; sha256 67ba78af22e178593ab9db4b1122d1bab41805b93d4610f415e2273f616be902)
- `pet_pri_wfr_a_epllpa_prs_dpgal_w.xls.gz` (propane; sha256 a42f8b73d657a696d5fb492b7939a2b8ef2299c9328c19bbaa31ccc3e99a9290)

Retrieved 26 December 2026 with User-Agent `DataHub (+https://datahub.io)`. They are a snapshot; the scheduled job updates `data/` only.

Licence (https://www.eia.gov/about/copyrights_reuse.php): US government publications are in the public domain and not subject to copyright protection; the EIA asks to be credited with the date.

Changes made: the two fuels put side by side, one row per area and week; EIA region names made plainer. No price altered. The inflation comparison in the README uses the consumer price index in https://datahub.io/core/cpi-us (November 2022 to October 2026).
